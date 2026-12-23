#!/usr/bin/env python3
"""Same survey as survey_native.py, for packages without a menu entry.

Command-line tools, services and packages that only bring settings: there is
no window to open, so every command of the package is tried instead.

    survey_commands.py --distro D run PKG [PKG...]   debian, fedora or arch
        [--from-file FILE]                           more names, one per line
        [--jobs N] [--skip-done]                     see "Running it again"
        [--preinstall FILE] [--apt-proxy URL]        in FINDINGS.md
    survey_commands.py --distro D report             Markdown table

For each package, in a fresh container:
  1. install it;
  2. run each of its commands (at most 15) as an ordinary user, in a terminal,
     first alone, then with --help, and note what each one added to the home.
     A command that waits for something gets Ctrl-D, then is asked to stop;
  3. uninstall it, and compare the home and the system folders (/etc, /var...)
     with what they were before.
A package without any command is only installed and removed.
"""

import argparse
import fcntl
import json
import os
import pty
import select
import signal
import struct
import subprocess
import sys
import termios
import time
from pathlib import Path
from typing import Any

from survey import (
    LABEL,
    OUT,
    cell,
    human,
    in_parallel,
    new_roots,
    run_container,
    snapshot,
)
from survey_native import (
    DISTROS,
    Distro,
    imitate_desktop,
    is_shared,
    package_manager,
    system_snapshot,
    users,
)

COMMAND_FOLDERS = ("/usr/bin/", "/bin/", "/usr/games/", "/usr/sbin/", "/sbin/")
PATH = "/usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games:/usr/sbin:/sbin"
MAX_COMMANDS = 15
MAX_SECONDS = 240  # for all the commands of a package
# On a busy machine a program can need long just to start: one that is still
# computing gets more time, up to these seconds of processor and of waiting
MAX_CPU = 4.0
MAX_BUSY = 60
MAX_OUTPUT = 2_000_000  # bytes; "yes" writes without end
WORK = "/tmp/survey-work"  # current folder of the commands, outside the home

# The package lists are downloaded once, in the image, instead of for each
# package: reading them again took longer than installing a small tool.
DEBIAN_LISTS = (
    "rm -f /etc/apt/apt.conf.d/docker-gzip-indexes && apt-get update -q "
    "&& DEBIAN_FRONTEND=noninteractive eatmydata apt-get install -y -q "
    "--no-install-recommends {} && apt-get clean && apt-cache gencaches"
)
DEBIAN_INSTALL = "eatmydata apt-get install -y -q -o Acquire::Retries=5 {}"
# To remove a package, apt does not need the list of the 70,000 it could install
DEBIAN_REMOVE = (
    "mkdir -p /tmp/apt/lists/partial /tmp/apt/archives/partial "
    "&& eatmydata apt-get remove -y -q --autoremove "
    "-o Dir::State::Lists=/tmp/apt/lists -o Dir::Cache=/tmp/apt {}"
)
# What `apt-get purge ~c` does, without starting apt when there is nothing to do
DEBIAN_PURGE = (
    "dpkg-query -W -f '${{db:Status-Status}} ${{binary:Package}}\\n' "
    "| sed -n 's/^config-files //p' | xargs -r eatmydata dpkg --purge"
)


def distro_named(name: str) -> Distro:
    distro = DISTROS[name]
    if name == "debian":
        return distro._replace(
            install=DEBIAN_INSTALL,
            preinstall=DEBIAN_LISTS,
            remove=DEBIAN_REMOVE,
            purge=DEBIAN_PURGE,
        )
    return distro


def results_folder(distro: Distro) -> Path:
    return OUT / f"{distro.results}-commands"


def cmd_run(args: argparse.Namespace) -> None:
    distro = distro_named(args.distro)
    environment = {**os.environ, "DOCKER_BUILDKIT": "0"}
    build = ["docker", "build", "-q", "--label", LABEL]
    if args.apt_proxy:
        build += ["--build-arg", f"http_proxy={args.apt_proxy}"]
    if not args.keep_image:
        common = args.preinstall.read_text().split() if args.preinstall else ["python3"]
        for tag, text in (
            (distro.image, distro.dockerfile),
            (
                commands_image(distro),
                f"FROM {distro.image}\nRUN "
                + distro.preinstall.format(" ".join(common))
                + "\n",
            ),
        ):
            subprocess.run(
                [*build, "-t", tag, "-"],
                input=text.encode(),
                check=True,
                env=environment,
            )
    image = commands_image(distro)
    results = results_folder(distro)
    results.mkdir(parents=True, exist_ok=True)
    packages = list(args.packages)
    if args.from_file:
        packages += args.from_file.read_text().split()
    if args.skip_done:
        packages = [p for p in packages if not (results / f"{p}.json").exists()]
    here = os.path.dirname(os.path.abspath(__file__))
    proxy = ["-e", f"http_proxy={args.apt_proxy}"] if args.apt_proxy else []

    def work(package: str, slot: int) -> str:
        output, error = run_container(
            [
                *proxy,
                "-v",
                f"{here}:/survey:ro",
                image,
                "python3",
                "/survey/survey_commands.py",
                "--distro",
                args.distro,
                "inside",
                package,
            ]
        )
        if error:
            return f"   FAILED:\n{error}"
        (results / f"{package}.json").write_text(output)
        data = json.loads(output)
        return (
            f"   {len(data['commands'])} commands, leftovers: "
            f"{[item['path'] for item in data['leftovers']]}"
        )

    in_parallel(packages, args.jobs, work)


def commands_image(distro: Distro) -> str:
    return distro.image.replace(":latest", "-commands:latest")


# ------------------------------------------- inside the container only ----


def commands_of(package: str, files: list[str]) -> list[str]:
    """The programs of the package, the most telling ones first."""
    found = [
        f
        for f in files
        if f.startswith(COMMAND_FOLDERS) and os.path.isfile(f) and os.access(f, os.X_OK)
    ]

    def rank(path: str) -> tuple[bool, bool, int, str]:
        name = os.path.basename(path)
        return ("sbin/" in path, name != package, len(name), name)

    return sorted(found, key=rank)


def cpu_seconds(pids: set[int]) -> float:
    """Processor time used until now by these processes."""
    ticks = 0
    for pid in pids:
        try:
            # the name, in brackets, can hold spaces: read after it
            fields = Path(f"/proc/{pid}/stat").read_text().rpartition(")")[2].split()
        except OSError:
            continue  # it has just ended
        ticks += int(fields[11]) + int(fields[12])
    return ticks / os.sysconf("SC_CLK_TCK")


def try_command(
    command: list[str], seconds: float, session: set[int]
) -> dict[str, Any]:
    """Run a command in a terminal of its own; stop it if it does not end.

    `session` is the processes that were there before, not the command's.
    """
    master, slave = pty.openpty()
    fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", 40, 120, 0, 0))
    os.makedirs(WORK, exist_ok=True)
    start = time.monotonic()
    try:
        process = subprocess.Popen(
            command,
            stdin=slave,
            stdout=slave,
            stderr=slave,
            cwd=WORK,
            start_new_session=True,
            # make this terminal the one the program controls (Ctrl-D, size)
            preexec_fn=lambda: fcntl.ioctl(0, termios.TIOCSCTTY, 0),  # noqa: PLW1509
        )
    except OSError as error:
        os.close(master)
        os.close(slave)
        return {"error": str(error)}
    os.close(slave)
    output = b""
    written = 0
    # what to do when the command is still there, and how long after the last
    # step: Ctrl-D ("no more input"), then the signals
    steps = [(seconds, None), (2, signal.SIGTERM), (3, signal.SIGKILL)]
    due = start + seconds
    last_look = (start, 0.0)
    stopped = False
    while process.poll() is None:
        if written > MAX_OUTPUT:
            process.kill()
            stopped = True
        elif steps and time.monotonic() > due:
            now = time.monotonic()
            if not stopped and now - start < MAX_BUSY:
                used = cpu_seconds(my_processes() - session)
                busy = used - last_look[1] > 0.02 * (now - last_look[0])
                last_look = (now, used)
                if busy and used < MAX_CPU:
                    due = now + 2
                    continue
            _, stop_signal = steps.pop(0)
            due = now + (steps[0][0] if steps else 0)
            stopped = True
            if stop_signal is None:
                os.write(master, b"\x04")
            else:
                process.send_signal(stop_signal)
        if select.select([master], [], [], 0.1)[0]:
            try:
                data = os.read(master, 65536)
            except OSError:  # the terminal was closed by the command
                time.sleep(0.1)
                continue
            written += len(data)
            output = (output + data)[-2000:]
    while select.select([master], [], [], 0)[0]:
        try:
            data = os.read(master, 65536)
        except OSError:
            break
        output = (output + data)[-2000:]
        written += len(data)
        if not data or written > 2 * MAX_OUTPUT:
            break
    os.close(master)
    return {
        "exit_code": process.returncode,
        # true: it was still running, and was asked to stop
        "stopped": stopped,
        "output_end": [
            line[-300:] for line in output.decode(errors="replace").splitlines()[-3:]
        ],
    }


def my_processes() -> set[int]:
    found = set()
    for entry in os.listdir("/proc"):
        try:
            if entry.isdigit() and os.stat(f"/proc/{entry}").st_uid == os.getuid():
                found.add(int(entry))
        except OSError:
            continue  # it has just ended
    return found


def cmd_as_user(args: argparse.Namespace) -> None:
    """Try the commands given, one JSON line of output for each."""
    session = my_processes()  # the virtual screen and the session D-Bus
    seen = set(snapshot())
    start = time.monotonic()
    for path in args.commands:
        if time.monotonic() - start > MAX_SECONDS:
            break
        print(json.dumps({"command": path, "started": True}), flush=True)
        result: dict[str, Any] = {"command": path}
        for key, command, seconds in (
            ("alone", [path], 10),
            ("help", [path, "--help"], 5),
        ):
            result[key] = try_command(command, seconds, session)
            if "--no-sandbox" in "".join(result[key].get("output_end", [])):
                # Chromium's own sandbox cannot start in a container
                command.insert(1, "--no-sandbox")
                result[key] = try_command(command, seconds, session)
                result[key]["no_sandbox"] = True
            # what the command left running in the background
            for pid in my_processes() - session:
                try:
                    os.kill(pid, signal.SIGKILL)
                except OSError:
                    continue
            now = set(snapshot())
            result[key]["created"] = sorted(
                p for p in now - seen if os.path.dirname(p) not in now - seen
            )[:20]
            seen |= now
        print(json.dumps(result), flush=True)


def try_commands(commands: list[str]) -> list[dict[str, Any]]:
    """Run cmd_as_user, again if a command killed it (some kill everything)."""
    results: list[dict[str, Any]] = []
    while commands:
        run = subprocess.run(
            [
                *("runuser", "-u", "tester", "--", "env", "-u", "http_proxy"),
                "HOME=/home/tester",
                f"PATH={PATH}",
                "TERM=xterm-256color",
                "XDG_RUNTIME_DIR=/run/user/1000",
                *("dbus-run-session", "--", "xvfb-run", "-a"),
                *("python3", __file__, "as-user", *commands),
            ],
            check=False,
            capture_output=True,
            text=True,
            errors="replace",
            stdin=subprocess.DEVNULL,
        )
        lines = []
        for line in run.stdout.splitlines():
            if line.startswith('{"command"'):
                lines.append(json.loads(line))
        results += [line for line in lines if "started" not in line]
        subprocess.run(["pkill", "-KILL", "-u", "tester"], check=False)
        if not lines:
            sys.exit(f"the commands could not be tried:\n{run.stderr[-2000:]}")
        if "started" not in lines[-1]:
            break  # the end, or no time left
        killer = lines[-1]["command"]
        results.append({"command": killer, "killed_the_session": True})
        commands = commands[commands.index(killer) + 1 :]
    return results


def debian_packages() -> set[str]:
    """Names of the installed packages (Debian only)."""
    text = subprocess.run(
        ["dpkg-query", "-W", "-f", "${db:Status-Status} ${Package}\\n"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return {
        line.split()[1] for line in text.splitlines() if line.startswith("installed ")
    }


def debian_config_files() -> set[str]:
    """Configuration files kept by removed packages: what plumeau's deb
    plugin finds."""
    text = subprocess.run(
        ["dpkg-query", "-W", "-f", "${db:Status-Status}\\n${Conffiles}\\n"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    found = set()
    removed = False
    for line in text.splitlines():
        if line.startswith(" "):
            if removed:
                found.add(line.split()[0])
        elif line:
            removed = line == "config-files"
    return found


def topmost(paths: set[str]) -> list[str]:
    """A new folder is listed once, without what it holds."""
    return sorted(p for p in paths if not {str(x) for x in Path(p).parents} & paths)


def cmd_inside(args: argparse.Namespace) -> None:
    distro = distro_named(args.distro)
    present = subprocess.run(
        ["sh", "-c", distro.files.format(args.package)],
        check=False,
        capture_output=True,
    )
    if present.returncode == 0:
        sys.exit("already in the image: use one without --preinstall")
    imitate_desktop()
    system_before = system_snapshot()
    users_before = users()
    before = snapshot()
    debian = args.distro == "debian"
    packages_before = debian_packages() if debian else set()
    package_manager(distro.install, args.package)
    came_with = debian_packages() - packages_before if debian else set()
    files = package_manager(distro.files, args.package).splitlines()
    commands = commands_of(args.package, files)
    tried = try_commands(commands[:MAX_COMMANDS])
    work = sorted(os.listdir(WORK))[:20] if os.path.isdir(WORK) else []

    package_manager(distro.remove, args.package)
    after = snapshot()
    # files of the packages still there (kept dependencies) are not leftovers
    owned = package_manager(distro.owned, "").splitlines()
    not_new = system_before | {line.rstrip("/") for line in owned}
    left = system_snapshot() - not_new
    system = {"after_remove": topmost(left)}
    if debian:
        known = debian_config_files()
        known |= {str(folder) for path in known for folder in Path(path).parents}
        system["not_config_files"] = topmost(left - known)
        package_manager(distro.purge, args.package)
        system["after_purge"] = topmost(system_snapshot() - not_new)
    system["users"] = sorted(users() - users_before)
    json.dump(
        {
            "package": args.package,
            # Debian: what was installed with it, to tell whose a leftover is
            "installed_with": sorted(came_with - {args.package}),
            "commands": tried,
            "commands_total": len(commands),
            # files made in the current folder: the result of the command,
            # not a leftover
            "work_folder": work,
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
        indent=1,
    )


# -------------------------------------------------------------- report ----


def cmd_report(args: argparse.Namespace) -> None:
    """Only the packages that left something in the home."""
    print(
        "| Package | Left in the home after uninstall (observed) "
        "| By which command | Also written, shared with other apps |"
    )
    print("|---|---|---|---|")
    for file in sorted(results_folder(DISTROS[args.distro]).glob("*.json")):
        data = json.loads(file.read_text())
        own: list[str] = []
        shared: list[str] = []
        for i in data["leftovers"]:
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
        print(f"| {data['package']} | {cell(own)} | {cell(makers)} | {cell(shared)} |")


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    parser.add_argument("--distro", choices=DISTROS, default="debian")
    sub = parser.add_subparsers(dest="action", required=True)
    run = sub.add_parser("run")
    run.add_argument("packages", nargs="*")
    run.add_argument("--from-file", type=Path, help="file listing more packages")
    run.add_argument("--jobs", type=int, default=1, help="packages at the same time")
    run.add_argument(
        "--skip-done", action="store_true", help="skip packages that have a result"
    )
    run.add_argument(
        "--preinstall",
        type=Path,
        help="file listing common libraries to install once, in the image",
    )
    run.add_argument("--apt-proxy", help="Debian: address of an apt cache")
    run.add_argument(
        "--keep-image", action="store_true", help="use the image of the last run"
    )
    inside = sub.add_parser("inside")  # used by `run`, inside the container
    inside.add_argument("package")
    as_user = sub.add_parser("as-user")  # used by `inside`
    as_user.add_argument("commands", nargs="+")
    sub.add_parser("report")
    args = parser.parse_args()
    globals()[f"cmd_{args.action.replace('-', '_')}"](args)


if __name__ == "__main__":
    main()
