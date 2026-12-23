#!/usr/bin/env python3
"""Survey what a fresh desktop puts in the home folder, before any app.

The other surveys measure what one app adds, in containers with no desktop.
This one measures the starting point: the home folder of a new user right
after the first logins on a system just installed. plumeau must never offer
these files.

    survey_desktop.py list                 the systems it knows
    survey_desktop.py fetch NAME [NAME...] download their live images
    survey_desktop.py run NAME [NAME...]   log in twice, list the home folder
    survey_desktop.py report               Markdown table from the results
    survey_desktop.py base                 the paths alone, for data/base-files-*.txt

How a system is measured: the live image of the distribution holds, in one or
several "squashfs" files, the very system its installer copies to the disk.
We mount them read only, with an empty layer on top that receives every write
(an "overlay"), and start the result in a container with systemd-nspawn. A new
user is created, then its desktop session is opened for real (systemd, D-Bus,
PAM, the session command of the distribution), closed, and opened again.

Needs root, about 10 GB of disk per system, and the commands systemd-nspawn,
Xvfb, nsenter, curl and xorriso. Use a machine you can throw away. There is no graphics card
in the container: X11 sessions draw on an invisible screen (Xvfb), Wayland
ones on a virtual monitor. There is no network either, as on a computer whose
Wi-Fi is not set up yet.
"""

import argparse
import fcntl
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

from desktop_images import SINGLE, SYSTEMS, TWO_LAYERS, System

OUT = Path(__file__).resolve().parent / "out"
RESULTS = OUT / "results-desktop"
IMAGES = OUT / "images"
LAYERS = OUT / "layers"
MOUNTS = Path("/run/plumeau-desktop")
PLUMEAU = MOUNTS / "plumeau"  # this very repository, installed
USER = "tester"
UNIT = "plumeau-desktop.service"
QUIET = 20  # the desktop has settled after this long without a new file
LONGEST = 150  # stop waiting then, settled or not

# Names that change from one computer, or one login, to the next.
CHANGING = re.compile(r"ksycoca\d_|[0-9a-f]{32}|:\d+\.lock$")

# There after the first login, yet not the desktop's own: settings that the
# distribution prepares for apps, installed or not. They must stay out of the
# list of base files, or no definition could ever offer them.
NOT_BASE = {
    "~/.config/BraveSoftware",  # Zorin
    "~/.config/Webcamoid",  # Ubuntu MATE, and the next two
    "~/.config/smplayer",
    "~/.config/tilda",
    "~/.config/atril",  # Xubuntu, and the next two
    "~/.config/hexchat",
    "~/.config/libreoffice",
    "~/.config/cpupower_gui",  # Ubuntu Studio, and the next two
    "~/.config/korgacrc",
    "~/.local/share/akregator",
    "~/core",  # a program that crashed during the measure, for want of hardware
}

# Folders whose direct children each belong to one program.
PARENTS = {
    "~/.cache",
    "~/.config",
    "~/.config/autostart",
    "~/.local",
    "~/.local/share",
    "~/.local/state",
    "~/.var",
    "~/.var/app",
}

# Compositors need a screen: give the ones started by a systemd unit a virtual
# one. The others read an environment variable (see the session unit below).
VIRTUAL_SCREEN = {
    "org.gnome.Shell@.service": "--headless --virtual-monitor 1920x1080",
    "org.gnome.Shell@wayland.service": "--headless --virtual-monitor 1920x1080",
    "org.gnome.Shell@user.service": "--headless --virtual-monitor 1920x1080",
    "plasma-kwin_wayland.service": "--virtual",
}

# Ubuntu installs its first snaps at the first boot. That cannot work in a
# container and blocks the boot; snaps keep their files in ~/snap anyway.
MASKED = ["snapd.service", "snapd.socket", "snapd.seeded.service"]


def entries(files: dict[str, int]) -> dict[str, int]:
    """Group a listing by entry: ~/.config/dconf, ~/.bashrc, ~/.config/x.conf.

    The size is the total of the files inside.
    """
    found: dict[str, int] = {}
    for path, size in files.items():
        if path in PARENTS:
            continue
        entry = path
        while (parent := entry.rpartition("/")[0]) not in PARENTS | {"~"}:
            entry = parent
        found[entry] = found.get(entry, 0) + size
    return found


def snapshot(home: Path) -> dict[str, int]:
    """Every file and folder under the home, with its size (0 for folders)."""
    found: dict[str, int] = {}
    for root, dirs, files in os.walk(home):
        for name in dirs + files:
            path = os.path.join(root, name)
            try:
                size = os.lstat(path).st_size if name in files else 0
            except FileNotFoundError:
                continue  # a temporary file, already gone
            found["~/" + os.path.relpath(path, home)] = size
    return found


# ------------------------------------------------------- the container ----


@contextmanager
def mounted(name: str) -> Iterator[Path]:
    """The installed system, writable: the image itself is never changed."""
    base, layer = MOUNTS / name, LAYERS / name
    MOUNTS.mkdir(exist_ok=True)
    lock = (MOUNTS / f"{name}.lock").open("w")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)  # never the same one twice
    shutil.rmtree(layer, ignore_errors=True)
    folders = [base / "root", layer / "upper", layer / "work"]
    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)
    done: list[Path] = []

    def mount(target: Path, *options: str) -> None:
        subprocess.run(["mount", *options, str(target)], check=True)
        done.append(target)

    try:
        lower: list[str] = []
        for number, file in enumerate(sorted((IMAGES / name).iterdir())):
            target = base / str(number)
            target.mkdir(exist_ok=True)
            mount(target, "-o", "loop,ro", str(file))
            lower.insert(0, str(target))  # overlay wants the top layer first
        options = f"lowerdir={':'.join(lower)},upperdir={folders[1]}"
        options += f",workdir={folders[2]}"
        mount(base / "root", "-t", "overlay", "overlay", "-o", options)
        yield base / "root"
    finally:
        for target in reversed(done):
            subprocess.run(["umount", "-l", str(target)], check=False)
        shutil.rmtree(layer, ignore_errors=True)
        lock.close()


@contextmanager
def screen() -> Iterator[int]:
    """An invisible X11 screen on the host; its number."""
    read, write = os.pipe()
    command = ["Xvfb", "-displayfd", str(write), "-ac", "-nolisten", "tcp"]
    server = subprocess.Popen(
        [*command, "-screen", "0", "1920x1080x24"],
        pass_fds=[write],
        stderr=subprocess.DEVNULL,
    )
    os.close(write)
    try:
        with os.fdopen(read) as pipe:
            yield int(pipe.readline())
    finally:
        server.terminate()
        server.wait()


@contextmanager
def booted(name: str, root: Path) -> Iterator[int]:
    """Start the system without its login screen; the process id of its init."""
    command = ["systemd-nspawn", "--quiet", "--boot", f"--directory={root}"]
    command += ["--register=no", "--keep-unit", "--private-network"]
    command += ["--capability=all", "--link-journal=no", "--console=pipe"]
    command += ["--bind=/tmp/.X11-unix:/run/host-x11", f"--machine={name}"]
    command += [f"--bind-ro={PLUMEAU}:/run/host-plumeau"]
    log = (OUT / f"{name}.console.log").open("w")
    nspawn = subprocess.Popen(
        [*command, "systemd.unit=multi-user.target"],
        env={**os.environ, "SYSTEMD_NSPAWN_UNIFIED_HIERARCHY": "1"},
        stdin=subprocess.DEVNULL,
        stdout=log,
        stderr=log,
    )
    try:
        children = Path(f"/proc/{nspawn.pid}/task/{nspawn.pid}/children")
        init = 0
        for _ in range(120):
            time.sleep(1)
            if nspawn.poll() is not None:
                raise RuntimeError(f"the container stopped, see {log.name}")
            init = init or int((children.read_text().split() or ["0"])[0])
            if init:
                state = inside(init, "systemctl is-system-running").stdout.strip()
                if state in ("running", "degraded"):
                    break
        else:
            print(f"{name}: still starting after 2 minutes, going on")
        yield init
    finally:
        nspawn.terminate()
        try:
            nspawn.wait(30)
        except subprocess.TimeoutExpired:
            nspawn.kill()
            nspawn.wait()
        log.close()


def inside(init: int, script: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["nsenter", "-t", str(init), "-a", "/bin/bash", "-c", script],
        check=False,
        capture_output=True,
        text=True,
        errors="replace",
        stdin=subprocess.DEVNULL,
    )


# --------------------------------------------------------- the session ----


def session_file(root: Path, session: str) -> tuple[str, dict[str, str]]:
    """Where the login screen finds this session: (x11 or wayland, its keys)."""
    for kind, folder in (("wayland", "wayland-sessions"), ("x11", "xsessions")):
        file = root / "usr/share" / folder / f"{session}.desktop"
        if file.exists():
            keys = re.findall(r"^(\w+)\s*=\s*(.*)$", file.read_text(), re.MULTILINE)
            return kind, dict(reversed(keys))  # the first one wins
    known = sorted(
        str(f.relative_to(root)) for f in root.glob("usr/share/*sessions/*.desktop")
    )
    raise RuntimeError(f"no session {session!r}, the image has {known}")


def prepare(root: Path, session: str, display: int) -> str:
    """Write the unit that logs in, as the login screen would."""
    kind, keys = session_file(root, session)
    desktop = keys.get("DesktopNames", session).strip(";").replace(";", ":")
    environment = {
        "XDG_SESSION_TYPE": kind,
        "XDG_SESSION_CLASS": "user",
        "XDG_SEAT": "seat0",  # a session at the computer, not over SSH
        "XDG_SESSION_DESKTOP": session,
        "XDG_CURRENT_DESKTOP": desktop,
        "DESKTOP_SESSION": session,
        "LANG": "en_US.UTF-8",
        "LIBGL_ALWAYS_SOFTWARE": "1",
    }
    if kind == "x11":
        environment["DISPLAY"] = f":{display}"
        command = ["/etc/X11/Xsession", keys["Exec"]]
        if not (root / "etc/X11/Xsession").exists():
            command = ["/bin/bash", "-lc", keys["Exec"]]
    else:
        # labwc, wayfire, sway: draw nowhere, and do without a mouse
        environment |= {"WLR_BACKENDS": "headless", "WLR_LIBINPUT_NO_DEVICES": "1"}
        command = ["/bin/bash", "-lc", f"exec {keys['Exec']}"]
        if session == "cosmic":  # no virtual monitor: a window on Xvfb instead
            environment |= {"COSMIC_BACKEND": "winit", "DISPLAY": f":{display}"}

    # Recent systemd leaves the session one privilege (waking the computer up)
    # that a login screen loses on the way, and that bubblewrap, which GTK
    # starts to load each icon, refuses.
    command = ["setpriv", "--inh-caps=-all", "--ambient-caps=-all", *command]

    lines = ["[Service]", f"User={USER}", "PAMName=login", "WorkingDirectory=~"]
    lines += [f'Environment="{key}={value}"' for key, value in environment.items()]
    lines += [f"ExecStart=/usr/bin/{shlex.join(command).replace('%', '%%')}"]
    (root / "etc/systemd/system" / UNIT).write_text("\n".join(lines) + "\n")

    for unit in MASKED:
        mask = root / "etc/systemd/system" / unit
        mask.unlink(missing_ok=True)
        mask.symlink_to("/dev/null")

    for unit, options in VIRTUAL_SCREEN.items():
        file = root / "usr/lib/systemd/user" / unit
        if not file.exists():
            continue
        start = re.search(r"^ExecStart=(.*)$", file.read_text(), re.MULTILINE)
        assert start, file
        override = root / "etc/systemd/user" / f"{unit}.d" / "screen.conf"
        override.parent.mkdir(parents=True, exist_ok=True)
        override.write_text(
            f"[Service]\nExecStart=\nExecStart={start.group(1)} {options}\n"
        )
    return kind


def settle(home: Path) -> dict[str, int]:
    """Wait until no new file has appeared for a while."""
    started = changed = time.monotonic()
    files = snapshot(home)
    while time.monotonic() - changed < QUIET:
        if time.monotonic() - started > LONGEST:
            break
        time.sleep(2)
        now = snapshot(home)
        if now.keys() - files.keys():
            changed = time.monotonic()
        files = now
    return files


def measure(name: str, system: System) -> dict[str, Any]:
    with mounted(name) as root, screen() as display:
        kind = prepare(root, system.session, display)
        home = root / "home" / USER
        with booted(name, root) as init:
            shell = f"useradd --create-home --shell /bin/bash {USER}"
            made = inside(
                init,
                f"{shell} && echo {USER}:{USER} | chpasswd; "
                "mkdir -p /tmp/.X11-unix && "
                f"ln -sf /run/host-x11/X{display} /tmp/.X11-unix/X{display}",
            )
            if made.returncode:
                raise RuntimeError(made.stderr)
            stages = [snapshot(home)]
            running: list[str] = []
            for _ in range(2):
                inside(init, f"systemctl start --no-block {UNIT}")
                time.sleep(5)
                stages.append(settle(home))
                if not running:
                    ps = inside(init, f"ps -u {USER} -o comm= | sort -u")
                    running = ps.stdout.split()
                    if kind == "x11":
                        picture = RESULTS / f"{name}.png"
                        subprocess.run(
                            ["import", "-display", f":{display}"]
                            + ["-window", "root", str(picture)],
                            check=False,
                        )
                inside(init, f"loginctl terminate-user {USER}; systemctl stop {UNIT}")
                time.sleep(5)
                stages.append(snapshot(home))
            scan = inside(
                init,
                f"runuser -u {USER} -- env HOME=/home/{USER} "
                "PYTHONPATH=/run/host-plumeau PYTHONDONTWRITEBYTECODE=1 "
                "python3 /run/host-plumeau/bin/plumeau scan --json",
            )
            journal = inside(init, "journalctl --no-pager -b | tail -3000").stdout
            (OUT / f"{name}.journal.log").write_text(journal)
    seen: dict[str, int] = {}
    for stage in stages:
        seen |= stage
    return {
        "name": name,
        "url": system.url,
        "session": system.session,
        "session_type": kind,
        "running": running,
        "desktop_ran": system.process in running,
        "from_skel": sorted(entries(stages[0])),
        # plumeau itself, on this fresh system: anything it finds is a mistake
        "plumeau_scan": json.loads(scan.stdout) if scan.stdout else scan.stderr,
        "entries": dict(sorted(entries(seen).items())),
        "gone_after_logout": sorted(set(entries(seen)) - set(entries(stages[-1]))),
        "files": dict(sorted(seen.items())),
    }


# -------------------------------------------------------- the commands ----


def cmd_list(args: argparse.Namespace) -> None:
    for name, system in SYSTEMS.items():
        print(f"{name:28} {system.session:18} {system.url}")


def cmd_fetch(args: argparse.Namespace) -> None:
    """Download each image and keep only the system inside it."""
    for name in args.names:
        folder = IMAGES / name
        if folder.exists():
            continue
        image = IMAGES / f"{name}.iso"
        if not image.exists():
            IMAGES.mkdir(parents=True, exist_ok=True)
            part = image.with_suffix(".part")
            url = SYSTEMS[name].url
            subprocess.run(["curl", "-fsSL", "-o", str(part), url], check=True)
            part.rename(image)
        unpacked = IMAGES / f"{name}.unpacking"
        shutil.rmtree(unpacked, ignore_errors=True)
        unpacked.mkdir()
        command = ["xorriso", "-osirrox", "on", "-indev", str(image)]
        listing = subprocess.run(
            [*command, "-find", "/", "-name", "*.squashfs"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        ).stdout.split("\n")
        found = [line.strip("'/") for line in listing]
        layout = [file for file in found if file.endswith("/" + SINGLE)]
        if set(TWO_LAYERS) <= set(found):
            layout = TWO_LAYERS
        if not layout:
            sys.exit(f"{name}: unknown layout, the image has {found}")
        for number, squashfs in enumerate(layout):
            target = unpacked / f"{number}.squashfs"
            command += ["-extract", f"/{squashfs}", str(target)]
        subprocess.run(command, check=True, stderr=subprocess.DEVNULL)
        unpacked.rename(folder)
        image.unlink()


def cmd_run(args: argparse.Namespace) -> None:
    if os.geteuid() != 0:
        sys.exit("run as root: it mounts disk images")
    RESULTS.mkdir(parents=True, exist_ok=True)
    if not PLUMEAU.exists():
        repository = str(Path(__file__).resolve().parents[2])
        pip = [sys.executable, "-m", "pip", "install", "--quiet", "--no-deps"]
        subprocess.run([*pip, "--target", str(PLUMEAU), repository], check=True)
    for name in args.names:
        data = measure(name, SYSTEMS[name])
        (RESULTS / f"{name}.json").write_text(json.dumps(data, indent=1) + "\n")
        state = "ran" if data["desktop_ran"] else "DID NOT RUN"
        print(f"{name}: desktop {state}, {len(data['entries'])} entries")
        print(f"  plumeau scan: {json.dumps(data['plumeau_scan'])[:300]}")


def cmd_report(args: argparse.Namespace) -> None:
    """Two tables: what was measured, then which systems create each entry."""
    results = [json.loads(f.read_text()) for f in sorted(RESULTS.glob("*.json"))]
    where: dict[str, list[str]] = {}
    print("| System | Session | Desktop ran | Entries | From /etc/skel |")
    print("|---|---|---|---|---|")
    for data in results:
        ran = "yes" if data["desktop_ran"] else "**no**"
        session = f"{data['session']} ({data['session_type']})"
        skel = len(data["from_skel"])
        entries_found = [e for e in data["entries"] if e != "~/core"]
        print(f"| {data['name']} | {session} | {ran} | {len(entries_found)} | {skel} |")
        for entry in entries_found:
            # The same name on every computer: its checksum tells nothing here
            place = re.sub(r"[0-9a-f]{32}|(?<=ksycoca\d_).*", "*", entry)
            where.setdefault(place, []).append(data["name"])
    print(f"\n| Path | Systems ({len(results)} in all) |\n|---|---|")
    for place, names in sorted(where.items()):
        text = "all" if len(names) == len(results) else ", ".join(names)
        print(f"| `{place}` | {text} |")


def cmd_base(args: argparse.Namespace) -> None:
    """The list that the tests read: no app definition may claim these."""
    where: set[str] = set()
    for file in RESULTS.glob("*.json"):
        data = json.loads(file.read_text())
        # Flatpak folders are the flatpak plugin's business.
        where |= {
            entry
            for entry in data["entries"]
            if data["desktop_ran"]
            and not entry.startswith("~/.var/")
            and entry not in NOT_BASE
            and not CHANGING.search(entry)
        }
    print("\n".join(sorted(where)))


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    commands = parser.add_subparsers(required=True)
    commands.add_parser("list").set_defaults(run=cmd_list)
    for name, function in (("fetch", cmd_fetch), ("run", cmd_run)):
        command = commands.add_parser(name)
        command.add_argument("names", nargs="+", choices=SYSTEMS, metavar="NAME")
        command.set_defaults(run=function)
    commands.add_parser("report").set_defaults(run=cmd_report)
    commands.add_parser("base").set_defaults(run=cmd_base)
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
