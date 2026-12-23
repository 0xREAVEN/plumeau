#!/usr/bin/env python3
"""Survey what snap apps leave in the home folder after `snap remove`.

Same measure as survey_native.py, for snaps. Snaps need systemd and the snapd
service, so the apps share a few long-lived containers instead of one each;
every app gets a new user, whose home is compared before and after.

    survey_snap.py start               build the image, start the containers
    survey_snap.py run NAME [NAME...]  install, launch, remove, compare
    survey_snap.py report              Markdown table from the results
    survey_snap.py cleanup             remove the containers and the image

The container is privileged: snapd mounts each snap as a disk. Use a machine
you can throw away. Docker gives no AppArmor to the snaps inside, so the
confinement is only partial ("snap debug confinement"): a strict snap can write
to a hidden folder of the home that AppArmor would refuse on Ubuntu.
"""

import argparse
import fcntl
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from survey import LABEL, OUT, cell, human, in_parallel, new_roots, ran_text, snapshot
from survey_native import desktop_command, is_shared, launch

IMAGE = "plumeau-survey-snap:latest"
BASE = "ubuntu:24.04"
CONTAINER = "plumeau-survey-snap"
RESULTS = OUT / "results-snap"
TIMEOUT = 1200

# The second list: what an Ubuntu desktop has, and "classic" snaps count on.
DOCKERFILE = f"""\
FROM {BASE}
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y \\
       snapd systemd systemd-sysv dbus dbus-user-session dbus-x11 \\
       squashfs-tools fuse3 xvfb xauth python3 procps udev kmod
RUN DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \\
       libnss3 libgtk-3-0t64 libxkbcommon-x11-0 libegl1 libopengl0 libgl1 \\
       libgl1-mesa-dri libglu1-mesa libxfixes3 libxi6 libxss1 libxtst6 libsm6 \\
       libasound2t64 libpulse0 libcups2t64 libgbm1 libwebkit2gtk-4.1-0 \\
       libxcb-cursor0 libxcb-xinerama0 libxcb-icccm4 libxcb-keysyms1 \\
       libxcb-shape0 libxcb-image0 libxcb-xkb1 libxcb-render-util0 default-jre
RUN systemctl mask systemd-logind.service getty.target \\
       systemd-udev-trigger.service systemd-modules-load.service
CMD ["/sbin/init"]
"""


def cmd_start(args: argparse.Namespace) -> None:
    if subprocess.run(
        ["docker", "image", "inspect", IMAGE], check=False, capture_output=True
    ).returncode:
        subprocess.run(
            ["docker", "build", "-q", "--label", LABEL, "-t", IMAGE, "-"],
            check=True,
            input=DOCKERFILE.encode(),
            env={**os.environ, "DOCKER_BUILDKIT": "0"},
        )
    here = os.path.dirname(os.path.abspath(__file__))
    options = ["-d", "--privileged", "--tmpfs", "/run", "--tmpfs", "/tmp"]
    options += ["--label", LABEL, "-v", f"{here}:/survey:ro"]
    # snapd must not update a snap in the middle of a measure
    setup = (
        "until systemctl is-active -q snapd.socket; do sleep 1; done; "
        "snap wait system seed.loaded; snap set system refresh.hold=forever"
    )
    for number in range(1, args.containers + 1):
        name = f"{CONTAINER}-{number}"
        subprocess.run(["docker", "run", "--name", name, *options, IMAGE], check=True)
        subprocess.run(["docker", "exec", name, "sh", "-c", setup], check=True)


def cmd_run(args: argparse.Namespace) -> None:
    RESULTS.mkdir(parents=True, exist_ok=True)
    names = args.names
    if args.skip_done:
        names = [n for n in names if not (RESULTS / f"{n}.json").exists()]

    found = subprocess.run(
        ["docker", "ps", "--format", "{{.Names}}", "--filter", f"name={CONTAINER}-"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.split()
    if not found:
        sys.exit("no container: run `survey_snap.py start` first")

    def work(name: str, slot: int) -> str:
        container = found[slot % len(found)]
        script = ["python3", "/survey/survey_snap.py", "inside", name]
        result = subprocess.run(
            # `timeout` runs inside: stopping docker exec would not stop the app
            ["docker", "exec", container, "timeout", str(TIMEOUT), *script]
            + ["--seconds", str(args.seconds)],
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            return f"   FAILED:\n{result.stderr[-1500:]}"
        (RESULTS / f"{name}.json").write_text(result.stdout)
        data = json.loads(result.stdout)
        return (
            f"   command: {data['command']}, exit code: {data['exit_code']}, "
            f"leftovers: {[item['path'] for item in data['leftovers']]}"
        )

    in_parallel(names, args.jobs, work)


# ------------------------------------------- inside the container only ----


def snap(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["snap", *args],
        check=False,
        capture_output=True,
        text=True,
        errors="replace",
        stdin=subprocess.DEVNULL,
    )


@contextmanager
def alone() -> Iterator[None]:
    """Let one app at a time change the installed snaps.

    Installs and removals that share a library (nearly all of them do) make
    snapd wait and retry, for minutes when there are several.
    """
    with open("/run/survey.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        yield


def install(name: str) -> bool:
    """Install a snap; True if it asked for --classic (no confinement).

    It is downloaded first, with its signatures (the .assert file), so that
    the other apps wait only for the install itself. The result is the same as
    a plain `snap install`.
    """
    with tempfile.TemporaryDirectory(dir="/var/tmp") as folder:
        got = snap("download", "--basename=app", f"--target-directory={folder}", name)
        if got.returncode != 0:
            sys.exit(f"snap download failed:\n{got.stderr}")
        options: list[str] = []
        with alone():
            snap("ack", f"{folder}/app.assert")
            for _ in range(5):
                result = snap("install", *options, f"{folder}/app.snap")
                if result.returncode == 0:
                    return bool(options)
                if "--classic" in result.stderr:
                    options = ["--classic"]
                elif (
                    # the machine was too busy, or snapd is still working
                    "sanity timeout" not in result.stderr
                    and "in progress" not in result.stderr
                ):
                    break
                time.sleep(5)
    sys.exit(f"snap install failed:\n{result.stderr}")


def snap_command(name: str) -> tuple[list[str], bool]:
    """The command that starts a snap, and True if a menu entry gives it.

    Many snaps, mostly tools for the terminal, have no menu entry: for those,
    take the command that has the snap's name, or else the first one by letter.
    It gets a terminal, without which a text-mode app stops at once.
    """
    folder = Path("/var/lib/snapd/desktop/applications")
    entries = [str(e) for e in folder.glob(f"{name}_*.desktop")]
    try:
        return desktop_command(name, entries, "/"), True
    except SystemExit:  # no menu entry, or only hidden ones
        commands = [Path(f"/snap/bin/{name}"), *Path("/snap/bin").glob(f"{name}.*")]
        found = sorted(str(c) for c in commands if c.is_symlink())
        if not found:
            sys.exit(f"{name} has no command (only services, or data for others)")
        in_terminal = f"stty rows 40 cols 120; {found[0]}"
        return ["script", "-qec", in_terminal, "/dev/null"], False


def folder_size(folder: Path) -> int:
    return sum(p.lstat().st_size for p in folder.rglob("*") if not p.is_dir())


def system_paths(name: str) -> list[str]:
    """What snapd keeps outside the home for this snap."""
    places = [
        f"/var/snap/{name}",
        f"/snap/{name}",
        f"/var/lib/snapd/snaps/{name}_*.snap",
        f"/var/lib/snapd/snapshots/*_{name}_*.zip",
        f"/var/lib/snapd/desktop/applications/{name}_*",
        f"/var/lib/snapd/sequence/{name}.json",
        f"/tmp/snap-private-tmp/snap.{name}",
    ]
    return sorted(str(p) for place in places for p in Path("/").glob(place[1:]))


def cmd_inside(args: argparse.Namespace) -> None:
    name = args.name
    uid = 10000 + os.getpid()
    user = f"u{uid}"
    try:
        subprocess.run(["useradd", "-m", "-u", str(uid), user], check=True)
        home = Path(f"/home/{user}")
        folders = [".config", ".cache", ".local", ".local/share", ".local/state"]
        folders += ["Desktop", "Documents", "Downloads", "Music", "Pictures", "Videos"]
        folders += ["Public", "Templates"]
        for folder in folders:
            (home / folder).mkdir()
            os.chown(home / folder, uid, uid)
        # A real user session: snapd asks it to follow the app's processes, and
        # its D-Bus is in /run/user, the only place a snap can see it. It must
        # be there before the snap: a snap keeps the /run it saw at first.
        subprocess.run(["systemctl", "start", f"user@{uid}.service"], check=True)
        bus = f"DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/{uid}/bus"
        classic = install(name)
        command, in_menu = snap_command(name)
        before = snapshot(str(home))
        run, exit_code = launch(command, args.seconds, user, ("env", bus))
        own_data = folder_size(home / "snap" / name)
        with alone():
            removed = snap("remove", name)
        if removed.returncode != 0:
            sys.exit(f"snap remove failed:\n{removed.stderr}")
        after = snapshot(str(home))
    finally:
        # after a failure: leave nothing for the next app
        with alone():
            snap("remove", "--purge", name)
        subprocess.run(["systemctl", "stop", f"user@{uid}.service"], check=False)
        subprocess.run(["pkill", "-KILL", "-u", user], check=False)
        subprocess.run(["userdel", "-r", user], check=False, capture_output=True)
    left = system_paths(name)
    snapshots = [Path(p) for p in left if p.endswith(".zip")]
    json.dump(
        {
            "package": name,
            "classic": classic,
            "command": command,
            "menu_entry": in_menu,  # False: the command was picked by its name
            "still_running_at_stop": "APP_STILL_RUNNING" in run.stdout,
            "exit_code": exit_code,
            "log_tail": (run.stdout + run.stderr).splitlines()[-15:],
            # ~/snap/<name> before `snap remove`, which deletes it
            "own_data_size": own_data,
            "leftovers": [
                {"path": path, "size": size, "contents": []}
                for path, size in new_roots(before, after).items()
            ],
            "system": {"after_remove": left},
            # the copy of the data that snapd keeps for 31 days
            "snapshot_size": sum(p.stat().st_size for p in snapshots),
        },
        sys.stdout,
        indent=2,
    )
    for path in snapshots:
        number = re.match(r"\d+", path.name)
        if number:
            with alone():
                snap("forget", number[0])
    shutil.rmtree(f"/tmp/snap-private-tmp/snap.{name}", ignore_errors=True)


# -------------------------------------------------------------- report ----


def cmd_report(args: argparse.Namespace) -> None:
    print(
        "| Snap | Ran | Left in the home after `snap remove` (observed) "
        "| Also written, shared with other apps | Data copy kept by snapd |"
    )
    print("|---|---|---|---|---|")
    for file in sorted(RESULTS.glob("*.json")):
        data = json.loads(file.read_text())
        own: list[str] = []
        shared: list[str] = []
        for item in data["leftovers"]:
            if item["path"] == "~/snap" and not item["size"]:
                continue  # the empty folder of all snaps, see FINDINGS.md
            text = f"`{item['path']}` ({human(item['size'])})"
            (shared if is_shared(item["path"]) else own).append(text)
        name = data["package"] + (" (classic)" if data["classic"] else "")
        copy = human(data["snapshot_size"]) if data["snapshot_size"] else "none"
        print(f"| {name} | {ran_text(data)} | {cell(own)} | {cell(shared)} | {copy} |")


def cmd_cleanup(args: argparse.Namespace) -> None:
    for number in range(1, 100):
        name = f"{CONTAINER}-{number}"
        if subprocess.run(["docker", "rm", "-f", "-v", name], check=False).returncode:
            break
    subprocess.run(["docker", "image", "rm", IMAGE, BASE], check=False)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    start = sub.add_parser("start")
    start.add_argument("--containers", type=int, default=1, help="separate snapd's")
    run = sub.add_parser("run")
    run.add_argument("names", nargs="+")
    run.add_argument("--seconds", type=int, default=90)
    run.add_argument("--jobs", type=int, default=1, help="apps run at the same time")
    run.add_argument("--skip-done", action="store_true", help="skip measured snaps")
    inside = sub.add_parser("inside")  # used by `run`, inside the container
    inside.add_argument("name")
    inside.add_argument("--seconds", type=int, default=90)
    sub.add_parser("report")
    sub.add_parser("cleanup")
    args = parser.parse_args()
    globals()[f"cmd_{args.command}"](args)


if __name__ == "__main__":
    main()
