#!/usr/bin/env python3
"""Same survey as survey.py, for system packages instead of Flatpak.

Uses an Arch Linux container, so package names are the pkgstats ones.

    survey_native.py run PKG [PKG...]   install, launch, uninstall, compare
    survey_native.py report             Markdown table from the results
    survey_native.py cleanup            remove the Docker image and package cache

For each package, in a fresh container (home with the usual folders only):
  1. install it with pacman, snapshot the home folder ("before");
  2. launch the command of its .desktop file as an ordinary user, on a virtual
     screen, 90 seconds by default;
  3. uninstall it with `pacman -Rns` (packages never touch the home, so this
     removes nothing there) and snapshot again: what is new is a leftover.
"""

import argparse
import configparser
import json
import os
import shlex
import subprocess
import sys
from typing import Any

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

IMAGE = "plumeau-survey-arch:latest"
VOLUME = "plumeau-survey-pacman"  # downloaded packages, kept between runs
RESULTS = OUT / "results-native"

# Electron apps whose own sandbox cannot start in a container with Docker's
# default isolation. Turning it off changes nothing to the files they write.
EXTRA_ARGS = {
    "signal-desktop": ["--no-sandbox"],
    "code": ["--no-sandbox"],
    "element-desktop": ["--no-sandbox"],
    "obsidian": ["--no-sandbox"],
    "bitwarden": ["--no-sandbox"],
}

DOCKERFILE = """\
FROM archlinux:latest
# multilib holds 32-bit packages such as steam
RUN printf '[multilib]\\nInclude = /etc/pacman.d/mirrorlist\\n' >> /etc/pacman.conf \\
    && pacman -Syu --noconfirm xorg-server-xvfb xorg-xauth dbus python procps-ng \\
    && pacman -Scc --noconfirm
RUN useradd -m -u 1000 tester \\
    && install -d -m 700 -o tester -g tester /run/user/1000 \\
    && cd /home/tester && install -d -o tester -g tester .config .cache \\
       .local/share .local/state Desktop Documents Downloads Music Pictures Videos
"""


def docker(*args: str, **kwargs: Any) -> subprocess.CompletedProcess[Any]:
    return subprocess.run(["docker", *args], check=True, **kwargs)


def cmd_run(args: argparse.Namespace) -> None:
    if subprocess.run(
        ["docker", "image", "inspect", IMAGE], check=False, capture_output=True
    ).returncode:
        # Classic builder: no separate build cache left behind (see survey.py).
        docker(
            "build",
            "-q",
            "--label",
            LABEL,
            "-t",
            IMAGE,
            "-",
            input=DOCKERFILE.encode(),
            capture_output=True,
            env={**os.environ, "DOCKER_BUILDKIT": "0"},
        )
    RESULTS.mkdir(parents=True, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))

    def work(package: str, slot: int) -> str:
        volume = slot_volume(VOLUME, slot)
        if low_disk(args.jobs):
            print(f"   {package}: low disk space, emptying the package cache first")
            docker("volume", "rm", "-f", volume, capture_output=True)
        # Default Docker isolation; the container runs as root only for
        # pacman, the app itself runs as the ordinary user "tester".
        result = subprocess.run(
            [
                "docker",
                "run",
                "--rm",
                "--label",
                LABEL,
                "-v",
                f"{volume}:/var/cache/pacman/pkg",
                "-v",
                f"{here}:/survey:ro",
                IMAGE,
                "python3",
                "/survey/survey_native.py",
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
        (RESULTS / f"{package}.json").write_text(result.stdout)
        data = json.loads(result.stdout)
        return (
            f"   command: {data['command']}, still running: "
            f"{data['still_running_at_stop']}, leftovers: "
            f"{[item['path'] for item in data['leftovers']]}"
        )

    in_parallel(args.packages, args.jobs, work)


# ------------------------------------------- inside the container only ----


def pacman(*args: str) -> str:
    result = subprocess.run(
        ["pacman", "--noconfirm", *args], check=False, capture_output=True, text=True
    )
    if result.returncode != 0:
        sys.exit(f"pacman {' '.join(args)} failed:\n{result.stderr}")
    return result.stdout


def desktop_command(package: str) -> list[str]:
    """The command of the package's menu entry, without %U-style codes."""
    for line in pacman("-Qlq", package).splitlines():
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
    pacman("-Syu", "--needed", args.package)
    command = desktop_command(args.package)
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

    pacman("-Rns", args.package)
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
        path.startswith("~/.cache/ksycoca")
    )


def cmd_report(args: argparse.Namespace) -> None:
    print(
        "| Package | Ran | Left in the home after uninstall (observed) "
        "| Also written, shared with other apps |"
    )
    print("|---|---|---|---|")
    for file in sorted(RESULTS.glob("*.json")):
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
    subprocess.run(["docker", "image", "rm", IMAGE, "archlinux:latest"], check=False)
    remove_volumes(VOLUME)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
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
