#!/usr/bin/env python3
"""What a brand new system puts in the home folder, before any app is installed.

The other surveys measure what one app adds. This one installs a whole desktop
in a container, creates a user, opens a real session for them, waits until the
home folder no longer changes, logs out, and does it again. Everything found is
a "base file": it belongs to the system or its desktop, so plumeau must never
offer it.

    base_files.py DISTRO run [DESKTOP...] [--jobs N] [--skip-done]
    base_files.py DISTRO cleanup        remove the images
    base_files.py all report            Markdown tables, from every result
    base_files.py all base              the paths alone, for data/base-files-*.txt

The home is listed five times: just after `useradd -m` (what /etc/skel holds),
once the desktop has been open for a while, after a normal log out, which saves
a few more files, and the same for a second session. The result says at which
stage each file appeared first.

The desktops really run, but on a screen that exists only in memory, and
without the internet. The containers are privileged, because the system's own
service manager (systemd or elogind) has to run inside, as on a real machine:
run this on a machine made for tests, never on your own.
"""

from __future__ import annotations  # Slackware 15.0 has Python 3.9

import argparse
import configparser
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path
from typing import Any, NamedTuple

from survey import LABEL, OUT, in_parallel, snapshot
from survey_desktop import CHANGING, entries

HERE = Path(__file__).resolve().parent
RESULTS = OUT / "base-files"
STAGES = ("skeleton", "login", "logout", "login2", "logout2")
USER = "tester"
UID = 1000
RUNTIME = f"/run/user/{UID}"

# How each desktop is logged out of; the others are simply stopped
LOGOUT = {
    "gnome": "gnome-session-quit --logout --no-prompt --force",
    "plasma": "dbus-send --session --type=method_call --dest=org.kde.Shutdown "
    "/Shutdown org.kde.Shutdown.logout",
    "xfce": "xfce4-session-logout --logout --fast",
    "mate": "mate-session-save --force-logout",
    "cinnamon": "cinnamon-session-quit --logout --no-prompt --force",
    "lxqt": "lxqt-leave --logout",
}


# The program that shows each desktop. Without it, what was found is only a part
# of what the desktop writes: the measure is refused.
MAIN = {
    "gnome": "gnome-shell",
    "plasma": "plasmashell",
    "xfce": "xfce4-panel",
    "cinnamon": "cinnamon",
    "mate": "mate-panel",
    "lxqt": "lxqt-panel",
    "lxde": "lxpanel",
    "budgie": "budgie-panel",
    "cosmic": "cosmic-panel",
    "gnome-flashback": "gnome-panel",
    "windowmaker": "wmaker",
}


# ------------------------------------------- inside the container only ----


def sh(command: str, **kwargs: Any) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["sh", "-c", command],
        check=False,
        capture_output=True,
        text=True,
        errors="replace",
        **kwargs,
    )


def has_systemd() -> bool:
    return Path("/run/systemd/system").is_dir()


def session_file(name: str) -> tuple[Path, dict[str, str]]:
    """The file that the login screen reads to know how to start a desktop."""
    # NixOS keeps them outside /usr
    for root in ("/usr/share", "/run/current-system/sw/share", "/etc/base-files"):
        for kind in ("wayland-sessions", "xsessions"):
            file = Path(root, kind, f"{name}.desktop")
            if file.exists():
                parser = configparser.ConfigParser(interpolation=None, strict=False)
                parser.optionxform = str  # type: ignore[assignment]
                parser.read(file, encoding="utf-8")
                return file, dict(parser["Desktop Entry"])
    raise SystemExit(
        f"no session called {name}: {sh('ls /usr/share/*sessions').stdout}"
    )


def wrap(program: str, extra: str) -> None:
    """Make a program always start with these options, whoever starts it."""
    path = shutil.which(program)
    if path is None or path.startswith("/run/current-system"):
        return  # not installed, or NixOS, where nothing can be moved
    real = f"{path}.real"
    if not os.path.exists(real):
        os.rename(path, real)
        Path(path).write_text(f'#!/bin/sh\nexec {real} {extra} "$@"\n')
        os.chmod(path, 0o755)


def without_privileges() -> str:
    """Recent systemd leaves the session one privilege (waking the computer up)
    that a real login screen loses on the way, and that bubblewrap, which GTK
    starts to load each icon, refuses: panels crash."""
    command = "setpriv --inh-caps=-all --ambient-caps=-all "
    # Alpine's older version does not know "all", and has no systemd either
    return "" if sh(f"{command} true").returncode else command


def start_directly(command: str, env: dict[str, str]) -> None:
    """Open a login session as a login screen does (through PAM), and start."""
    script = "export " + " ".join(f"{k}={shlex.quote(v)}" for k, v in env.items())
    script += f"; exec {without_privileges()}{command}"
    if has_systemd():
        session_type = env["XDG_SESSION_TYPE"]
        subprocess.run(
            ["systemd-run", "-q", "--collect", "--unit=base-files", f"--uid={USER}"]
            + ["-p", "PAMName=login", "-p", f"WorkingDirectory=/home/{USER}"]
            + ["-E", f"XDG_SESSION_TYPE={session_type}", "-E", "XDG_SESSION_CLASS=user"]
            + [shutil.which("bash") or "sh", "-l", "-c", script],
            check=True,
        )
    else:
        log = open("/tmp/session.log", "w")  # noqa: SIM115 (kept open)
        switch = "runuser" if shutil.which("runuser") else "su"
        subprocess.Popen(
            [switch, "-l", USER, "-c", f"exec bash -l -c {shlex.quote(script)}"],
            stdin=subprocess.DEVNULL,
            stdout=log,
            stderr=log,
            start_new_session=True,
        )


def start_lightdm(session: str) -> None:
    """A real login screen that logs the user in, on a screen in memory."""
    screen = Path("/usr/local/bin/base-files-screen")
    # LightDM adds options that only a real screen understands: keep the others
    screen.parent.mkdir(parents=True, exist_ok=True)
    screen.write_text(
        "#!/bin/sh\n"
        'display=$1; while [ $# -gt 0 ]; do [ "$1" = -auth ] && auth=$2; shift; done\n'
        'exec Xvfb "$display" ${auth:+-auth "$auth"} -screen 0 1920x1080x24 +iglx\n'
    )
    screen.chmod(0o755)
    # What the distribution itself runs before the session, with setpriv in front
    configs = sh("cat /etc/lightdm/lightdm.conf /usr/share/lightdm/*/*.conf").stdout
    found = re.findall(r"^session-wrapper=(.*)", configs, re.MULTILINE)
    wrapper = Path("/usr/local/bin/base-files-session")
    before = f"{without_privileges()}{found[-1] if found else ''}"
    wrapper.write_text(f'#!/bin/sh\nexec {before} "$@"\n')
    wrapper.chmod(0o755)
    folder = Path("/etc/lightdm/lightdm.conf.d")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "90-base-files.conf").write_text(
        "[LightDM]\nlogind-check-graphical=false\n[Seat:*]\n"
        f"xserver-command={screen}\nsession-wrapper={wrapper}\nautologin-user={USER}\n"
        f"autologin-session={session}\nuser-session={session}\n"
    )
    sh(f"groupadd -rf autologin; usermod -aG autologin {USER}")
    if has_systemd():
        subprocess.run(["systemctl", "restart", "lightdm"], check=True)
    else:
        sh("pkill -x lightdm; sleep 2")
        log = open("/tmp/session.log", "w")  # noqa: SIM115 (kept open)
        subprocess.Popen(["lightdm"], stdout=log, stderr=log, start_new_session=True)


def start(desktop: str, session: str) -> str:
    """Start the desktop; tells how, for the result file."""
    file, entry = session_file(session)
    wayland = file.parent.name == "wayland-sessions"
    nixos = Path("/run/current-system").exists()  # GNOME is set up in NIXOS_IMAGE
    if desktop == "gnome" and has_systemd() and not nixos:
        # GNOME's own way to open a session without a screen (remote desktop)
        subprocess.run(
            ["systemctl", "restart", f"gnome-headless-session@{USER}"], check=True
        )
        return "gdm"
    if not wayland and not nixos and shutil.which("lightdm"):
        start_lightdm(session)
        return "lightdm"
    env = {
        "XDG_SESSION_TYPE": "wayland" if wayland else "x11",
        "XDG_SESSION_DESKTOP": session,
        "XDG_RUNTIME_DIR": RUNTIME,
        "XDG_CURRENT_DESKTOP": entry.get("DesktopNames", desktop)
        .strip(";")
        .replace(";", ":"),
        # What the compositors built on wlroots read
        "WLR_BACKENDS": "headless",
        "WLR_RENDERER": "pixman",
        "WLR_LIBINPUT_NO_DEVICES": "1",
        "COSMIC_BACKEND": "winit",  # COSMIC in a window, on the screen in memory
    }
    command = entry["Exec"]
    if not wayland or desktop == "cosmic":
        subprocess.Popen(
            ["Xvfb", ":0", "-screen", "0", "1920x1080x24", "-ac"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        time.sleep(2)
        env["DISPLAY"] = ":0"
    if not has_systemd():
        command = f"dbus-run-session -- {command}"
    start_directly(command, env)
    return "direct"


def as_user(command: str) -> str:
    """Run a command inside the open session: same variables, same user."""
    for folder in Path("/proc").glob("[0-9]*"):
        try:
            text = (folder / "environ").read_text(errors="replace")
            owner = folder.stat().st_uid
        except OSError:
            continue
        env = dict(line.split("=", 1) for line in text.split("\0") if "=" in line)
        if owner == UID and "DBUS_SESSION_BUS_ADDRESS" in env and "DISPLAY" in env:
            break
    else:
        return "no open session found"
    # In a file: what the command starts could keep a pipe open for ever
    said = Path("/tmp/logout.log")
    sh(f"timeout -k 5 20 {command} >{said} 2>&1", env=env, user=UID, group=UID)
    return said.read_text(errors="replace") if said.exists() else ""


def processes() -> list[str]:
    """The programs of the user: the proof that the desktop is really open."""
    found = set()
    for folder in Path("/proc").glob("[0-9]*"):
        try:
            if folder.stat().st_uid == UID:
                name = os.path.basename(os.readlink(folder / "exe"))
                name = name.removeprefix(".").removesuffix("-wrapped")  # NixOS
                if name.startswith("python") or name in ("gjs-console", "gjs"):
                    words = (folder / "cmdline").read_text().split("\0")
                    name += " " + " ".join(os.path.basename(w) for w in words[1:3])
                found.add(name.strip())
        except OSError:
            continue  # it stopped in the meantime
    return sorted(found)


def wait_until_quiet(home: str, main: str, least: int, most: int) -> int:
    """Wait until the main program runs and no file appeared for 30 seconds."""
    begin = changed = time.monotonic()
    known: set[str] = set()
    while (now := time.monotonic()) - begin < most:
        current = set(snapshot(home))
        if current - known:
            known |= current
            changed = now
        if not any(name.split()[0].startswith(main) for name in processes()):
            changed = now
        if now - begin >= least and now - changed >= 30:
            break
        time.sleep(3)
    return round(time.monotonic() - begin)


def cmd_inside(args: argparse.Namespace) -> None:
    home = f"/home/{USER}"
    if not Path(home).exists():
        # Manjaro's image already has a user, to build packages
        sh(f"userdel -rf $(getent passwd {UID} | cut -d: -f1)")
        subprocess.run(["useradd", "-m", "-u", str(UID), USER], check=True)
    sh(f"echo {USER}:x | chpasswd")
    sh(f"usermod -aG users {USER}")  # GDM on Solus lets nobody else in
    skeleton = snapshot(home)
    wrap("kwin_wayland_wrapper", "--virtual --width 1920 --height 1080")
    if not has_systemd():
        wrap("gnome-shell", "--headless --virtual-monitor 1920x1080")
        sh(f"mkdir -p {RUNTIME}; chown {USER}: {RUNTIME}; chmod 700 {RUNTIME}")
    main = MAIN.get(args.desktop, args.desktop)
    stages = [skeleton]
    for _ in range(2):
        how = start(args.desktop, args.session)
        seconds = wait_until_quiet(home, main, 45, args.seconds)
        running = processes()
        if not any(name.split()[0].startswith(main) for name in running):
            log = sh(
                "cat /tmp/session.log; journalctl --no-pager | grep -vE 'kernel:|pids.max' | tail -40"
            ).stdout
            raise SystemExit(f"{main} does not run, only {running}\n{log[-3000:]}")
        stages.append(snapshot(home))
        logout = LOGOUT.get(args.desktop)
        said = as_user(logout) if logout else ""
        time.sleep(10)
        if has_systemd():
            sh(f"loginctl terminate-user {USER}")
        else:
            sh(f"pkill -TERM -u {USER}")
        time.sleep(5)
        stages.append(snapshot(home))
    known: set[str] = set()
    new: dict[str, list[str]] = {}
    for number, stage in enumerate(stages):
        new[STAGES[number]] = sorted(set(stage) - known)
        known |= set(stage)
    json.dump(
        {
            "started_by": how,
            "seconds": seconds,
            "running": running,
            "logout_said": said.strip()[-500:],
            **new,
        },
        sys.stdout,
    )


# ------------------------------------------------------------ on the host ----


def docker(*args: str, **kwargs: Any) -> subprocess.CompletedProcess[Any]:
    return subprocess.run(["docker", *args], check=True, **kwargs)


# A container gives the old kind of control groups on some machines, and
# systemd wants the new one. The masked services need real hardware.
CGROUPS = """\
umount /sys/fs/cgroup/* /sys/fs/cgroup 2>/dev/null
mount -t cgroup2 none /sys/fs/cgroup || exit 9
"""
SYSTEMD = (
    CGROUPS
    + """\
systemctl mask systemd-udevd systemd-firstboot display-manager NetworkManager \\
    getty@tty1 >/dev/null 2>&1
exec /usr/lib/systemd/systemd --unit=multi-user.target
"""
)
# The distributions without systemd: only the two services a desktop needs
NO_SYSTEMD = (
    CGROUPS
    + """\
mkdir -p /run/dbus /run/user /tmp/.X11-unix; chmod 1777 /tmp/.X11-unix; dbus-uuidgen --ensure; dbus-daemon --system --fork
for elogind in /usr/libexec/elogind/elogind /usr/libexec/elogind /lib64/elogind/elogind
do [ -f $elogind ] && $elogind -D; done
exec sleep infinity
"""
)
# NixOS writes its own /etc when it starts
NIXOS = (
    "export PATH=/system/sw/bin:$PATH\n"
    + CGROUPS
    + """\
rm -rf /etc/passwd /etc/group /etc/shadow /etc/nix
exec /system/init systemd.unit=multi-user.target systemd.mask=systemd-udevd.service
"""
)
NIXOS_IMAGE = """\
FROM nixos/nix:latest
RUN nix-channel --remove nixpkgs \\
    && nix-channel --add https://channels.nixos.org/nixos-26.11 nixpkgs \\
    && nix-channel --update
RUN printf '%s\\n' '{ pkgs, config, ... }: {' \\
      '  boot.isContainer = true; hardware.graphics.enable = true;' \\
      '  system.stateVersion = "26.11";' \\
      '  documentation.enable = false;' \\
      '  environment.systemPackages = with pkgs; [' \\
      '    python3 bash util-linux procps xorg-server xauth ];' \\
      '  environment.etc."base-files".source =' \\
      '    "${pkgs.symlinkJoin { name = "sessions";' \\
      '      paths = config.services.displayManager.sessionPackages; }}/share";' \\
      '  {packages} }' > /configuration.nix \\
    && nix-build '<nixpkgs/nixos>' -A system -o /system \\
       -I nixos-config=/configuration.nix
ENV PATH=/run/wrappers/bin:/run/current-system/sw/bin:/root/.nix-profile/bin
"""


class Distro(NamedTuple):
    dockerfile: str  # {packages} is replaced by those of the desktop
    desktops: dict[str, tuple[str, str]]  # name: (session file, packages)
    boot: str  # what starts the system services in the container


# Arch and the distributions made from it share everything but their settings
# mesa and vulkan-swrast: without them, pacman picks the first driver of its
# list, NVIDIA's, which crashes without its card
ARCH_TOOLS = (
    "python libeatmydata sudo mesa vulkan-swrast xorg-server-xvfb xorg-xauth "
    "lightdm-gtk-greeter"
)
ARCH_DESKTOPS = {
    "gnome": ("gnome", "gnome gnome-tweaks"),
    "plasma": ("plasma", "plasma-meta konsole dolphin kate ark"),
    "xfce": ("xfce", "xfce4 xfce4-goodies"),
    "cinnamon": ("cinnamon", "cinnamon nemo-fileroller gnome-terminal"),
    "mate": ("mate", "mate mate-extra"),
    "lxqt": ("lxqt", "lxqt breeze-icons openbox"),
    "lxde": ("LXDE", "lxde"),
    "budgie": ("budgie-desktop", "budgie gnome-terminal nautilus"),
    "cosmic": ("cosmic", "cosmic"),
    "enlightenment": ("enlightenment", "enlightenment terminology"),
    "gnome-flashback": ("gnome-flashback-metacity", "gnome-flashback"),
    "sway": ("sway", "sway foot swaybg waybar"),
    "labwc": ("labwc", "labwc foot"),
    "i3": ("i3", "i3-wm i3status dmenu xterm"),
    "openbox": ("openbox", "openbox xterm"),
    "windowmaker": ("wmaker", "windowmaker"),
}


def arch_like(image: str, extra: str = "", setup: str = "") -> str:
    return f"""\
FROM {image}
{setup}
RUN sed -i 's/^NoExtract/#&/; s/^#*ParallelDownloads.*/ParallelDownloads = 8/' \\
        /etc/pacman.conf \\
    && pacman -Syu --noconfirm {ARCH_TOOLS} {extra} \\
    && rm -rf /var/cache/pacman/pkg/*
RUN eatmydata pacman -S --noconfirm --needed {{packages}} \\
    && rm -rf /var/cache/pacman/pkg/*
# Default settings, which CachyOS's image does not prepare on its own
RUN glib-compile-schemas /usr/share/glib-2.0/schemas; dconf update; true
"""


def with_settings(**settings: str) -> dict[str, tuple[str, str]]:
    """Arch's desktops, with the settings package of a derived distribution."""
    return {
        name: (ARCH_DESKTOPS[name][0], f"{ARCH_DESKTOPS[name][1]} {packages}")
        for name, packages in settings.items()
    }


# The two repositories are added to Arch as the installer of each one does. Their
# signing keys are not: nothing here outlives the test.
def extra_repository(name: str, url: str) -> str:
    return (
        f"RUN printf '[{name}]\\nSigLevel = Never\\nServer = {url}\\n' "
        ">> /etc/pacman.conf"
    )


VOID_TOOLS = (
    "libeatmydata python3 xorg-server-xvfb xauth dbus elogind polkit procps-ng "
    "mesa-dri dejavu-fonts-ttf lightdm lightdm-gtk3-greeter bash shadow util-linux"
)
ALPINE_TOOLS = (
    "python3 xvfb xauth dbus dbus-x11 elogind polkit-elogind eudev gvfs procps-ng "
    "util-linux-misc runuser shadow bash coreutils mesa-dri-gallium mesa-egl mesa-gl "
    "font-dejavu adwaita-icon-theme lightdm lightdm-gtk-greeter"
)
DISTROS = {
    "arch": Distro(arch_like("archlinux:latest"), ARCH_DESKTOPS, SYSTEMD),
    "cachyos": Distro(
        arch_like("cachyos/cachyos:latest", "cachyos-settings cachyos-fish-config"),
        with_settings(
            gnome="cachyos-gnome-settings",
            plasma="cachyos-kde-settings",
            i3="cachyos-i3wm-settings",
        ),
        SYSTEMD,
    ),
    "manjaro": Distro(
        arch_like(
            "manjarolinux/base:latest",
            "manjaro-base-skel manjaro-zsh-config",
            # the image holds old signing keys
            "RUN pacman -Sy --noconfirm archlinux-keyring manjaro-keyring",
        ),
        with_settings(
            gnome="manjaro-gnome-settings manjaro-gnome-extension-settings",
            plasma="manjaro-kde-settings",
            xfce="manjaro-xfce-settings",
            cinnamon="manjaro-cinnamon-settings",
        ),
        SYSTEMD,
    ),
    "endeavouros": Distro(
        arch_like(
            "archlinux:latest",
            "endeavouros-branding eos-bash-shared eos-hooks eos-update-notifier",
            extra_repository(
                "endeavouros",
                "https://mirror.alpix.eu/endeavouros/repo/$repo/$arch",
            ),
        ),
        with_settings(
            gnome="eos-settings-gnome",
            plasma="eos-settings-plasma",
            xfce="eos-settings-xfce4",
            cinnamon="eos-settings-cinnamon",
            mate="eos-settings-mate",
            lxqt="eos-settings-lxqt",
            budgie="eos-settings-budgie",
            i3="eos-settings-i3wm",
            sway="eos-settings-sway",
        ),
        SYSTEMD,
    ),
    "void": Distro(
        f"""\
FROM ghcr.io/void-linux/void-glibc-full:latest
RUN xbps-install -Syu xbps && xbps-install -yu \\
    && xbps-install -Sy {VOID_TOOLS} && rm -rf /var/cache/xbps/*
RUN eatmydata xbps-install -Sy {{packages}} && rm -rf /var/cache/xbps/*
""",
        {
            "gnome": ("gnome", "gnome"),
            "plasma": ("plasma", "kde-plasma kde-baseapps"),
            "xfce": ("xfce", "xfce4"),
            "cinnamon": ("cinnamon", "cinnamon-all"),
            "mate": ("mate", "mate mate-extra"),
            "lxqt": ("lxqt", "lxqt"),
            "lxde": ("LXDE", "lxde"),
            "budgie": ("budgie-desktop", "budgie-desktop gnome-terminal"),
            "sway": ("sway", "sway foot"),
        },
        NO_SYSTEMD,
    ),
    # Packages: what Alpine's own setup-desktop command installs
    "alpine": Distro(
        f"""\
FROM alpine:3.25
RUN apk add --no-cache {ALPINE_TOOLS}
RUN apk add --no-cache {{packages}}
ENV LANG=C.UTF-8
""",
        {
            "gnome": (
                "gnome",
                "$(apk info --quiet --depends gnome gnome-apps-core)",
            ),
            "plasma": (
                "plasma",
                "$(apk info --quiet --depends plasma-desktop-meta kde-applications-base)",
            ),
            "xfce": ("xfce", "xfce4 xfce4-screensaver xfce4-terminal"),
            "mate": ("mate", "mate-desktop-environment"),
            "lxqt": (
                "lxqt",
                "lxqt-desktop lximage-qt obconf-qt pavucontrol-qt openbox adwaita-qt",
            ),
            "sway": ("sway", "sway foot i3status swaybg swayidle swaylockd wmenu"),
            "phosh": ("phosh", "phosh"),
        },
        NO_SYSTEMD,
    ),
    "solus": Distro(
        """\
FROM silkeh/solus:devel
ENV PYTHONIOENCODING=utf-8 LANG=C.UTF-8
RUN eopkg upgrade -y -N && eopkg install -y -N xorg-server-xvfb xauth lightdm \\
       lightdm-gtk-greeter procps-ng util-linux shadow && eopkg delete-cache
RUN eopkg install -y -N {packages} && eopkg delete-cache
# a container cannot raise its limits, and the login would fail trying
RUN sed -i '/nofile/d' /usr/share/defaults/etc/security/limits.conf
""",
        {
            "budgie": ("budgie-desktop", "-c desktop.budgie"),
            "gnome": ("gnome", "-c desktop.gnome.core -c desktop.gnome"),
            "plasma": ("plasma", "-c desktop.kde.core -c desktop.kde"),
            "xfce": ("xfce", "-c desktop.xfce"),
            "mate": ("mate", "-c desktop.mate"),
        },
        SYSTEMD,
    ),
    # Here the "packages" are lines of the system's configuration file
    "nixos": Distro(
        NIXOS_IMAGE,
        {
            "gnome": (
                "gnome",
                (
                    "services.desktopManager.gnome.enable = true; "
                    'systemd.user.services."org.gnome.Shell@" = { '
                    'overrideStrategy = "asDropin"; enableDefaultPath = false; serviceConfig.ExecStart = [ "" '
                    '"${pkgs.gnome-shell}/bin/gnome-shell --mode=%i --headless '
                    '--virtual-monitor 1920x1080" ]; };'
                ),
            ),
            "plasma": (
                "plasma",
                (
                    "services.desktopManager.plasma6.enable = true; "
                    "systemd.user.services.plasma-kwin_wayland = { "
                    'overrideStrategy = "asDropin"; enableDefaultPath = false; serviceConfig.ExecStart = [ "" '
                    '"${pkgs.kdePackages.kwin}/bin/kwin_wayland_wrapper --xwayland '
                    '--virtual" ]; };'
                ),
            ),
            "xfce": (
                "xfce",
                (
                    "services.xserver.enable = true; "
                    "services.xserver.desktopManager.xfce.enable = true;"
                ),
            ),
            "cinnamon": (
                "cinnamon",
                (
                    "services.xserver.enable = true; "
                    "services.xserver.desktopManager.cinnamon.enable = true;"
                ),
            ),
            "mate": (
                "mate",
                (
                    "services.xserver.enable = true; "
                    "services.xserver.desktopManager.mate.enable = true;"
                ),
            ),
        },
        NIXOS,
    ),
    # Gentoo's own list of options for the desktop, then its packages. Most are
    # published already compiled.
    "gentoo": Distro(
        """\
FROM gentoo/stage3:systemd
RUN emerge-webrsync -q && getuto \\
    && echo 'FEATURES="-sandbox -usersandbox -ipc-sandbox -network-sandbox \\
-pid-sandbox -merge-sync"' >> /etc/portage/make.conf \\
    && echo 'ACCEPT_LICENSE="*"' >> /etc/portage/make.conf \\
    && echo 'x11-base/xorg-server xvfb' >> /etc/portage/package.use/base-files
RUN set -- {packages} \\
    && eselect profile set "default/linux/amd64/23.0/desktop/$1" && shift \\
    && emerge -guN --quiet --autounmask=y --autounmask-continue=y --with-bdeps=n \\
       x11-base/xorg-server x11-apps/xauth "$@" \\
    && rm -rf /var/cache/binpkgs /var/cache/distfiles
""",
        {
            "plasma": ("plasma", "plasma/systemd kde-plasma/plasma-meta"),
            "xfce": ("xfce", "systemd xfce-base/xfce4-meta"),
            "mate": ("mate", "systemd mate-base/mate"),
            "lxqt": ("lxqt", "systemd lxqt-base/lxqt-meta"),
        },
        SYSTEMD,
    ),
    # A full install of Slackware already holds both desktops
    "slackware": Distro(
        "FROM aclemons/slackware:15.0-full\n",
        {"plasma": ("plasma", ""), "xfce": ("xfce", "")},
        NO_SYSTEMD,
    ),
}


def image_name(distro: str, desktop: str) -> str:
    return f"plumeau-base-files-{distro}-{desktop}:latest"


def build(distro: str, desktop: str) -> str:
    """Install the desktop in an image; returns the error, if any."""
    packages = DISTROS[distro].desktops[desktop][1]
    proxy = os.environ.get("HTTPS_PROXY")
    options = ["--network=host", f"--build-arg=https_proxy={proxy}"] if proxy else []
    result = subprocess.run(
        ["docker", "build", "--progress=plain", "--label", LABEL, *options]
        # Docker's usual compression takes longer than the install itself
        + [
            (
                f"--output=type=image,name={image_name(distro, desktop)},unpack=true,"
                "compression=zstd,compression-level=1,force-compression=true"
            )
        ]
        + ["-"],
        input=DISTROS[distro].dockerfile.replace("{packages}", packages),
        check=False,
        capture_output=True,
        text=True,
        errors="replace",
    )
    return result.stderr[-1500:] if result.returncode else ""


def measure(distro: str, desktop: str, seconds: int) -> str:
    name = f"plumeau-base-files-{uuid.uuid4().hex}"
    session, _ = DISTROS[distro].desktops[desktop]
    docker(
        "run", "-d", "--rm", "--privileged", "--cgroupns=private", "--label", LABEL,
        "--name", name, "--tmpfs", "/run", "--tmpfs", "/tmp", "--shm-size=1g",
        "--memory=6g", "-v", f"{HERE}:/survey:ro",
        image_name(distro, desktop), "sh", "-c", DISTROS[distro].boot,
        capture_output=True,
    )  # fmt: skip
    try:
        time.sleep(15)  # the system services start
        result = subprocess.run(
            ["docker", "exec", name, "python3", "/survey/base_files.py", distro]
            + ["inside", desktop, session, "--seconds", str(seconds)],
            check=True,
            capture_output=True,
            text=True,
            timeout=2 * seconds + 300,
        )
    except subprocess.TimeoutExpired:
        return "   FAILED: never finished"
    except subprocess.CalledProcessError as error:
        return f"   FAILED:\n{error.stderr[-2000:]}"
    finally:
        subprocess.run(["docker", "rm", "-f", name], check=False, capture_output=True)
    data = {"distro": distro, "desktop": desktop, **json.loads(result.stdout)}
    file = RESULTS / f"{distro}-{desktop}.json"
    file.write_text(json.dumps(data, indent=1) + "\n")
    counts = {k: len(places(data[k])) for k in STAGES}
    return f"   {counts} after {data['seconds']} s, running: {data['running']}"


def cmd_run(args: argparse.Namespace) -> None:
    RESULTS.mkdir(parents=True, exist_ok=True)
    desktops = args.desktops or list(DISTROS[args.distro].desktops)
    if args.skip_done:
        done = {f.stem for f in RESULTS.glob("*.json")}
        desktops = [d for d in desktops if f"{args.distro}-{d}" not in done]

    def work(desktop: str, slot: int) -> str:
        if error := build(args.distro, desktop):
            return f"   BUILD FAILED:\n{error}"
        try:
            return measure(args.distro, desktop, args.seconds)
        finally:
            if not args.keep:
                docker("rmi", image_name(args.distro, desktop), capture_output=True)
                # Docker also keeps what it built; emptying that waits for the
                # other builds, so only when the disk needs it
                if shutil.disk_usage("/").free < 30 * 2**30:
                    docker("builder", "prune", "-f", capture_output=True)

    in_parallel(desktops, args.jobs, work)


# Settings of apps: prepared by the distribution, installed or not, or written by
# an app that starts with the desktop but can be removed alone (Slackware's KDE).
# Real leftovers once the app is gone, so they stay out of the list.
NOT_BASE = {
    "~/.config/Kvantum",
    "~/.config/akregatorrc",
    "~/.config/alacritty",
    "~/.config/autostart/firewall-applet.desktop",
    "~/.config/autostart/xcape.desktop",
    "~/.config/autostart/xfce4-clipman-plugin-autostart.desktop",
    "~/.config/caja-actions",
    "~/.config/dunst",
    "~/.config/example.picom.conf",
    "~/.config/filemanager-actions",
    "~/.config/fish",
    "~/.config/foot",
    "~/.config/gnome-layout-switcher.conf",
    "~/.config/gtklock",
    "~/.config/gwenviewrc",
    "~/.config/hexchat",
    "~/.config/i3",
    "~/.config/kateschemarc",
    "~/.config/kmail2rc",
    "~/.config/kmixrc",
    "~/.config/konquerorrc",
    "~/.config/korgacrc",
    "~/.config/nano",
    "~/.config/nemo-compare.conf",
    "~/.config/nwg-look",
    "~/.config/okularpartrc",
    "~/.config/papirus-folders",
    "~/.config/picom",
    "~/.config/polybar",
    "~/.config/rofi",
    "~/.config/spectaclerc",
    "~/.config/swappy",
    "~/.config/sway",
    "~/.config/swaync",
    "~/.config/swayosd",
    "~/.config/vivaldi",
    "~/.config/vlc",
    "~/.config/volumeicon",
    "~/.config/waybar",
    "~/.config/webengineurlinterceptoradblockrc",
    "~/.fehbg",
    "~/.hplip",
    "~/.local/share/nwg-look",
    "~/.local/share/rofi",
    "~/.notify-osd",
}


def places(paths: list[str]) -> set[str]:
    """What plumeau could offer: ~/.config/dconf, not each file inside it."""
    return set(entries(dict.fromkeys(paths, 0)))


def results() -> list[dict[str, Any]]:
    return [json.loads(file.read_text()) for file in sorted(RESULTS.glob("*.json"))]


def cmd_report(args: argparse.Namespace) -> None:
    """Two tables: what was measured, then where each place was seen."""
    print("| Distribution | Desktop | Entries | From /etc/skel | In the 2nd session |")
    print("|---|---|---|---|---|")
    seen: dict[str, dict[str, set[str]]] = {}
    for data in results():
        found = {stage: places(data[stage]) for stage in STAGES}
        everything = set().union(*found.values())
        first = found["skeleton"] | found["login"] | found["logout"]
        print(
            f"| {data['distro']} | {data['desktop']} | {len(everything)} "
            f"| {len(found['skeleton'])} | {len(everything - first)} |"
        )
        for place in everything:
            name = re.sub(r"[0-9a-f]{32}|(?<=ksycoca\d_).*", "*", place)
            desktops = seen.setdefault(name, {})
            desktops.setdefault(data["desktop"], set()).add(data["distro"])
    print("\n| Path | Desktop: distributions |\n|---|---|")
    for place, desktops in sorted(seen.items()):
        where = "<br>".join(
            f"{desktop}: {', '.join(sorted(distros))}"
            for desktop, distros in sorted(desktops.items())
        )
        print(f"| `{place}` | {where} |")


def cmd_base(args: argparse.Namespace) -> None:
    """The list that the tests read: no app definition may claim these."""
    found: set[str] = set()
    for data in results():
        for stage in STAGES:
            found |= places(data[stage])
    for place in sorted(found - NOT_BASE):
        # Flatpak folders are the flatpak plugin's business
        if not place.startswith("~/.var/") and not CHANGING.search(place):
            print(place)


def cmd_cleanup(args: argparse.Namespace) -> None:
    for desktop in DISTROS[args.distro].desktops:
        name = image_name(args.distro, desktop)
        subprocess.run(["docker", "rmi", name], check=False, capture_output=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    parser.add_argument("distro", choices=[*DISTROS, "all"], help="all: report, base")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run")
    run.add_argument("desktops", nargs="*")
    run.add_argument("--jobs", type=int, default=1)
    run.add_argument("--seconds", type=int, default=180, help="longest wait")
    run.add_argument("--skip-done", action="store_true")
    run.add_argument("--keep", action="store_true", help="keep the images")
    run.set_defaults(func=cmd_run)
    inside = sub.add_parser("inside")
    inside.add_argument("desktop")
    inside.add_argument("session")
    inside.add_argument("--seconds", type=int, default=180)
    inside.set_defaults(func=cmd_inside)
    sub.add_parser("report").set_defaults(func=cmd_report)
    sub.add_parser("base").set_defaults(func=cmd_base)
    sub.add_parser("cleanup").set_defaults(func=cmd_cleanup)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
