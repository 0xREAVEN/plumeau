#!/usr/bin/env python3
"""Same survey as survey_snap.py, for snaps without a window.

Command-line tools and services: there is no menu entry to open, so every
command of the snap is tried instead, as survey_commands.py does for packages.

    survey_snap.py start --containers N        the containers are the same
    survey_snap_commands.py run --from-file FILE [--jobs N] [--skip-done]
    survey_snap_commands.py report             Markdown table

For each snap, with a new user:
  1. install it: snapd starts its services, if it has any;
  2. run each of its commands (at most 15) in a terminal, first alone, then
     with --help. One that waits for something gets Ctrl-D, then is stopped;
  3. remove it, and compare the home with what it was before.
"""

import argparse
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import survey_commands
from survey import OUT, cell, human, in_parallel, new_roots, snapshot
from survey_commands import MAX_COMMANDS, my_processes, try_command
from survey_native import is_shared
from survey_snap import CONTAINER, alone, folder_size, install, snap, system_paths

RESULTS = OUT / "results-snap-commands"
TIMEOUT = 1500
# snapd sometimes stops with one of these before the command has started: try
# again.
SNAPD_ERRORS = (
    "to helper process: Broken pipe",
    "cannot track application process",
)
MAX_SECONDS = 600  # for all the commands of a snap
SILENT_SECONDS = 60
SERVICE_SECONDS = 30  # how long services are left to work before the removal


def cmd_run(args: argparse.Namespace) -> None:
    RESULTS.mkdir(parents=True, exist_ok=True)
    names = [
        *args.names,
        *(args.from_file.read_text().split() if args.from_file else []),
    ]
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
        result = subprocess.run(
            # `timeout` runs inside: stopping docker exec would not stop the snap
            ["docker", "exec", found[slot % len(found)], "timeout", str(TIMEOUT)]
            + ["python3", "/survey/survey_snap_commands.py", "inside", name],
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            return f"   FAILED ({result.returncode}):\n{result.stderr[-1500:]}"
        (RESULTS / f"{name}.json").write_text(result.stdout)
        data = json.loads(result.stdout)
        return (
            f"   {len(data['commands'])} commands, {len(data['services'])} services, "
            f"leftovers: {[item['path'] for item in data['leftovers']]}"
        )

    in_parallel(names, args.jobs, work)


# ------------------------------------------- inside the container only ----


def commands_of(name: str) -> list[str]:
    """The commands snapd made for the snap, the one with its name first."""
    found = [Path(f"/snap/bin/{name}"), *Path("/snap/bin").glob(f"{name}.*")]
    return [
        str(c)
        for c in sorted(found, key=lambda c: (len(c.name), c.name))
        if c.is_symlink()
    ]


def services_of(name: str) -> dict[str, str]:
    """The services of the snap, with their state ("active", "inactive")."""
    lines = snap("services", name).stdout.splitlines()[1:]
    return {line.split()[0]: line.split()[2] for line in lines if len(line.split()) > 2}


def in_user_services(pid: int) -> bool:
    """True for the user's D-Bus, which starts late: without it, snapd refuses to
    start the next command."""
    try:
        return "/session.slice/" in Path(f"/proc/{pid}/cgroup").read_text()
    except OSError:
        return False  # it has just ended


def not_started(result: dict[str, Any]) -> bool:
    lines = result.get("output_end", [])
    return any(error in line for error in SNAPD_ERRORS for line in lines)


def cmd_as_user(args: argparse.Namespace) -> None:
    """Try the commands given, one JSON line of output for each."""
    home = os.environ["HOME"]
    survey_commands.WORK = f"/tmp/survey-work-{os.getuid()}"  # several users here
    session = my_processes()  # the virtual screen and the session D-Bus
    seen = set(snapshot(home))
    start = time.monotonic()
    for path in args.commands:
        if time.monotonic() - start > MAX_SECONDS:
            break
        print(json.dumps({"command": path, "started": True}), flush=True)
        result: dict[str, Any] = {"command": path}
        # The first start of a snap prepares its sandbox, which can be slow on
        # a busy machine: do it apart, so that the command has its full time.
        try_command(
            ["snap", "run", "--shell", path.split("/")[-1], "-c", "true"], 60, session
        )
        for key, command, seconds in (
            ("alone", [path], 20),
            ("help", [path, "--help"], 10),
        ):
            for _ in range(5):
                result[key] = try_command(command, seconds, session)
                if result[key].get("stopped") and not result[key]["output_end"]:
                    # Not a word: a server, or a snap slow to start. Wait longer.
                    result[key] = try_command(command, SILENT_SECONDS, session)
                if not not_started(result[key]):
                    break
                time.sleep(3)
            for pid in my_processes() - session:  # left in the background
                if in_user_services(pid):
                    continue
                try:
                    os.kill(pid, signal.SIGKILL)
                except OSError:
                    continue
            now = {
                p
                for p in snapshot(home)
                if p != "~/snap" and not p.startswith("~/snap/")
            }
            result[key]["created"] = sorted(
                p for p in now - seen if os.path.dirname(p) not in now - seen
            )[:20]
            seen |= now
        print(json.dumps(result), flush=True)


def try_commands(commands: list[str], user: str, uid: int) -> list[dict[str, Any]]:
    """Run cmd_as_user, again if a command killed it."""
    results: list[dict[str, Any]] = []
    while commands:
        run = subprocess.run(
            [
                *("runuser", "-u", user, "--", "env"),
                f"HOME=/home/{user}",
                "PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:/snap/bin",
                "TERM=xterm-256color",
                f"XDG_RUNTIME_DIR=/run/user/{uid}",
                f"DBUS_SESSION_BUS_ADDRESS=unix:path=/run/user/{uid}/bus",
                *("xvfb-run", "-a", "python3", __file__, "as-user", *commands),
            ],
            check=False,
            capture_output=True,
            text=True,
            errors="replace",
            stdin=subprocess.DEVNULL,
        )
        lines = [
            json.loads(line)
            for line in run.stdout.splitlines()
            if line.startswith('{"command"')
        ]
        results += [line for line in lines if "started" not in line]
        if not lines:
            sys.exit(f"the commands could not be tried:\n{run.stderr[-2000:]}")
        if "started" not in lines[-1]:
            break  # the end, or no time left
        killer = lines[-1]["command"]
        results.append({"command": killer, "killed_the_session": True})
        commands = commands[commands.index(killer) + 1 :]
    return results


def cmd_inside(args: argparse.Namespace) -> None:
    name = args.name
    uid = 10000 + os.getpid()
    user = f"u{uid}"
    home = Path(f"/home/{user}")
    try:
        subprocess.run(["useradd", "-m", "-u", str(uid), user], check=True)
        folders = [".config", ".cache", ".local", ".local/share", ".local/state"]
        folders += ["Desktop", "Documents", "Downloads", "Music", "Pictures", "Videos"]
        for folder in folders:
            (home / folder).mkdir()
            os.chown(home / folder, uid, uid)
        # see survey_snap.py: the session must be there before the snap
        subprocess.run(["systemctl", "start", f"user@{uid}.service"], check=True)
        before = snapshot(str(home))
        installed = time.monotonic()
        classic = install(name)
        commands = commands_of(name)
        tried = try_commands(commands[:MAX_COMMANDS], user, uid)
        if any(not_started(c.get(k, {})) for c in tried for k in ("alone", "help")):
            sys.exit("snapd did not start a command, after 5 tries")
        services = services_of(name)
        if services:
            time.sleep(max(0, SERVICE_SECONDS - (time.monotonic() - installed)))
            services = services_of(name)
        own_data = folder_size(home / "snap" / name)
        # what the services keep, which `snap remove` deletes too
        service_data = folder_size(Path("/var/snap") / name)
        with alone():
            removed = snap("remove", name)
        if removed.returncode != 0:
            sys.exit(f"snap remove failed:\n{removed.stderr}")
        after = snapshot(str(home))
    finally:
        # after a failure: leave nothing for the next snap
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
            "commands": tried,
            "commands_total": len(commands),
            "services": services,
            "own_data_size": own_data,
            "service_data_size": service_data,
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
            "system": {"after_remove": left},
            # the copy of the data that snapd keeps for 31 days
            "snapshot_size": sum(p.stat().st_size for p in snapshots),
        },
        sys.stdout,
        indent=1,
    )
    for path in snapshots:
        number = re.match(r"\d+", path.name)
        if number:
            snap("forget", number[0])
    shutil.rmtree(f"/tmp/snap-private-tmp/snap.{name}", ignore_errors=True)
    shutil.rmtree(f"/tmp/survey-work-{uid}", ignore_errors=True)


# -------------------------------------------------------------- report ----


def cmd_report(args: argparse.Namespace) -> None:
    """Only the snaps that left something in the home."""
    print(
        "| Snap | Left in the home after `snap remove` (observed) "
        "| By which command | Also written, shared with other apps |"
    )
    print("|---|---|---|---|")
    for file in sorted(RESULTS.glob("*.json")):
        data = json.loads(file.read_text())
        own: list[str] = []
        shared: list[str] = []
        for i in data["leftovers"]:
            if i["path"] == "~/snap" and not i["size"]:
                continue  # the empty folder of all snaps, see FINDINGS.md
            text = f"`{i['path']}` ({human(i['size'])})"
            (shared if is_shared(i["path"]) else own).append(text)
        if not own and not shared:
            continue
        makers = [
            f"`{os.path.basename(c['command'])}`"
            for c in data["commands"]
            if any(
                not is_shared(p)
                for key in ("alone", "help")
                for p in c.get(key, {}).get("created", [])
            )
        ]
        name = data["package"] + (" (classic)" if data["classic"] else "")
        print(f"| {name} | {cell(own)} | {cell(makers)} | {cell(shared)} |")


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    sub = parser.add_subparsers(dest="action", required=True)
    run = sub.add_parser("run")
    run.add_argument("names", nargs="*")
    run.add_argument("--from-file", type=Path, help="file listing more snaps")
    run.add_argument("--jobs", type=int, default=1, help="snaps at the same time")
    run.add_argument("--skip-done", action="store_true", help="skip measured snaps")
    inside = sub.add_parser("inside")  # used by `run`, inside the container
    inside.add_argument("name")
    as_user = sub.add_parser("as-user")  # used by `inside`
    as_user.add_argument("commands", nargs="+")
    sub.add_parser("report")
    args = parser.parse_args()
    globals()[f"cmd_{args.action.replace('-', '_')}"](args)


if __name__ == "__main__":
    main()
