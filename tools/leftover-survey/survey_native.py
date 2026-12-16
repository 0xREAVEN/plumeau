#!/usr/bin/env python3
"""Same survey as survey.py, for system packages instead of Flatpak.

Uses an Arch Linux container by default (package names are the pkgstats
ones), a Debian 13 container with --distro debian (.deb packages) or a Fedora
container with --distro fedora (.rpm packages, the base of Bazzite).

    survey_native.py [--distro D] run PKG [PKG...]   install, launch, uninstall
    survey_native.py [--distro D] report             Markdown table
    survey_native.py [--distro D] cleanup            remove image and cache

For each package, in a fresh container (home with the usual folders only):
  1. install it (pacman, apt or dnf), snapshot the home folder ("before");
  2. launch the command of its .desktop file as an ordinary user, on a virtual
     screen, 90 seconds by default;
  3. uninstall it (`pacman -Rns`, `apt-get purge --autoremove`, `dnf remove`:
     packages never touch the home, so this removes nothing there) and
     snapshot again: what is new is a leftover.
"""

import argparse
import configparser
import json
import os
import shlex
import subprocess
import sys
from typing import Any, NamedTuple

from survey import (
    HOME,
    LABEL,
    OUT,
    cell,
    human,
    in_parallel,
    low_disk,
    new_roots,
    remove_volumes,
    slot_volume,
    snapshot,
)

# Electron apps whose own sandbox cannot start in a container with Docker's
# default isolation. Turning it off changes nothing to the files they write.
EXTRA_ARGS = {
    "signal-desktop": ["--no-sandbox"],
    "code": ["--no-sandbox"],
    "element-desktop": ["--no-sandbox"],
    "obsidian": ["--no-sandbox"],
    "bitwarden": ["--no-sandbox"],
}

HOME_FOLDERS = """\
RUN useradd -m -u 1000 tester \\
    && install -d -m 700 -o tester -g tester /run/user/1000 \\
    && cd /home/tester && install -d -o tester -g tester .config .cache \\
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


DISTROS = {
    "arch": Distro(
        image="plumeau-survey-arch:latest",
        base="archlinux:latest",
        # multilib holds 32-bit packages such as steam
        dockerfile="""\
FROM archlinux:latest
RUN printf '[multilib]\\nInclude = /etc/pacman.d/mirrorlist\\n' >> /etc/pacman.conf \\
    && pacman -Syu --noconfirm xorg-server-xvfb xorg-xauth dbus python procps-ng \\
    && pacman -Scc --noconfirm
"""
        + HOME_FOLDERS,
        volume="plumeau-survey-pacman",
        cache="/var/cache/pacman/pkg",
        results="results-native",
        install="pacman --noconfirm -Syu --needed {}",
        files="pacman -Qlq {}",
        remove="pacman --noconfirm -Rns {}",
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
       xvfb xauth dbus python3 procps ca-certificates \\
    && apt-get clean && rm -rf /var/lib/apt/lists/*
"""
        + HOME_FOLDERS,
        volume="plumeau-survey-apt",
        cache="/var/cache/apt/archives",
        results="results-deb",
        # recommended packages are installed, as apt does by default
        install="apt-get update -q && DEBIAN_FRONTEND=noninteractive "
        "apt-get install -y -q {}",
        files="dpkg -L {}",
        remove="apt-get purge -y -q --autoremove {}",
    ),
    "fedora": Distro(
        image="plumeau-survey-fedora:latest",
        base="fedora:latest",
        dockerfile="""\
FROM fedora:latest
RUN dnf install -y xorg-x11-server-Xvfb xorg-x11-xauth dbus-daemon python3 \\
       procps-ng util-linux \\
    && dnf clean all
"""
        + HOME_FOLDERS,
        volume="plumeau-survey-dnf",
        cache="/var/cache/libdnf5",
        results="results-rpm",
        install="dnf install -y -q --setopt=keepcache=True {}",
        files="rpm -ql {}",
        # dnf also removes the dependencies nothing else needs
        remove="dnf remove -y -q {}",
    ),
}


def docker(*args: str, **kwargs: Any) -> subprocess.CompletedProcess[Any]:
    return subprocess.run(["docker", *args], check=True, **kwargs)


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
    results = OUT / distro.results
    results.mkdir(parents=True, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))

    def work(package: str, slot: int) -> str:
        volume = slot_volume(distro.volume, slot)
        if low_disk(args.jobs):
            print(f"   {package}: low disk space, emptying the package cache first")
            docker("volume", "rm", "-f", volume, capture_output=True)
        # Default Docker isolation; the container runs as root only for
        # the package manager, the app itself runs as the ordinary user "tester".
        result = subprocess.run(
            [
                "docker",
                "run",
                "--rm",
                "--label",
                LABEL,
                "-v",
                f"{volume}:{distro.cache}",
                "-v",
                f"{here}:/survey:ro",
                distro.image,
                "python3",
                "/survey/survey_native.py",
                "--distro",
                args.distro,
                "inside",
                package,
                "--seconds",
                str(args.seconds),
            ],
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            return "   FAILED:\n" + "\n".join(result.stderr.splitlines()[-10:])
        (results / f"{package}.json").write_text(result.stdout)
        data = json.loads(result.stdout)
        return (
            f"   command: {data['command']}, still running: "
            f"{data['still_running_at_stop']}, leftovers: "
            f"{[item['path'] for item in data['leftovers']]}"
        )

    in_parallel(args.packages, args.jobs, work)


# ------------------------------------------- inside the container only ----


def package_manager(command: str, package: str) -> str:
    """Run one of a Distro's commands for this package, as root."""
    script = command.format(shlex.quote(package))
    result = subprocess.run(
        ["sh", "-c", script], check=False, capture_output=True, text=True
    )
    if result.returncode != 0:
        sys.exit(f"{script} failed:\n{result.stderr[-3000:]}")
    return result.stdout


def desktop_command(distro: Distro, package: str) -> list[str]:
    """The command of the package's menu entry, without %U-style codes."""
    # shortest name first: org.xfce.mousepad.desktop before its -settings entry
    for line in sorted(package_manager(distro.files, package).splitlines(), key=len):
        if line.startswith("/usr/share/applications/") and line.endswith(".desktop"):
            entry = configparser.ConfigParser(interpolation=None, strict=False)
            entry.read(line)
            # skip helper entries hidden from menus (URL handlers, Blu-ray...)
            hidden = entry.get("Desktop Entry", "NoDisplay", fallback="") == "true"
            if entry.has_option("Desktop Entry", "Exec") and not hidden:
                words = shlex.split(entry["Desktop Entry"]["Exec"])
                return [w for w in words if not w.startswith("%")]
    sys.exit(f"{package} has no .desktop file")


# Processes of the test user that are not part of the harness itself
# (ps cuts names to 15 characters: dbus-run-sessio).
APP_PIDS = (
    "ps -u tester -o pid=,comm= | grep -vE "
    "' (sh|sleep|ps|grep|Xvfb|xvfb-run|xauth|dbus-daemon|dbus-run-sessio)$' "
    "| awk '{print $1}'"
)


def cmd_inside(args: argparse.Namespace) -> None:
    distro = DISTROS[args.distro]
    package_manager(distro.install, args.package)
    command = desktop_command(distro, args.package)
    command[1:1] = EXTRA_ARGS.get(args.package, [])  # before a "--" if any
    before = snapshot()

    # After the wait: note if the app still runs, then ask it to quit
    # (SIGTERM, like closing its window) so it can save its settings.
    script = (
        '"$@" & sleep "$0"; ' + APP_PIDS + " > /tmp/app; "
        "[ -s /tmp/app ] && echo APP_STILL_RUNNING; "
        "xargs -r kill -TERM < /tmp/app; sleep 10; "
        # an app that ignores SIGTERM is killed
        "xargs -r kill -KILL < /tmp/app 2>/dev/null; true"
    )
    run = subprocess.run(
        [
            "runuser",
            "-u",
            "tester",
            "--",
            "env",
            f"HOME={HOME}",
            "XDG_RUNTIME_DIR=/run/user/1000",
            "dbus-run-session",
            "--",
            "xvfb-run",
            "-a",
            "-s",
            "-screen 0 1280x800x24",
            "sh",
            "-c",
            script,
            str(args.seconds),
            *command,
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    subprocess.run(["pkill", "-KILL", "-u", "tester"], check=False)
    subprocess.run(["sleep", "2"], check=False)

    package_manager(distro.remove, args.package)
    after = snapshot()
    json.dump(
        {
            "package": args.package,
            "command": command,
            "still_running_at_stop": "APP_STILL_RUNNING" in run.stdout,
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
        },
        sys.stdout,
        indent=2,
    )


# -------------------------------------------------------------- report ----

# Folders and files every desktop already has and many apps share: an app
# may write in them, but they are never its leftovers (plumeau rule 8).
SHARED = {
    "~/.config/dconf",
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
        ran = "yes" if data["still_running_at_stop"] else "exited"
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
    inside = sub.add_parser("inside")  # used by `run`, inside the container
    inside.add_argument("package")
    inside.add_argument("--seconds", type=int, default=90)
    sub.add_parser("report")
    sub.add_parser("cleanup")
    args = parser.parse_args()
    globals()[f"cmd_{args.command}"](args)


if __name__ == "__main__":
    main()
