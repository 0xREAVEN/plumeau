#!/usr/bin/env python3
"""Survey what popular Flatpak apps leave in the home folder after uninstall.

Everything that touches Flatpak runs inside throwaway Docker containers, so the
host keeps nothing. Standard library only.

    survey.py apps [--top N]   rank popular apps (pkgstats), match Flathub ids
    survey.py run ID [ID...]   install, launch, uninstall, compare (per app)
                [--jobs N]     ... N apps at a time, each in its own container
                [--skip-done]  ... only the apps that have no result yet
    survey.py runtimes REF...  download runtimes once for all the jobs, e.g.
                               org.gnome.Platform//51 (optional, saves time)
    survey.py report           Markdown table from the results
                [--folder F]   ... from out/F instead of out/results, e.g.
                               results-flatpak-other (not from Flathub)
    survey.py shared           places written by several apps (all formats)
    survey.py cleanup          remove the Docker image and the runtime cache

An ID is a Flathub app id. To measure another branch or another source, write
it [SOURCE:]ID[//BRANCH], for example fedora:org.gnome.Maps//stable; the
sources are listed in REMOTES below. KDE has one source per app, named after
its folder on cdn.kde.org: kde-ark-nightly:org.kde.ark//master.

How `run` works, for each app, in a fresh container whose home only holds the
usual folders (~/.config, ~/Documents...):
  1. read the permissions the app *declares* (flatpak remote-info --show-metadata);
  2. install it, snapshot the home folder ("before");
  3. start it once with --command=true: what appears is created by Flatpak itself;
  4. launch it for real on a virtual screen (Xvfb), 90 seconds by default;
  5. uninstall it (plain `flatpak uninstall`, as a user would) and snapshot again;
  6. everything new between "before" and the last snapshot is a leftover.
"""

from __future__ import annotations  # Slackware 15.0 has Python 3.9

import argparse
import configparser
import json
import os
import pty
import queue
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import uuid
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

IMAGE = "plumeau-survey:latest"
# Flatpak's own install folder, kept in a volume so that runtimes are
# downloaded once. It is left out of the home snapshots.
VOLUME = "plumeau-survey-flatpak"
# Runtimes shared by every job (`survey.py runtimes`), read only during `run`.
# Flatpak finds them there, as if the administrator had installed them.
RUNTIMES_VOLUME = "plumeau-survey-runtimes"
SYSTEM_DIR = "/var/lib/flatpak"
FLATPAK_DIR = "/home/tester/.local/share/flatpak"
LABEL = "plumeau-survey=1"
# Where apps come from. Only sources kept by a known distribution or desktop:
# anyone can publish a Flatpak repository, and `run` starts what is in it.
REMOTES = {
    "flathub": "https://dl.flathub.org/repo/flathub.flatpakrepo",
    "flathub-beta": "https://dl.flathub.org/beta-repo/flathub-beta.flatpakrepo",
    "appcenter": "https://flatpak.elementary.io/repo.flatpakrepo",
    "gnome-nightly": "https://nightly.gnome.org/gnome-nightly.flatpakrepo",
    "fedora": "oci+https://registry.fedoraproject.org",
    "cosmic": "https://apt.pop-os.org/cosmic/cosmic.flatpakrepo",
    "pureos": "https://store.puri.sm/repo/stable/pureos.flatpakrepo",
}
OUT = Path(__file__).resolve().parent / "out"
HOME = "/home/tester"
# Longest time for one app, download included (some are over 1 GB)
TIMEOUT = 1200
# These three options let bubblewrap (Flatpak's own sandbox) start inside the
# container; --privileged is not needed.
SANDBOX = [
    "--security-opt",
    "seccomp=unconfined",
    "--security-opt",
    "apparmor=unconfined",
    "--security-opt",
    "systempaths=unconfined",
]

DOCKERFILE = """\
FROM debian:trixie-slim
RUN apt-get update && apt-get install -y --no-install-recommends \\
      flatpak xvfb xauth dbus-x11 ca-certificates python3 procps \\
    && rm -rf /var/lib/apt/lists/*
RUN useradd -m -u 1000 tester \\
    && install -d -m 700 -o tester -g tester /run/user/1000 \\
    && cd /home/tester && install -d -o tester -g tester .local .local/share \\
       .local/share/flatpak \\
       .config .cache .local/state Desktop Documents Downloads Music Pictures Videos
"""

# Arch package name -> Flathub id, when the ids shipped by the Arch package
# do not match Flathub (checked by hand).
OVERRIDES = {
    "code": "com.visualstudio.code",
    "visual-studio-code-bin": "com.visualstudio.code",
    "firefox": "org.mozilla.firefox",
    "thunderbird": "org.mozilla.thunderbird",
    "chromium": "org.chromium.Chromium",
    "libreoffice-fresh": "org.libreoffice.LibreOffice",
    "libreoffice-still": "org.libreoffice.LibreOffice",
    "steam": "com.valvesoftware.Steam",
    "discord": "com.discordapp.Discord",
    "signal-desktop": "org.signal.Signal",
}

# System or developer tools that happen to ship a desktop file: not apps a
# user installs and removes.
SKIP = {"appstream", "fwupd", "qt6-tools", "qt5-tools"}


# ---------------------------------------------------------------- apps ----


def fetch_json(url: str) -> Any:
    with urllib.request.urlopen(url, timeout=60) as response:
        return json.load(response)


def popular_packages(limit: int) -> list[dict[str, Any]]:
    """Most installed Arch packages, most popular first (pkgstats API)."""
    packages: list[dict[str, Any]] = []
    offset = 0
    while offset < limit:
        page = fetch_json(
            f"https://pkgstats.archlinux.de/api/packages?limit=250&offset={offset}"
        )
        packages += page["packagePopularities"]
        offset += 250
    return packages[:limit]


def desktop_ids_by_package() -> dict[str, set[str]]:
    """Map each Arch package of [extra] to the app ids it ships.

    An app id is the name of a .desktop or metainfo file. Packages without
    one are libraries or command-line tools: they are left out.
    """
    cache = OUT / "extra.files.tar.gz"
    if not cache.exists():
        url = "https://geo.mirror.pkgbuild.com/extra/os/x86_64/extra.files.tar.gz"
        urllib.request.urlretrieve(url, cache)
    ids: dict[str, set[str]] = {}
    with tarfile.open(cache) as db:
        for member in db:
            if not member.name.endswith("/desc"):
                continue
            desc = read_member(db, member)
            name = desc.split("%NAME%\n", 1)[1].split("\n", 1)[0]
            files_member = member.name[: -len("desc")] + "files"
            files = read_member(db, db.getmember(files_member))
            found = set()
            for line in files.splitlines():
                for folder, suffixes in (
                    ("usr/share/applications/", (".desktop",)),
                    ("usr/share/metainfo/", (".metainfo.xml", ".appdata.xml")),
                ):
                    if line.startswith(folder):
                        base = line[len(folder) :]
                        for suffix in suffixes:
                            if base.endswith(suffix) and "/" not in base:
                                found.add(base[: -len(suffix)])
            if found:
                ids[name] = found
    return ids


def read_member(db: tarfile.TarFile, member: tarfile.TarInfo) -> str:
    file = db.extractfile(member)
    assert file is not None, member.name  # only regular files are read
    return file.read().decode()


def cmd_apps(args: argparse.Namespace) -> None:
    # Flathub ids by lower case: Arch ships org.videolan.vlc, Flathub org.videolan.VLC
    flathub = {i.lower(): i for i in fetch_json("https://flathub.org/api/v2/appstream")}
    ids = desktop_ids_by_package()
    apps: list[dict[str, Any]] = []
    seen: set[str] = set()
    for pkg in popular_packages(args.limit):
        name = pkg["name"]
        if name in SKIP:
            continue
        flatpak = OVERRIDES.get(name) or next(
            (
                flathub[i.lower()]
                for i in sorted(ids.get(name, ()))
                if i.lower() in flathub
            ),
            None,
        )
        if flatpak and flatpak not in seen:
            seen.add(flatpak)
            apps.append(
                {"package": name, "popularity": pkg["popularity"], "flatpak": flatpak}
            )
    apps = apps[: args.top]
    (OUT / "apps.json").write_text(json.dumps(apps, indent=2) + "\n")
    for app in apps:
        print(f"{app['popularity']:6.2f}%  {app['package']:<28} {app['flatpak']}")


# ----------------------------------------------------------------- run ----


def docker(*args: str, **kwargs: Any) -> subprocess.CompletedProcess[Any]:
    return subprocess.run(["docker", *args], check=True, **kwargs)


def ensure_image() -> None:
    # The classic builder (DOCKER_BUILDKIT=0) keeps no separate build cache:
    # removing the image in `cleanup` removes everything the build made.
    if (
        subprocess.run(
            ["docker", "image", "inspect", IMAGE], check=False, capture_output=True
        ).returncode
        != 0
    ):
        docker(
            "build",
            "-q",
            "--label",
            LABEL,
            "-t",
            IMAGE,
            "-",
            input=DOCKERFILE.encode(),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,  # the classic builder's deprecation notice
            env={**os.environ, "DOCKER_BUILDKIT": "0"},
        )


def run_container(options: list[str], timeout: int = TIMEOUT) -> tuple[str, str]:
    """`docker run` with limits; returns the output and the error, if any.

    The limits keep one runaway app from starving or blocking the others.
    """
    name = f"plumeau-survey-{uuid.uuid4().hex}"
    limits = ["--memory=4g", "--cpus=2", "--pids-limit=2000"]
    run = subprocess.Popen(
        ["docker", "run", "--rm", "--name", name, "--label", LABEL, *limits, *options],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        output, errors = run.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        # stopping the docker command alone would leave the container running
        subprocess.run(["docker", "kill", name], check=False, capture_output=True)
        run.communicate()
        return "", f"not finished after {timeout} s"
    if run.returncode != 0:
        last_lines = "\n".join(errors.splitlines()[-10:])
        return "", last_lines or f"exit code {run.returncode}"
    return output, ""


def in_parallel(items: list[str], jobs: int, work: Callable[[str, int], str]) -> None:
    """Call work(item, slot) for every item, `jobs` at a time.

    Each call gets a free slot number, from 1 to `jobs`. A slot owns its own
    Docker volume (see slot_volume), so two containers never write to the same
    cache at once. Each app's report is printed in one piece when it is done.
    """
    slots: queue.Queue[int] = queue.Queue()
    for slot in range(1, jobs + 1):
        slots.put(slot)

    def one(item: str) -> None:
        slot = slots.get()
        try:
            report = work(item, slot)
        finally:
            slots.put(slot)
        print(f"== {item}\n{report}", flush=True)

    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(one, items))  # list() re-raises an error from a worker


def slot_volume(name: str, slot: int) -> str:
    # Slot 1 keeps the plain name: the cache of earlier runs is reused.
    return name if slot == 1 else f"{name}-{slot}"


def low_disk(jobs: int) -> bool:
    """Keep the host disk safe: about 4 GB per app running at the same time."""
    return shutil.disk_usage("/").free < jobs * 4 * 2**30


def cmd_run(args: argparse.Namespace) -> None:
    ensure_image()
    (OUT / "results").mkdir(exist_ok=True)
    (OUT / "results-flatpak-other").mkdir(exist_ok=True)

    def work(app_id: str, slot: int) -> str:
        volume = slot_volume(VOLUME, slot)
        docker("volume", "create", "--label", LABEL, volume, stdout=subprocess.DEVNULL)
        if low_disk(args.jobs):
            print(f"   {app_id}: low disk space, removing cached runtimes first")
            docker(
                "run",
                "--rm",
                "-u",
                "tester",
                "-v",
                f"{volume}:{FLATPAK_DIR}",
                IMAGE,
                "flatpak",
                "uninstall",
                "--user",
                "-y",
                "--unused",
                capture_output=True,
            )
        output, error = run_container(
            [
                # The container runs as a plain user, never root.
                "--user",
                "tester",
                *SANDBOX,
                "-v",
                f"{RUNTIMES_VOLUME}:{SYSTEM_DIR}:ro",
                "-v",
                f"{volume}:{FLATPAK_DIR}",
                "-v",
                f"{Path(__file__).resolve()}:/survey.py:ro",
                IMAGE,
                "python3",
                "-I",
                "/survey.py",
                "inside",
                app_id,
                "--seconds",
                str(args.seconds),
            ]
        )
        if error:
            return f"   FAILED:\n{error}"
        result_file(app_id).write_text(output)
        data = json.loads(output)
        return (
            f"   still running at stop: {data['still_running_at_stop']}, "
            f"leftovers: {[item['path'] for item in data['leftovers']]}"
        )

    ids = args.ids
    if args.skip_done:
        ids = [i for i in ids if not result_file(i).exists()]
    in_parallel(ids, args.jobs, work)


def cmd_runtimes(args: argparse.Namespace) -> None:
    ensure_image()
    docker("volume", "create", "--label", LABEL, RUNTIMES_VOLUME)
    script = (
        "flatpak remote-add --system --if-not-exists flathub "
        "https://dl.flathub.org/repo/flathub.flatpakrepo && "
        'flatpak install --system -y --noninteractive flathub "$@"'
    )
    mount = f"{RUNTIMES_VOLUME}:{SYSTEM_DIR}"
    inside = ["sh", "-c", script, "sh", *args.refs]
    docker("run", "--rm", "--label", LABEL, *SANDBOX, "-v", mount, IMAGE, *inside)


# ------------------------------------------- inside the container only ----


def snapshot(home: str = HOME) -> dict[str, int]:
    """Every file and folder under the home, with its size."""
    found: dict[str, int] = {}
    for root, dirs, files in os.walk(home):
        if root == os.path.dirname(FLATPAK_DIR) and "flatpak" in dirs:
            dirs.remove("flatpak")  # Flatpak's install folder, not the app's
        for name in dirs + files:
            path = os.path.join(root, name)
            rel = "~/" + os.path.relpath(path, home)
            found[rel] = os.lstat(path).st_size if name in files else 0
    return found


def new_roots(before: dict[str, int], after: dict[str, int]) -> dict[str, int]:
    """Top-most new paths: a new folder is reported once, not file by file.

    ~/.var and ~/.var/app are never reported themselves: the app's own folder
    inside them is, so that it reads ~/.var/app/<id>.
    """
    roots: dict[str, int] = {}
    for path in sorted(set(after) - set(before) - {"~/.var", "~/.var/app"}):
        if not any(path.startswith(root + "/") for root in roots):
            roots[path] = sum(
                size
                for p, size in after.items()
                if p == path or p.startswith(path + "/")
            )
    return roots


def parse_app(text: str) -> tuple[str, str, str]:
    """Split [SOURCE:]ID[//BRANCH] into (source, id, branch)."""
    source, colon, rest = text.rpartition(":")
    app_id, _, branch = rest.partition("//")
    return source if colon else "flathub", app_id, branch or "stable"


def remote_url(source: str) -> str:
    if source.startswith("kde-"):
        folder = source.removeprefix("kde-")
        return f"https://cdn.kde.org/flatpak/{folder}/{folder}.flatpakrepo"
    return REMOTES[source]


def result_file(text: str) -> Path:
    """Flathub results keep their folder; the other sources share a second one."""
    source, app_id, _ = parse_app(text)
    if source == "flathub":
        return OUT / "results" / f"{app_id}.json"
    group = "kde-nightly" if source.startswith("kde-") else source
    return OUT / "results-flatpak-other" / f"{group}__{app_id}.json"


def flatpak(*args: str) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["flatpak", *args], check=False, capture_output=True, text=True
    )
    if result.returncode != 0:
        sys.exit(f"flatpak {' '.join(args)} failed:\n{result.stderr}")
    return result


def launch(app_id: str, seconds: int) -> subprocess.CompletedProcess[str]:
    """Start the app on a virtual screen and leave it `seconds` seconds.

    The screen stays up for the whole time even if `flatpak run` returns at
    once: some launchers (VS Code) start the real app in the background.
    """
    # After the wait: note if the app still runs, then ask it to quit
    # (SIGTERM, like closing its window) so it can save its settings. An app
    # that ignores it (Element) is killed 10 seconds later.
    script = (
        'flatpak run "$0" & sleep "$1"; '
        # how `flatpak run` itself ended, if it did
        'kill -0 $! 2>/dev/null || { wait $!; echo "APP_EXIT_CODE=$?"; }; '
        # -r S,R,D: a sandbox that ended but was not cleaned up yet ("zombie")
        # does not count
        "pgrep -r S,R,D -x bwrap >/dev/null && echo APP_STILL_RUNNING; "
        # every process but this harness (and survey.py itself, PID 1);
        # names are cut to 15 characters by ps
        "ps -e -o pid=,comm= | grep -vE "
        "' (sh|sleep|ps|grep|Xvfb|xvfb-run|xauth|dbus-daemon|dbus-run-sessio)$' "
        "| awk '$1 != 1 {print $1}' > /tmp/app; "
        "xargs -r kill -TERM < /tmp/app; sleep 10; "
        "xargs -r kill -KILL < /tmp/app 2>/dev/null; true"
    )
    return subprocess.run(
        [
            "dbus-run-session",
            "--",
            "xvfb-run",
            "-a",
            "-s",
            "-screen 0 1280x800x24",
            "sh",
            "-c",
            script,
            app_id,
            str(seconds),
        ],
        check=False,
        capture_output=True,
        text=True,
        errors="replace",  # an app may print bytes that are not text
    )


def stop_everything_else() -> None:
    """Kill what the app may have left running (the container has no init)."""
    for pid in os.listdir("/proc"):
        if pid.isdigit() and int(pid) != os.getpid():
            try:
                os.kill(int(pid), 9)
            except ProcessLookupError:
                pass


def declared(source: str, ref: str) -> dict[str, list[str]]:
    """Home paths the app may write to, read from its metadata (no install)."""
    meta = flatpak("remote-info", "--user", "--show-metadata", source, ref).stdout
    parser = configparser.ConfigParser(interpolation=None, strict=False)
    parser.read_string(meta[meta.index("[Application]") :])
    context: Any = parser["Context"] if parser.has_section("Context") else {}
    return {
        key: [v for v in context.get(key, "").split(";") if v]
        for key in ("filesystems", "persistent")
    }


def refuse_rename(command: list[str]) -> tuple[int, str]:
    """Run `command`, answering "no" to a proposed new name and "yes" otherwise.

    When an app was renamed, `flatpak install -y` installs the new app instead
    of the one asked for. Flatpak only takes answers from a terminal: this
    runs it in one ("pty"). Returns the exit code and what was printed.
    """
    pid, terminal = pty.fork()
    if pid == 0:
        os.execvp(command[0], command)
    printed = pending = ""
    while True:
        try:
            text = os.read(terminal, 4096).decode(errors="replace")
        except OSError:  # how a terminal says that the command has ended
            break
        if not text:
            break
        printed += text
        pending += text
        if re.search(r"\[(Y/n|y/n|y/N|n/Y)\]:? *$", pending):
            question = pending.splitlines()[-1]
            answer = b"n\n" if question.startswith("Replace?") else b"y\n"
            os.write(terminal, answer)
            pending = ""
        elif re.search(r"\[\d+-\d+\]:? *$", pending):  # a numbered choice
            os.write(terminal, b"1\n")
            pending = ""
    return os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1]), printed


def cmd_inside(args: argparse.Namespace) -> None:
    source, app_id, branch = parse_app(args.id)
    ref = f"{app_id}//{branch}"  # a few apps (Wine, QGIS) have several branches
    # Flatpak asks the system bus about parental controls at install time;
    # a private bus stands in for it (the container has no system bus).
    subprocess.run(
        ["dbus-daemon", "--session", "--fork", "--address=unix:path=/tmp/system_bus"],
        check=True,
    )
    os.environ["DBUS_SYSTEM_BUS_ADDRESS"] = "unix:path=/tmp/system_bus"
    os.environ["XDG_RUNTIME_DIR"] = "/run/user/1000"
    os.environ["LANG"] = "C.UTF-8"  # a desktop always sets it; some apps need it
    quiet = ["--user", "-y", "--noninteractive"]
    # Flathub too: apps of the other sources often use its runtimes
    for name in ("flathub", source):
        flatpak("remote-add", "--user", "--if-not-exists", name, remote_url(name))
    result: dict[str, Any] = {
        "id": app_id,
        "source": source,
        "branch": branch,
        "declared": declared(source, ref),
    }
    # Fedora's source needs a session bus: a helper started there gets the token
    install = ["dbus-run-session", "--", "flatpak", "install", "--user"]
    renamed = (
        "End-of-life-rebase" in flatpak("remote-info", "--user", source, ref).stdout
    )
    if renamed:
        code, printed = refuse_rename([*install, source, ref])
    else:
        # A file, not a pipe: that helper stays ten minutes and would hold it open
        with tempfile.TemporaryFile("w+") as log:
            command = [*install, "-y", "--noninteractive", source, ref]
            code = subprocess.run(
                command, check=False, stdout=log, stderr=log
            ).returncode
            log.seek(0)
            printed = log.read()
    if code != 0:
        sys.exit(f"flatpak install {source} {ref} failed:\n{printed[-2000:]}")
    result["renamed"] = renamed

    before = snapshot()
    subprocess.run(
        ["flatpak", "run", "--command=true", app_id], check=False, capture_output=True
    )
    control = snapshot()
    by_flatpak = new_roots(before, control)

    run = launch(app_id, args.seconds)
    stop_everything_else()
    # An app that crashed early still shows what it wrote before crashing.
    result["still_running_at_stop"] = "APP_STILL_RUNNING" in run.stdout
    found = re.search(r"^APP_EXIT_CODE=(\d+)$", run.stdout, re.MULTILINE)
    result["exit_code"] = int(found[1]) if found else None  # null: still running
    result["log_tail"] = (run.stdout + run.stderr).splitlines()[-15:]

    flatpak("uninstall", *quiet, app_id)
    after = snapshot()
    result["leftovers"] = [
        {
            "path": path,
            "size": size,
            "created_by_flatpak": path in by_flatpak,
            # Flatpak creates some folders at start (":create" permissions);
            # what matters is whether the app then wrote inside them
            "size_written_by_app": sum(
                after[p]
                for p in after
                if p not in control and (p == path or p.startswith(path + "/"))
            ),
            # a sample of what is inside, two levels deep, to explain it
            "contents": sorted(
                p
                for p in after
                if p.startswith(path + "/") and p.count("/") <= path.count("/") + 2
            )[:15],
        }
        for path, size in new_roots(before, after).items()
    ]
    json.dump(result, sys.stdout, indent=2)


# -------------------------------------------------------------- report ----

XDG = {
    "xdg-config": "~/.config",
    "xdg-data": "~/.local/share",
    "xdg-cache": "~/.cache",
    "xdg-state": "~/.local/state",
}


def declared_paths(filesystems: list[str]) -> list[str]:
    """Home paths an app may write to, from its declared permissions.

    Read-only entries are left out (the app cannot leave anything there), and
    so are user folders such as xdg-download: what is in them is the user's.
    """
    paths = []
    for entry in filesystems:
        name, _, mode = entry.partition(":")
        if mode == "ro":
            continue
        if name in ("home", "host"):
            paths.append(f"whole home ({name})")
        elif name.startswith("~/"):
            paths.append(name)
        elif name.split("/")[0] in XDG and "/" in name:
            prefix, _, rest = name.partition("/")
            paths.append(f"{XDG[prefix]}/{rest}")
    return paths


def human(size: float) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024:
            return f"{size:.0f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def cmd_report(args: argparse.Namespace) -> None:
    """Print one Markdown table: what was observed, and what was only declared."""
    print(
        "| App | Ran | Left outside ~/.var/app (observed) | ~/.var/app/<id> "
        "| May write to (declared) | Declared, not observed |"
    )
    print("|---|---|---|---|---|---|")
    for file in sorted((OUT / args.folder).glob("*.json")):
        data = json.loads(file.read_text())
        app_id = data["id"]
        # Results from before 2026-12-23 have no source: all came from Flathub
        source = data.get("source", "flathub")
        source = "" if source == "flathub" else f"{source}:"
        own = f"~/.var/app/{app_id}"
        var_app = sum(i["size"] for i in data["leftovers"] if i["path"] == own)
        # ~/.cache/flatpak is Flatpak's own, created whatever the app
        outside = [
            i
            for i in data["leftovers"]
            if i["path"] != own and not i["path"].startswith("~/.cache/flatpak")
        ]
        observed = {i["path"] for i in outside}
        observed |= {p for i in outside for p in i["contents"]}
        declared = declared_paths(data["declared"]["filesystems"])
        declared += [f"{own}/{p} (persist)" for p in data["declared"]["persistent"]]
        not_seen = [
            p
            for p in declared
            if p.startswith("~/") and p not in observed and not p.startswith(own)
        ]
        print(
            f"| {source}{app_id} | {ran_text(data)} "
            f"| {cell([leftover_text(i) for i in outside])} "
            f"| {human(var_app)} | {cell(declared)} | {cell(not_seen)} |"
        )


def ran_text(data: dict[str, Any]) -> str:
    """Whether the app was still running when it was asked to quit.

    Before 2026-12-22 the test was fooled by background helpers and by
    processes that had already ended: those results cannot tell.
    """
    if data.get("exit_code"):  # neither 0 nor null: see cmd_inside
        return f"stopped (error {data['exit_code']})"
    if not data["still_running_at_stop"]:
        return "exited"
    return "yes" if "exit_code" in data else "not known"


def leftover_text(item: dict[str, Any]) -> str:
    """A leftover as a table cell, saying when the app never wrote in it."""
    text = f"`{item['path']}` ({human(item['size'])})"
    if item["created_by_flatpak"] and not item["size_written_by_app"]:
        # a ":create" permission made Flatpak create it, empty, at start
        text += ", empty, made by Flatpak at start"
    return text


def cell(items: list[str]) -> str:
    # A file name can hold bytes that are not text: show them as \udcd4
    text = "<br>".join(items) or "none"
    return text.encode(errors="backslashreplace").decode()


def remove_volumes(name: str) -> None:
    """Remove the volume `name` and the ones of the other slots (name-2...)."""
    found = subprocess.run(
        ["docker", "volume", "ls", "-q", "--filter", f"name={name}"],
        check=False,
        capture_output=True,
        text=True,
    ).stdout.split()
    if found:
        subprocess.run(["docker", "volume", "rm", *found], check=False)


# Result folders (see survey_native.py) and the format each one measured
FORMATS = {
    "results": "flatpak",
    "results-flatpak-other": "flatpak",
    "results-native": "arch",
    "results-deb": "deb",
    "results-rpm": "rpm",
    "results-xbps": "void",
    "results-snap": "snap",
    "results-apk": "apk",
}


def cmd_shared(args: argparse.Namespace) -> None:
    """Places outside ~/.var/app written by at least two different apps.

    Reads every result folder (Flatpak, Arch, Debian, Fedora, snap). The same app
    measured in several formats must not count twice, so the count is the
    highest number of different apps in any one format.
    """
    apps: dict[str, dict[str, set[str]]] = {}  # path -> format -> app names
    for folder in (OUT / name for name in FORMATS):
        for file in folder.glob("*.json"):
            data = json.loads(file.read_text())
            name = data.get("id") or data["package"]
            for item in data["leftovers"]:
                path = item["path"]
                # hashed names (Qt and KDE caches) count as one place
                for prefix in ("~/.cache/qtshadercache-", "~/.cache/ksycoca"):
                    if path.startswith(prefix):
                        path = prefix + "*"
                if not path.startswith("~/.var/app/"):
                    apps.setdefault(path, {}).setdefault(folder.name, set()).add(name)
    print("| Place | Apps | Formats | Examples |")
    print("|---|---|---|---|")
    count = {path: max(map(len, by.values())) for path, by in apps.items()}
    for path in sorted(count, key=lambda p: (-count[p], p)):
        if count[path] >= 2:
            names = sorted(set().union(*apps[path].values()))
            formats = ", ".join(sorted({FORMATS[f] for f in apps[path]}))
            print(f"| `{path}` | {count[path]} | {formats} | {', '.join(names[:4])} |")


def cmd_cleanup(args: argparse.Namespace) -> None:
    """Leave Docker as it was before the survey (base image included)."""
    subprocess.run(["docker", "image", "rm", IMAGE, "debian:trixie-slim"], check=False)
    remove_volumes(VOLUME)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    apps = sub.add_parser("apps")
    apps.add_argument("--top", type=int, default=30)
    apps.add_argument(
        "--limit",
        type=int,
        default=4000,
        help="how many pkgstats packages to look through",
    )
    run = sub.add_parser("run")
    run.add_argument("ids", nargs="+")
    run.add_argument("--seconds", type=int, default=90)
    run.add_argument("--jobs", type=int, default=1, help="apps run at the same time")
    inside = sub.add_parser("inside")  # used by `run`, inside the container
    inside.add_argument("id")
    inside.add_argument("--seconds", type=int, default=90)
    run.add_argument(
        "--skip-done", action="store_true", help="skip apps that have a result"
    )
    runtimes = sub.add_parser("runtimes")
    runtimes.add_argument("refs", nargs="+")
    report = sub.add_parser("report")
    report.add_argument("--folder", default="results")
    sub.add_parser("shared")
    sub.add_parser("cleanup")
    args = parser.parse_args()
    if args.command != "inside":
        OUT.mkdir(exist_ok=True)
    globals()[f"cmd_{args.command}"](args)


if __name__ == "__main__":
    main()
