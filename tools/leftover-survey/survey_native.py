#!/usr/bin/env python3
"""Same survey as survey.py, for system packages instead of Flatpak.

Uses an Arch Linux container by default (package names are the pkgstats
ones), a Debian 13 container with --distro debian (.deb packages), a Fedora
container with --distro fedora (.rpm packages, the base of Bazzite), an
openSUSE Tumbleweed container with --distro opensuse (.rpm packages, zypper),
an Alpine container with --distro alpine (.apk packages, also used by
postmarketOS), or a Void Linux container with --distro void (.xbps packages).

    survey_native.py [--distro D] run PKG [PKG...]   install, launch, uninstall
        [--jobs N] [--skip-done]                     see "Running it again"
        [--preinstall FILE] [--apt-proxy URL]        in FINDINGS.md
    survey_native.py [--distro D] report             Markdown table
    survey_native.py [--distro D] cleanup            remove image and cache

For each package, in a fresh container (home with the usual folders only):
  1. install it (pacman, apt, dnf, zypper or apk), snapshot the home ("before");
  2. launch the command of its .desktop file as an ordinary user, on a virtual
     screen, 90 seconds by default;
  3. uninstall it (`pacman -Rns`, `apt-get purge --autoremove`, `dnf remove`,
     `zypper remove --clean-deps`, `apk del`: packages never touch the home,
     so this removes nothing there) and snapshot again: what is new is a leftover.
On Debian the system folders (/etc, /var...) are compared too, once after
`apt-get remove` and once after `apt-get purge`.
"""

from __future__ import annotations  # Slackware 15.0 has Python 3.9

import argparse
import configparser
import json
import os
import pwd
import re
import shlex
import subprocess
import sys
from pathlib import Path
from typing import Any, NamedTuple

from survey import (
    LABEL,
    OUT,
    cell,
    human,
    in_parallel,
    low_disk,
    new_roots,
    ran_text,
    remove_volumes,
    run_container,
    slot_volume,
    snapshot,
)

# Browsers and Electron apps whose own sandbox cannot start in a container with Docker's
# default isolation. Turning it off changes nothing to the files they write.
EXTRA_ARGS = {
    "signal-desktop": ["--no-sandbox"],
    "code": ["--no-sandbox"],
    "vscode": ["--no-sandbox"],  # its name on Void
    "vivaldi": ["--no-sandbox"],
    "wire-desktop": ["--no-sandbox"],
    "element-desktop": ["--no-sandbox"],
    "obsidian": ["--no-sandbox"],
    "bitwarden": ["--no-sandbox"],
    # openSUSE
    "chromium": ["--no-sandbox"],
    "heroic-games-launcher": ["--no-sandbox"],
    "opera": ["--no-sandbox"],
    "winboat": ["--no-sandbox"],
}

# Exit code (128 + SIGTRAP) of the other Chromium and Electron apps when their
# sandbox cannot start: they are started again without it.
SANDBOX_FAILED = 133

# Alpine splits some apps: the menu entry is in one package, the program in
# another one that nothing asks for. Both are installed and removed together.
COMPANIONS = {
    "bubblejail": ["bubblejail-config"],
    "calf": ["calf-jack"],
    "drawpile-base": ["drawpile-client"],
    "emacs": ["emacs-gtk3"],
    "fcitx5": ["fcitx5-configtool"],
    "kitty": ["kitty-x11"],
    "solaar-gui": ["solaar"],
    "toxic-common": ["toxic"],
}

# Each parent (.local) is named before what it holds: `install` would create it
# for root, and the apps could not write in it.
HOME_FOLDERS = """\
RUN useradd -m -u 1000 tester \\
    && install -d -m 700 -o tester -g tester /run/user/1000 \\
    && cd /home/tester && install -d -o tester -g tester .config .cache .local \\
       .local/share .local/state Desktop Documents Downloads Music Pictures Videos
"""


class Distro(NamedTuple):
    image: str
    base: str  # base image, removed by cleanup
    dockerfile: str
    volume: str  # downloaded packages, kept between runs
    cache: str  # where the package manager keeps them
    results: str  # folder under out/
    # Shell commands, {} is replaced by the package name
    install: str
    files: str  # list the files of an installed package
    remove: str
    preinstall: str  # install several packages while building the image
    owned: str  # list the files of every installed package
    # Also delete the configuration files that `remove` keeps (Debian only)
    purge: str = ""


DISTROS = {
    "arch": Distro(
        image="plumeau-survey-arch:latest",
        base="archlinux:latest",
        # multilib holds 32-bit packages such as steam
        dockerfile="""\
FROM archlinux:latest
RUN printf '[multilib]\\nInclude = /etc/pacman.d/mirrorlist\\n' >> /etc/pacman.conf \\
    && pacman -Syu --noconfirm xorg-server-xvfb xorg-xauth dbus python procps-ng \\
       libeatmydata \\
    && pacman -Scc --noconfirm
"""
        + HOME_FOLDERS,
        volume="plumeau-survey-pacman",
        cache="/var/cache/pacman/pkg",
        results="results-native",
        install="eatmydata pacman --noconfirm -Syu --needed {}",
        files="pacman -Qlq {}",
        remove="eatmydata pacman --noconfirm -Rns {}",
        # Once the common libraries are there, turn off the hooks that rebuild
        # lists in /usr after each install (icons, file types, hardware): minutes
        # of work on a busy machine, for files that are not compared
        preinstall="pacman --noconfirm -Syu --needed {} && pacman -Scc --noconfirm "
        "&& mkdir -p /etc/pacman.d/hooks && cd /etc/pacman.d/hooks "
        "&& for hook in 25-systemd-catalog 25-systemd-hwdb 30-update-mime-database "
        "60-depmod gtk-update-icon-cache update-desktop-database; "
        "do ln -s /dev/null $hook.hook; done",
        owned="pacman -Qlq",
    ),
    "debian": Distro(
        image="plumeau-survey-debian:latest",
        base="debian:trixie-slim",
        # docker-clean would empty the package cache after each install;
        # contrib and non-free hold apps such as steam-installer
        dockerfile="""\
FROM debian:trixie-slim
RUN rm /etc/apt/apt.conf.d/docker-clean \\
    && sed -i 's/^Components: main$/Components: main contrib non-free/' \\
       /etc/apt/sources.list.d/debian.sources \\
    && apt-get update && apt-get install -y --no-install-recommends \\
       xvfb xauth dbus python3 procps ca-certificates eatmydata \\
    && apt-get clean && rm -rf /var/lib/apt/lists/*
"""
        + HOME_FOLDERS,
        volume="plumeau-survey-apt",
        cache="/var/cache/apt/archives",
        results="results-deb",
        # recommended packages are installed, as apt does by default
        # eatmydata skips the waits for the disk, useless in a throwaway container
        install="apt-get update -q && eatmydata apt-get install -y -q -o Acquire::Retries=5 {}",
        files="dpkg -L {}",
        remove="eatmydata apt-get remove -y -q --autoremove {}",
        preinstall="apt-get update -q && DEBIAN_FRONTEND=noninteractive apt-get "
        "install -y -q --no-install-recommends {} && apt-get clean",
        owned="dpkg-query -W -f '${{db:Status-Status}} ${{binary:Package}}\\n' "
        "| sed -n 's/^installed //p' | xargs dpkg -L",
        # "~c" is every removed package that still has configuration files:
        # the package itself and the dependencies removed with it
        purge="eatmydata apt-get purge -y -q '~c'",
    ),
    "void": Distro(
        image="plumeau-survey-void:latest",
        base="ghcr.io/void-linux/void-glibc-full:latest",
        # The image is smaller than an installed Void (package base-system), and
        # no app brings a graphics driver or a font: many apps stop without them
        dockerfile="""\
FROM ghcr.io/void-linux/void-glibc-full:latest
RUN xbps-install -Syu xbps && xbps-install -yu \\
    && xbps-install -y void-repo-nonfree \\
    && xbps-install -Sy xorg-server-xvfb xvfb-run xauth dbus python3 procps-ng \\
       libeatmydata mesa-dri dejavu-fonts-ttf \\
       ncurses bash file gawk glibc-locales iana-etc less openssh sudo tzdata which \\
    && rm -rf /var/cache/xbps/*
"""
        + HOME_FOLDERS,
        volume="plumeau-survey-xbps",
        cache="/var/cache/xbps",
        results="results-xbps",
        install="eatmydata xbps-install -Sy {}",
        # a link is listed as "link -> target"
        files="xbps-query -f {} | sed 's/ -> .*//'",
        # -R also removes the dependencies nothing else needs
        remove="eatmydata xbps-remove -Ry {}",
        preinstall="xbps-install -Sy {} && rm -rf /var/cache/xbps/*",
        owned="xbps-query -l | awk '{{print $2}}' | xargs -n 1 xbps-query -f "
        "| sed 's/ -> .*//'",
    ),
    "fedora": Distro(
        image="plumeau-survey-fedora:latest",
        base="fedora:latest",
        dockerfile="""\
FROM fedora:latest
RUN dnf install -y xorg-x11-server-Xvfb xorg-x11-xauth dbus-daemon python3 \\
       procps-ng util-linux util-linux-script eatmydata \\
    && dnf clean all
"""
        + HOME_FOLDERS,
        volume="plumeau-survey-dnf",
        cache="/var/cache/libdnf5",
        results="results-rpm",
        # --allowerasing: RPM Fusion's full ffmpeg replaces Fedora's reduced one
        install="eatmydata dnf install -y -q --allowerasing --setopt=keepcache=True {}",
        files="rpm -ql {}",
        # dnf also removes the dependencies nothing else needs. Some of them are
        # part of any real system and protected: not in this small container.
        remove="eatmydata dnf remove -y -q --setopt=protected_packages= {}",
        preinstall="eatmydata dnf install -y -q --allowerasing {}",
        owned="rpm -qal",
    ),
    "opensuse": Distro(
        image="plumeau-survey-opensuse:latest",
        base="registry.opensuse.org/opensuse/tumbleweed:latest",
        # The container image turns recommended packages off, a real openSUSE
        # installs them: zypp-no-recommends is the package that does it
        dockerfile="""\
FROM registry.opensuse.org/opensuse/tumbleweed:latest
RUN rpm -e zypp-no-recommends \\
    && zypper -n install --no-recommends xorg-x11-server-Xvfb xvfb-run xauth \\
       dbus-1-daemon python3 procps findutils diffutils util-linux gawk eatmydata \\
    && zypper clean
"""
        + HOME_FOLDERS,
        volume="plumeau-survey-zypper",
        cache="/var/cache/zypp/packages",
        results="results-opensuse",
        # 107: installed, but a script of a package failed (no systemd here);
        # the same when removing
        install="eatmydata zypper -n install -l {} || [ $? -eq 107 ]",
        files="rpm -ql {}",
        # without --clean-deps, zypper leaves the dependencies installed
        remove="eatmydata zypper -n remove --clean-deps {} || [ $? -eq 107 ]",
        preinstall="eatmydata zypper -n install -l --no-recommends {} && zypper clean",
        owned="rpm -qal",
    ),
    "alpine": Distro(
        image="plumeau-survey-alpine:latest",
        base="alpine:3.25",
        # Alpine's own tools (BusyBox) lack the options this script uses: hence
        # procps-ng, util-linux-misc (script), coreutils (stty) and runuser.
        # apk has no "recommended" packages: the second line is what Alpine's
        # setup-desktop command gives every desktop, without which most
        # graphical apps cannot start.
        dockerfile="""\
FROM alpine:3.25
RUN apk add --no-cache xvfb xvfb-run xauth dbus dbus-x11 python3 \\
       procps-ng util-linux-misc coreutils runuser shadow \\
       mesa-dri-gallium mesa-egl mesa-gl font-dejavu adwaita-icon-theme gvfs \\
       eudev polkit
# Alpine's default language, set at login on a real system. The second line
# is --no-sandbox for the apps that show web pages with WebKit.
ENV LANG=C.UTF-8 \\
    WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS=1
"""
        + HOME_FOLDERS,
        volume="plumeau-survey-apk",
        cache="/etc/apk/cache",
        results="results-apk",
        install="apk add -q {}",
        files="apk info -qL {} | sed 's,^,/,'",
        # apk keeps, without an error, a package that another one needs
        remove="apk del -q {0} && ! apk info -qe {0}",
        preinstall="apk add --no-cache -q {}",
        owned="apk info -q | xargs apk info -qL | sed 's,^,/,'",
        # no purge: `apk del` forgets the package, so the configuration files
        # it kept can no longer be asked for afterwards
    ),
}


def docker(*args: str, **kwargs: Any) -> subprocess.CompletedProcess[Any]:
    return subprocess.run(["docker", *args], check=True, **kwargs)


def preinstalled_image(distro: Distro, packages: list[str]) -> str:
    """An image with common libraries already there, to save time.

    Installing the same GTK, Qt and Python libraries for every app takes most
    of the time of a long run. They never belong to one app, so having them
    before the first snapshot does not hide any leftover.
    """
    image = distro.image.replace(":latest", "-preinstalled:latest")
    dockerfile = (
        f"FROM {distro.image}\nRUN {distro.preinstall.format(shlex.join(packages))}\n"
    )
    docker(
        "build",
        "-q",
        "--label",
        LABEL,
        "-t",
        image,
        "-",
        input=dockerfile.encode(),
        env={**os.environ, "DOCKER_BUILDKIT": "0"},
    )
    return image


def cmd_run(args: argparse.Namespace) -> None:
    distro = DISTROS[args.distro]
    if subprocess.run(
        ["docker", "image", "inspect", distro.image], check=False, capture_output=True
    ).returncode:
        # Classic builder: no separate build cache left behind (see survey.py).
        docker(
            "build",
            "-q",
            "--label",
            LABEL,
            "-t",
            distro.image,
            "-",
            input=distro.dockerfile.encode(),
            capture_output=True,
            env={**os.environ, "DOCKER_BUILDKIT": "0"},
        )
    image = distro.image
    if args.preinstall:
        image = preinstalled_image(distro, args.preinstall.read_text().split())
    results = OUT / distro.results
    results.mkdir(parents=True, exist_ok=True)
    packages = args.packages
    if args.skip_done:
        packages = [p for p in packages if not (results / f"{p}.json").exists()]
    here = os.path.dirname(os.path.abspath(__file__))

    def work(package: str, slot: int) -> str:
        volume = slot_volume(distro.volume, slot)
        # the cache can be outside, shared by all the slots
        outside = args.apt_proxy or args.no_cache
        cache = [] if outside else ["-v", f"{volume}:{distro.cache}"]
        if cache and low_disk(args.jobs):
            print(f"   {package}: low disk space, emptying the package cache first")
            docker("volume", "rm", "-f", volume, capture_output=True)
        proxy = ["-e", f"http_proxy={args.apt_proxy}"] if args.apt_proxy else []
        # Docker's default isolation refuses the sandbox of Chromium and Electron
        app_sandbox = ["--security-opt", "seccomp=unconfined"]
        # Default Docker isolation; the container runs as root only for
        # the package manager, the app itself runs as the ordinary user "tester".
        output, error = run_container(
            [
                *proxy,
                *cache,
                *(app_sandbox if args.app_sandbox else []),
                "-v",
                f"{here}:/survey:ro",
                image,
                "python3",
                "/survey/survey_native.py",
                "--distro",
                args.distro,
                "inside",
                package,
                "--seconds",
                str(args.seconds),
            ]
        )
        if error:
            return f"   FAILED:\n{error}"
        (results / f"{package}.json").write_text(output)
        data = json.loads(output)
        return (
            f"   command: {data['command']}, still running: "
            f"{data['still_running_at_stop']}, leftovers: "
            f"{[item['path'] for item in data['leftovers']]}"
        )

    in_parallel(packages, args.jobs, work)


# ------------------------------------------- inside the container only ----


def package_manager(command: str, *packages: str) -> str:
    """Run one of a Distro's commands for these packages, as root."""
    script = command.format(shlex.join(packages))
    result = subprocess.run(
        ["sh", "-c", script],
        check=False,
        capture_output=True,
        text=True,
        errors="replace",
        # never wait for an answer to a question
        stdin=subprocess.DEVNULL,
        env={
            **os.environ,
            "DEBIAN_FRONTEND": "noninteractive",
            # sudo came as a dependency: it refuses to go if root has no password
            "SUDO_FORCE_REMOVE": "yes",
        },
    )
    if result.returncode != 0:
        # zypper explains its errors on the standard output
        said = result.stdout + result.stderr
        sys.exit(f"{script} failed:\n{said[-3000:]}")
    return result.stdout


def desktop_command(package: str, files: list[str], folder: str) -> list[str]:
    """The command of the package's menu entry, without %U-style codes."""
    # shortest name first: org.xfce.mousepad.desktop before its -settings entry
    for line in sorted(files, key=len):
        if line.startswith(folder) and line.endswith(".desktop"):
            entry = configparser.ConfigParser(interpolation=None, strict=False)
            entry.read_string(Path(line).read_text(errors="replace"))
            # skip helper entries hidden from menus (URL handlers, Blu-ray...)
            hidden = entry.get("Desktop Entry", "NoDisplay", fallback="") == "true"
            if entry.has_option("Desktop Entry", "Exec") and not hidden:
                # "\\" stands for one backslash in a .desktop file
                words = shlex.split(
                    entry["Desktop Entry"]["Exec"].replace("\\\\", "\\")
                )
                # %c is the name of the app; the other codes are files to open
                name = entry.get("Desktop Entry", "Name", fallback=package)
                words = [name if w == "%c" else w for w in words]
                command = [w for w in words if not w.startswith("%")]
                if entry.get("Desktop Entry", "Terminal", fallback="") == "true":
                    # a text-mode app stops at once without a terminal:
                    # `script` gives it one, and stty gives it a size
                    in_terminal = f"stty rows 40 cols 120; {shlex.join(command)}"
                    return ["script", "-qec", in_terminal, "/dev/null"]
                return command
    sys.exit(f"{package} has no .desktop file")


# Written by the package manager itself for any package, or rebuilt from what
# is installed: never a leftover of the package.
SYSTEM_NOISE = (
    "/var/lib/dpkg",
    "/var/lib/apt",
    "/var/cache/apt",
    "/var/cache/debconf",
    "/var/cache/ldconfig",
    "/var/cache/fontconfig",
    "/var/db/xbps",
    "/var/cache/xbps",
    "/var/cache/man",
    "/var/log/apt",
    "/var/lib/dnf",
    "/var/cache/libdnf5",
    "/var/lib/zypp",
    "/var/cache/zypp",
    "/var/log/zypp",
    "/var/log/zypper.log",
    "/var/lib/pacman",
    "/var/cache/pacman",
    "/var/cache/apk",
    "/etc/apk",
    "/var/lib/lastlog",  # written by runuser, not by the app
)


def system_snapshot() -> set[str]:
    """Every file and folder of the system folders, without the home."""
    found: set[str] = set()
    for top in ("/etc", "/var", "/opt", "/srv", "/usr/local"):
        for root, dirs, files in os.walk(top):
            dirs[:] = [d for d in dirs if os.path.join(root, d) not in SYSTEM_NOISE]
            found.update(os.path.join(root, name) for name in dirs + files)
    return {path for path in found if not path.startswith("/var/log/dnf5.log")}


def users() -> set[str]:
    return {user.pw_name for user in pwd.getpwall()}


def new_system_paths(distro: Distro, before: set[str]) -> list[str]:
    """Top-most new system paths (a new folder is listed once).

    The package manager can keep a dependency that something else recommends:
    the files of a package that is still installed are not leftovers.
    """
    owned = {line.rstrip("/") for line in package_manager(distro.owned).splitlines()}
    roots: list[str] = []
    for path in sorted(system_snapshot() - before - owned):
        if not any(path.startswith(root + "/") for root in roots):
            roots.append(path)
    return roots


# Processes of the test user that are not part of the harness itself
# (ps cuts names to 15 characters: dbus-run-sessio).
APP_PIDS = (
    "ps -u $(id -u) -o pid=,comm= | grep -vE "
    "' (sh|sleep|ps|grep|Xvfb|xvfb-run|xauth|dbus-daemon|dbus-run-sessio"
    # the user's session, which survey_snap.py starts for real
    "|systemd|[(]sd-pam[)]|snap"
    # the virtual screen of survey_small_distros.py on AerynOS
    "|weston|weston-.*|Xwayland)$' "
    "| awk '{print $1}'"
)


def launch(
    command: list[str],
    seconds: int,
    user: str = "tester",
    session: tuple[str, ...] = ("dbus-run-session", "--"),
) -> tuple[subprocess.CompletedProcess[str], int | None]:
    """Run an app on a virtual screen, then ask it to quit.

    `session` is the command that starts the session D-Bus.
    Returns its output, and its exit code (None if it ran until the end).
    """
    # After the wait: note if the app still runs, then ask it to quit
    # (SIGTERM, like closing its window) so it can save its settings.
    script = (
        '"$@" & sleep "$0"; '
        # background helpers (D-Bus services) can outlive an app that failed
        # to start: also note how the command itself ended, if it did
        'kill -0 $! 2>/dev/null || { wait $!; echo "APP_EXIT_CODE=$?"; }; '
        + APP_PIDS
        + " > /tmp/app-$(id -u); "
        "[ -s /tmp/app-$(id -u) ] && echo APP_STILL_RUNNING; "
        "xargs -r kill -TERM < /tmp/app-$(id -u); sleep 10; "
        # an app that ignores SIGTERM is killed
        "xargs -r kill -KILL < /tmp/app-$(id -u) 2>/dev/null; true"
    )
    run = subprocess.run(
        [
            "runuser",
            "-u",
            user,
            "--",
            "env",
            "-u",
            "http_proxy",  # --apt-proxy is for apt only
            f"HOME=/home/{user}",
            # Debian installs games in /usr/games, which is in a user's PATH
            "PATH=/usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games:/snap/bin",
            "TERM=xterm-256color",
            # the same for apps that show web pages with WebKitGTK (Epiphany...):
            # their sandbox cannot start in the container (see EXTRA_ARGS)
            "WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS=1",
            f"XDG_RUNTIME_DIR=/run/user/{pwd.getpwnam(user).pw_uid}",
            *session,
            "xvfb-run",
            "-a",
            "-s",
            "-screen 0 1280x800x24",
            "sh",
            "-c",
            script,
            str(seconds),
            *command,
        ],
        check=False,
        capture_output=True,
        text=True,
        errors="replace",  # an app can print anything
    )
    found = re.search(r"^APP_EXIT_CODE=(\d+)$", run.stdout, re.MULTILINE)
    exit_code = int(found[1]) if found else None
    subprocess.run(["pkill", "-KILL", "-u", user], check=False)
    subprocess.run(["sleep", "2"], check=False)
    return run, exit_code


def imitate_desktop() -> None:
    """Give apps what they stop without, and a container does not have.

    A sound card that plays nothing, and the system-wide D-Bus.
    """
    silent = "pcm.!default { type null }\n"
    Path("/etc/asound.conf").write_text(silent)
    Path("/run/dbus").mkdir(exist_ok=True)
    subprocess.run(["dbus-daemon", "--system", "--fork"], check=False)


def cmd_inside(args: argparse.Namespace) -> None:
    imitate_desktop()
    distro = DISTROS[args.distro]
    system_before = system_snapshot()
    users_before = users()
    packages = [args.package]
    if args.distro == "alpine":
        packages += COMPANIONS.get(args.package, [])
    package_manager(distro.install, *packages)
    files = package_manager(distro.files, args.package).splitlines()
    command = desktop_command(args.package, files, "/usr/share/applications/")
    command[1:1] = EXTRA_ARGS.get(args.package, [])  # before a "--" if any
    before = snapshot()

    run, exit_code = launch(command, args.seconds)
    if exit_code == SANDBOX_FAILED and "--no-sandbox" not in command:
        command[1:1] = ["--no-sandbox"]
        run, exit_code = launch(command, args.seconds)

    package_manager(distro.remove, *packages)
    after = snapshot()
    system = {"after_remove": new_system_paths(distro, system_before)}
    if distro.purge:
        package_manager(distro.purge, *packages)
        system["after_purge"] = new_system_paths(distro, system_before)
    system["users"] = sorted(users() - users_before)
    json.dump(
        {
            "package": args.package,
            "command": command,
            "still_running_at_stop": "APP_STILL_RUNNING" in run.stdout,
            # null: the command was still running at the end
            "exit_code": exit_code,
            "log_tail": (run.stdout + run.stderr).splitlines()[-15:],
            "leftovers": [
                {
                    "path": path,
                    "size": size,
                    "contents": sorted(
                        p
                        for p in after
                        if p.startswith(path + "/")
                        and p.count("/") <= path.count("/") + 2
                    )[:15],
                }
                for path, size in new_roots(before, after).items()
            ],
            "system": system,
        },
        sys.stdout,
        indent=2,
    )


# -------------------------------------------------------------- report ----

# Folders and files every desktop already has and many apps share: an app
# may write in them, but they are never its leftovers (plumeau rule 8).
SHARED = {
    "~/Public",  # made on every desktop by xdg-user-dirs, with ~/Templates
    "~/Templates",
    "~/.config/dconf",
    "~/.config/glib-2.0",  # GSettings without dconf: GTK apps on Alpine, Void
    "~/.config/gtk-3.0",
    "~/.config/gtk-4.0",
    "~/.config/pulse",
    "~/.config/kdeglobals",
    "~/.config/mimeapps.list",
    "~/.config/fontconfig",
    "~/.config/ibus",
    "~/.cache/fontconfig",
    "~/.cache/mesa_shader_cache",
    "~/.cache/mesa_shader_cache_db",  # newer Mesa (Debian 13, Fedora)
    "~/.local/share/Trash",  # the desktop's trash, created by file managers
    "~/.bash_history",  # the shell history (KDevelop opens a terminal)
    "~/.config/enchant",  # spell-checker dictionaries of all GTK apps
    "~/.config/goa-1.0",  # GNOME online accounts
    "~/.config/libaccounts-glib",  # KDE online accounts
    "~/.cache/tracker3",  # GNOME file indexer
    "~/.cache/gtk-4.0",
    "~/.cache/flatpak",  # created by Flatpak itself
    "~/.cache/icon-cache.kcache",
    "~/.cache/fedoraproject.org",
    "~/.config/KDE",
    "~/.local/share/KDE",
    "~/.config/dleyna-server-service.conf",
    "~/.java",  # Java's preferences, shared by every Java app
    # The user's own files, whoever created them
    "~/.ssh",
    "~/.gitconfig",
    "~/.cert",
    "~/.icons",
    "~/.themes",
    "~/.fonts",
    "~/.local/share/recently-used.xbel",
    "~/.local/share/mime",
    "~/.local/share/applications",
    "~/.local/share/icons",
    "~/.config/menus",
    "~/.cache/ksycoca6_en_US",
    "~/.config/QtProject.conf",
    "~/.pki",
    "~/.local/share/pki",  # NSS certificate store of Chromium-based apps
    "~/.gnupg",  # the user's GnuPG keys (Kleopatra creates it)
    "~/.local/share/gvfs-metadata",
    "~/.local/share/baloo",
    "~/.cache/KDE",
    "~/.config/kde.org",
    "~/.cache/favicons",
    "~/.cache/thumbnails",
    "~/.cache/gstreamer-1.0",
    "~/.local/share/user-places.xbel",
    "~/.local/share/user-places.xbel.bak",
    "~/.local/share/user-places.xbel.tbcache",
    # Libraries used by unrelated apps (seventh survey batch)
    "~/.cache/QtProject",
    "~/.cache/appstream",
    "~/.cache/guile",
    "~/.cache/kio_http",
    "~/.cache/pocl",
    "~/.cache/shumate",
    "~/.cache/xine-lib",
    "~/.config/Unknown Organization",
    "~/.config/fltk.org",
    "~/.config/lomiri-ui-toolkit",
    "~/.fltk",
    "~/.local/share/gravatar",
    "~/.local/share/kpeople",
    "~/.local/share/kpeoplevcard",
    "~/.local/share/stalefiles",
    "~/.local/share/telepathy",
    "~/.local/share/zeitgeist",
    "~/.mono",
    "~/.net",
    "~/.openjfx",
    "~/.swt",
    "~/.texlive2025",
    # Settings of a whole desktop, not of one of its apps
    "~/.cache/efreet",
    "~/.config/compiz",
    "~/.config/lxqt",
    "~/.config/mate",
    "~/.config/plasma-workspace",
    "~/.config/wireplumber",
    "~/.config/xfce4",
    "~/.config/xsettingsd",
    "~/.elementary",
    "~/GNUstep",
    # The user's own, whoever created them
    "~/.Xauthority",
    "~/.emacs.d",
    "~/.ipython",
    "~/.local/share/jupyter",
    "~/.password-store",
    "~/.sh_history",
    "~/.viminfo",
    # Eighth survey batch (Fedora, Arch, snaps): libraries...
    # Void survey (2026-12-23): libraries...
    "~/.cache/ksvg-elements",
    "~/.cache/plasma_theme_default.kcache",
    "~/.cache/webkitgtk",
    "~/.local/share/gstreamer-1.0",
    "~/.local/share/knewstuff3",
    "~/.local/share/libgda",
    "~/.local/share/webkitgtk",
    "~/.texlive",
    # ... and the user's own
    "~/.local/bin",
    "~/.local/lib",
    "~/.local/share/desktop-directories",
    "~/.local/share/fonts",
    "~/.local/share/gsettings-data-convert",  # old GTK apps (GConf), Slackware
    # Solus, Slackware and AerynOS survey (2026-12-23): libraries and KDE families
    "~/.cache/samba",
    "~/.config/akonadi_akonotes_resource_0rc",
    "~/.config/knfsshare",
    "~/.local/share/akonadi_maildir_resource_0",
    "~/.local/share/keyrings",
    "~/.local/share/sounds",
    "~/.thumbnails",
    "~/.cache/champlain",
    "~/.cache/glycin",
    "~/.cache/libdnf5",
    "~/.cache/org.kde.ki18n",
    "~/.config/Trolltech.conf",  # Qt 4 settings, in 51 Fedora apps
    "~/.qt",  # the same for Qt 3
    "~/.config/autostart",  # what starts with the session
    "~/.config/systemd",  # the same, for services
    # ... settings of a whole desktop, old ones included...
    "~/.cache/compizconfig",
    "~/.config/cosmic",
    "~/.config/gconf",
    "~/.config/lumina-desktop",
    "~/.gnome2",
    "~/.gnome2_private",
    "~/.kde",
    "~/.local/state/cosmic",
    "~/.mcop",
    "~/.mcoprc",
    # ... and the user's own
    "~/.local/share/containers",  # Podman's containers and images
    "~/.subversion",  # settings and saved passwords of svn
    "~/snap",  # the data of every snap
    # Fedora commands (2026-12-23), see tests/test_app_definitions.py
    "~/.history",
    "~/.local/state/lesshst",
    "~/.local/state/lesshsQ",  # the same file, being written
    "~/.node_repl_history",
    "~/.python_history",
    "~/.sqlite_history",
    "~/.config/libvirt",
    "~/.local/share/kwalletd",
    "~/.virtualenvs",
    "~/.cache/python-entrypoints",
    "~/.local/share/virtualenv",
    "~/.m2",
    "~/.npm",
    "~/.local/share/wget",
    "~/.local/state/dnf5.log",
    "~/.config/gtkrc",
    "~/.config/gtkrc-2.0",
    "~/.config/kconf_updaterc",
    "~/.config/kdedefaults",
    "~/.config/kglobalshortcutsrc",
    "~/.config/ktimezonedrc",
    "~/.config/kwinrc",
    "~/.config/kwinrulesrc",
    "~/.config/plasma-localerc",
    "~/.config/user-dirs.locale",
    # Arch and AUR survey (2026-12-23): libraries...
    "~/.cache/JNA",  # lets Java apps call the system
    "~/.cache/snowflake",  # database driver, in telegraf, grafana...
    "~/.config/configstore",  # npm library
    "~/.log",  # logs of the whole UKUI desktop, and of a2jmidid
    # ... and the user's own: the keys of their phones
    "~/.android",
    # Debian's command-line tools: histories and choices of the user...
    "~/.guile_history",
    "~/.irb_history",
    "~/.selected_editor",  # the editor chosen for crontab and others
    "~/.erlang.cookie",  # the secret of every Erlang program
    # ... and caches of libraries
    "~/.cache/js-v8flags",
    "~/.cache/menus",
}


def is_shared(path: str) -> bool:
    return any(path == s or path.startswith(s + "/") for s in SHARED) or (
        path.startswith(("~/.cache/ksycoca", "~/.cache/qtshadercache"))
    )


def cmd_report(args: argparse.Namespace) -> None:
    print(
        "| Package | Ran | Left in the home after uninstall (observed) "
        "| Also written, shared with other apps |"
    )
    print("|---|---|---|---|")
    for file in sorted((OUT / DISTROS[args.distro].results).glob("*.json")):
        data = json.loads(file.read_text())
        own: list[str] = []
        shared: list[str] = []
        for i in data["leftovers"]:
            text = f"`{i['path']}` ({human(i['size'])})"
            (shared if is_shared(i["path"]) else own).append(text)
        ran = ran_text(data)
        print(f"| {data['package']} | {ran} | {cell(own)} | {cell(shared)} |")


def cmd_cleanup(args: argparse.Namespace) -> None:
    """Leave Docker as it was before the survey (base image included)."""
    distro = DISTROS[args.distro]
    subprocess.run(["docker", "image", "rm", distro.image, distro.base], check=False)
    remove_volumes(distro.volume)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    parser.add_argument("--distro", choices=DISTROS, default="arch")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run")
    run.add_argument("packages", nargs="+")
    run.add_argument("--seconds", type=int, default=90)
    run.add_argument("--jobs", type=int, default=1, help="apps run at the same time")
    run.add_argument(
        "--skip-done", action="store_true", help="skip packages that have a result"
    )
    run.add_argument(
        "--preinstall",
        type=Path,
        help="file listing common libraries to install once, in the image",
    )
    run.add_argument(
        "--apt-proxy", help="Debian: address of an apt cache (apt-cacher-ng)"
    )
    run.add_argument(
        "--no-cache",
        action="store_true",
        help="keep no downloaded package (the image uses a local mirror)",
    )
    run.add_argument(
        "--app-sandbox",
        action="store_true",
        help="let apps start their own sandbox (Chromium, Electron)",
    )
    inside = sub.add_parser("inside")  # used by `run`, inside the container
    inside.add_argument("package")
    inside.add_argument("--seconds", type=int, default=90)
    sub.add_parser("report")
    sub.add_parser("cleanup")
    args = parser.parse_args()
    globals()[f"cmd_{args.command}"](args)


if __name__ == "__main__":
    main()
