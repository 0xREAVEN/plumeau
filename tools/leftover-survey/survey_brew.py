#!/usr/bin/env python3
"""Survey what Homebrew packages leave on Linux after `brew uninstall`.

Same measure as survey_native.py, for Homebrew, which Bazzite ships. Two
things differ. Most of its packages are commands for the terminal, without a
menu entry: their commands are started one by one in a terminal. And Homebrew
keeps everything in one folder of its own, the prefix
(/home/linuxbrew/.linuxbrew): what stays there is compared too.

    survey_brew.py list [--top N]      most installed packages with a command
    survey_brew.py common [--top N]    libraries that many of them need
    survey_brew.py run PKG [PKG...]    install, launch, uninstall, compare
        [--jobs N] [--skip-done] [--preinstall FILE]     as survey_native.py
    survey_brew.py report              Markdown table
    survey_brew.py cleanup             remove the images

For each package, in a fresh container:
  1. install it, snapshot the home ("before"; the prefix: before the install);
  2. start each of its commands (6 at most) in a terminal, with --help then
     with nothing, then its service if it has one (a database...);
  3. run the test that Homebrew has for it (`brew test`), a short real use of
     the package in an empty home of its own. What it writes there is kept
     apart ("test_home"): the test can write some of these files itself, to
     have something to work on. A test that needs other packages is run last,
     after a second install, so that they do not add leftovers;
  4. `brew uninstall`, then `brew autoremove` for the dependencies nothing
     else needs, and snapshot again: what is new is a leftover.
"""

import argparse
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path
from typing import Any

from survey import (
    LABEL,
    OUT,
    cell,
    fetch_json,
    human,
    in_parallel,
    low_disk,
    new_roots,
    run_container,
    snapshot,
)
from survey_native import is_shared

BASE = "ghcr.io/homebrew/brew:latest"
IMAGE = "plumeau-survey-brew:latest"
PREINSTALLED = "plumeau-survey-brew-preinstalled:latest"
RESULTS = OUT / "results-brew"
PREFIX = "/home/linuxbrew/.linuxbrew"
API = "https://formulae.brew.sh/api"
MAX_COMMANDS = 6

# The user owns the prefix, as on Bazzite, and cannot become root.
# Packages come from the copy of the catalogue in the image, not from the
# online one: `brew test` refuses a package that is not its latest version.
DOCKERFILE = f"""\
FROM {BASE}
USER root
RUN apt-get update && apt-get install -y --no-install-recommends \\
      python3 xvfb xauth dbus procps && rm -rf /var/lib/apt/lists/*
RUN rm -f /etc/sudoers.d/* && sed -i '/^linuxbrew/d' /etc/sudoers \\
    && usermod -l tester -d /home/tester linuxbrew \\
    && install -d -o tester -g linuxbrew /home/tester /brew-cache \\
    && install -d -m 700 -o tester -g linuxbrew /run/user/1000 \\
    && cd /home/tester && install -d -o tester -g linuxbrew .config .cache \\
       .local .local/share .local/state \\
       Desktop Documents Downloads Music Pictures Videos
ENV HOME=/home/tester USER=tester XDG_RUNTIME_DIR=/run/user/1000 \\
    HOMEBREW_CACHE=/brew-cache HOMEBREW_NO_ANALYTICS=1 HOMEBREW_DEVELOPER=1 \\
    HOMEBREW_NO_AUTO_UPDATE=1 HOMEBREW_NO_INSTALL_FROM_API=1 \\
    HOMEBREW_NO_INSTALL_CLEANUP=1 HOMEBREW_NO_ENV_HINTS=1 HOMEBREW_NO_COLOR=1
USER tester
WORKDIR /home/tester
# the first `brew test` installs what all the tests need
RUN brew install hello && brew test hello && brew uninstall hello \\
    && rm -rf /home/tester/.homebrew
"""


# --------------------------------------------------------------- lists ----


def formulas(top: int) -> list[dict[str, Any]]:
    """The packages for Linux that have a command, most installed first."""
    url = f"{API}/analytics/install-on-request/homebrew-core/90d.json"
    installs = {
        name: int(rows[0]["count"].replace(",", ""))
        for name, rows in fetch_json(url)["formulae"].items()
    }
    found = [
        formula
        for formula in fetch_json(f"{API}/formula.json")
        if formula.get("executables")
        and not formula["disabled"]
        and {"x86_64_linux", "all"}
        & set(formula["bottle"].get("stable", {}).get("files", {}))
    ]
    found.sort(key=lambda f: (-installs.get(f["name"], 0), f["name"]))
    return found[:top]


def cmd_list(args: argparse.Namespace) -> None:
    for formula in formulas(args.top):
        print(formula["name"])


def cmd_common(args: argparse.Namespace) -> None:
    """The dependencies of at least 2 % of the packages, direct or not."""
    direct = {f["name"]: f["dependencies"] for f in fetch_json(f"{API}/formula.json")}
    wanted = formulas(args.top)
    count: Counter[str] = Counter()
    for formula in wanted:
        needed: set[str] = set()
        todo = [formula["name"]]
        while todo:
            new = set(direct.get(todo.pop(), [])) - needed
            needed |= new
            todo += new
        count.update(needed)
    for name in sorted(n for n, times in count.items() if times >= len(wanted) * 0.02):
        print(name)


# ----------------------------------------------------------------- run ----


def build(image: str, dockerfile: str) -> None:
    subprocess.run(
        ["docker", "build", "-q", "--label", LABEL, "-t", image, "-"],
        check=True,
        input=dockerfile.encode(),
        env={**os.environ, "DOCKER_BUILDKIT": "0"},
    )


def cmd_run(args: argparse.Namespace) -> None:
    if subprocess.run(
        ["docker", "image", "inspect", IMAGE], check=False, capture_output=True
    ).returncode:
        build(IMAGE, DOCKERFILE)
    common: list[str] = []
    if args.preinstall:
        common = args.preinstall.read_text().split()
        build(PREINSTALLED, f"FROM {IMAGE}\nRUN brew install {' '.join(common)}\n")
    RESULTS.mkdir(parents=True, exist_ok=True)
    packages = args.packages
    if args.skip_done:
        packages = [p for p in packages if not (RESULTS / f"{p}.json").exists()]
    here = os.path.dirname(os.path.abspath(__file__))

    def work(package: str, slot: int) -> str:
        while low_disk(4):  # wait for others to end, and free their space
            time.sleep(5)
        # a library that is already there could not be measured
        image = PREINSTALLED if common and package not in common else IMAGE
        script = ["python3", "/survey/survey_brew.py", "inside", package]
        output, error = run_container(
            # --init: ended processes do not pile up
            ["--init", "-v", f"{here}:/survey:ro", image]
            # one session D-Bus for all the commands
            + ["dbus-run-session", "--", *script]
        )
        if error:
            return f"   FAILED:\n{error}"
        (RESULTS / f"{package}.json").write_text(output)
        data = json.loads(output)
        return (
            f"   home: {[i['path'] for i in data['leftovers']]}, "
            f"prefix: {[i['path'] for i in data['prefix']]}, test "
            f"{data['test']}: {[i['path'] for i in data['test_home']]}"
        )

    in_parallel(packages, args.jobs, work)


# ------------------------------------------- inside the container only ----


def brew(*args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["brew", *args],
        check=False,
        capture_output=True,
        text=True,
        errors="replace",
        stdin=subprocess.DEVNULL,
    )
    if args[0] == "install":
        # free the disk at once: big packages take gigabytes twice otherwise
        shutil.rmtree("/brew-cache/downloads", ignore_errors=True)
    if check and result.returncode != 0:
        sys.exit(f"brew {' '.join(args)} failed:\n{result.stderr[-3000:]}")
    return result


def prefix_snapshot() -> dict[str, int]:
    """The files of the prefix that belong to no installed package.

    Homebrew puts links to the files of its packages in bin, share... Links
    that work belong to a package that is still there, and so do the folders
    that hold them. Broken links are what a removed package left.
    """
    found: dict[str, int] = {}
    folders: set[str] = set()  # folders with a working link
    # the packages themselves, the links to them, Homebrew's own code and records
    ours = ("Cellar", "opt", "Homebrew", "var/homebrew")
    skipped = {f"{PREFIX}/{name}" for name in ours}
    cellar = f"{PREFIX}/Cellar/"
    for root, dirs, files in os.walk(PREFIX):
        dirs[:] = [d for d in dirs if os.path.join(root, d) not in skipped]
        for name in dirs + files:
            path = os.path.join(root, name)
            short = "~/" + os.path.relpath(path, PREFIX)
            # follow one link by hand first: realpath is slow on 24,000 files
            target = ""
            if os.path.islink(path) and os.path.exists(path):
                target = os.path.normpath(os.path.join(root, os.readlink(path)))
                if not target.startswith(cellar):
                    target = os.path.realpath(path)
            if target.startswith(cellar):
                folders.add(root)
            else:
                found[short] = os.lstat(path).st_size if name in files else 0
    linked = {
        f"~/{parent}"
        for folder in folders
        for parent in (
            Path(folder).relative_to(PREFIX),
            *Path(folder).relative_to(PREFIX).parents,
        )
    }
    return {path: size for path, size in found.items() if path not in linked}


def processes() -> set[int]:
    return {int(name) for name in os.listdir("/proc") if name.isdigit()}


def in_terminal(
    command: list[str], seconds: int, env: dict[str, str], folder: str
) -> dict[str, Any]:
    """Run a command in a terminal until it ends, `seconds` at most.

    `script` gives it the terminal; nobody types anything, so a command that
    asks a question reads "end of file", like Ctrl+D.
    """
    already = processes()
    line = f"stty rows 40 cols 120; exec {subprocess.list2cmdline(command)}"
    with tempfile.TemporaryFile() as log:
        run = subprocess.Popen(
            ["script", "-qec", line, "/dev/null"],
            stdin=subprocess.DEVNULL,
            stdout=log,
            stderr=subprocess.STDOUT,
            env={**os.environ, "TERM": "xterm-256color", **env},
            cwd=folder,
        )
        try:
            exit_code: int | None = run.wait(seconds)
        except subprocess.TimeoutExpired:
            exit_code = None
        # Ask everything it started to quit, helpers in the background
        # included, then stop what is left.
        for number, wait in ((signal.SIGTERM, 2.0), (signal.SIGKILL, 0.2)):
            started = processes() - already
            for pid in started:
                try:
                    os.kill(pid, number)
                except ProcessLookupError:
                    pass
            if started:
                time.sleep(wait)
        run.wait()
        log.seek(max(0, log.seek(0, os.SEEK_END) - 600))
        tail = log.read().decode(errors="replace").splitlines()[-5:]
    return {"command": command, "exit_code": exit_code, "log_tail": tail}


def service_command(service: dict[str, Any] | None) -> list[str]:
    """What `brew services start` would run (it needs systemd)."""
    run = (service or {}).get("run", [])
    if isinstance(run, dict):  # one command per system
        run = run.get("linux", [])
    words = [run] if isinstance(run, str) else run
    return [word.replace("$HOMEBREW_PREFIX", PREFIX) for word in words]


def items(before: dict[str, int], after: dict[str, int]) -> list[dict[str, Any]]:
    return [
        {
            "path": path,
            "size": size,
            "contents": sorted(
                p
                for p in after
                if p.startswith(path + "/") and p.count("/") <= path.count("/") + 2
            )[:15],
        }
        for path, size in new_roots(before, after).items()
    ]


def test_home(package: str, source: str) -> tuple[str, list[dict[str, Any]]]:
    """Run Homebrew's own test and list the hidden files of its home."""
    if "test do" not in source:
        return "none", []
    try:
        result = subprocess.run(
            ["brew", "test", "--keep-tmp", package],
            check=False,
            capture_output=True,
            stdin=subprocess.DEVNULL,
            timeout=180,
        )
        outcome = "passed" if result.returncode == 0 else "failed"
    except subprocess.TimeoutExpired:
        outcome = "too long"
    usual = [".config", ".cache", ".local", ".local/share", ".local/state"]
    # ... and two files that Homebrew puts there itself for every test
    before = {f"~/{name}": 0 for name in [*usual, ".bazelrc", ".gitconfig"]}
    found: list[dict[str, Any]] = []
    for home in Path("/var/tmp").glob(f"{package}-test-*"):
        for item in items(before, snapshot(str(home))):
            if item["path"].startswith("~/."):
                # named in the test: maybe written by the test, not the package
                name = item["path"].rsplit("/", 1)[1]
                found.append({**item, "named_in_test": name in source})
    return outcome, found


def cmd_inside(args: argparse.Namespace) -> None:
    package = args.package
    # a virtual screen, for the few packages with a window
    subprocess.Popen(["Xvfb", ":99"], stderr=subprocess.DEVNULL)
    os.environ["DISPLAY"] = ":99"
    prefix_before = prefix_snapshot()
    installed_before = set(brew("list", "--formula", "-1").stdout.split())
    brew("install", package)
    added = set(brew("list", "--formula", "-1").stdout.split()) - installed_before
    info = json.loads(brew("info", "--json=v2", package).stdout)["formulae"][0]
    keg = Path(brew("--prefix", package).stdout.strip())
    # the command named like the package first: usually the main one
    commands = sorted(
        (c for folder in ("bin", "sbin") for c in (keg / folder).glob("*")),
        key=lambda c: (c.name != package, c.name),
    )
    env = {"PATH": f"{keg}/bin:{keg}/sbin:{PREFIX}/bin:{PREFIX}/sbin:/usr/bin:/bin"}
    home = os.environ["HOME"]
    before = snapshot()

    runs = []
    for command in commands[:MAX_COMMANDS]:
        runs.append(in_terminal([command.name, "--help"], 5, env, home))
        runs.append(in_terminal([command.name], 10, env, home))
    service = service_command(info["service"])
    if service:
        folder = (info["service"].get("working_dir") or home).replace(
            "$HOMEBREW_PREFIX", PREFIX
        )
        Path(folder).mkdir(parents=True, exist_ok=True)
        extra = info["service"].get("environment_variables") or {}
        extra = {k: v.replace("$HOMEBREW_PREFIX", PREFIX) for k, v in extra.items()}
        runs.append(in_terminal(service, 15, {**env, **extra}, folder))

    source = Path(brew("formula", package).stdout.strip()).read_text()
    # The test often needs other packages. Without them, run it now, to save
    # a second install; it has its own home, so it hides nothing.
    test_now = not info["test_dependencies"]
    if test_now:
        outcome, in_test = test_home(package, source)
    # Homebrew refuses to remove what another package needs: a library first
    # measured alone can have become one (curl, for a package of the tests).
    said = brew("uninstall", "--ignore-dependencies", package).stderr
    brew("autoremove")
    # ~/.homebrew is Homebrew's own, whatever the package
    after = {p: s for p, s in snapshot().items() if not p.startswith("~/.homebrew")}
    prefix_after = prefix_snapshot()
    if not test_now:
        installed = brew("install", "--include-test", package, check=False)
        if installed.returncode == 0:
            outcome, in_test = test_home(package, source)
        else:
            outcome, in_test = "not installable", []
    json.dump(
        {
            "package": package,
            "version": info["versions"]["stable"],
            "installed_with_it": sorted(added - {package}),
            "commands": len(commands),
            "runs": runs,
            "service": bool(service),
            "leftovers": items(before, after),
            "prefix": items(prefix_before, prefix_after),
            # Homebrew names the configuration files that it keeps
            "brew_said": [w for w in said.split() if w.startswith(PREFIX)],
            "test": outcome,
            "test_home": in_test,
        },
        sys.stdout,
        indent=2,
    )


# -------------------------------------------------------------- report ----


def cmd_report(args: argparse.Namespace) -> None:
    print(
        "| Package | Left in the home (observed) | Left in Homebrew's folder "
        "| Written in the home by Homebrew's own test | Shared with other apps |"
    )
    print("|---|---|---|---|---|")
    for file in sorted(RESULTS.glob("*.json")):
        data = json.loads(file.read_text())
        own: list[str] = []
        tested: list[str] = []
        shared: set[str] = set()
        for key, texts in (("leftovers", own), ("test_home", tested)):
            for i in data[key]:
                if is_shared(i["path"]):
                    shared.add(f"`{i['path']}`")
                else:
                    text = f"`{i['path']}` ({human(i['size'])})"
                    texts.append(text + ("*" if i.get("named_in_test") else ""))
        prefix = [f"`{i['path'][2:]}` ({human(i['size'])})" for i in data["prefix"]]
        # a few packages leave a hundred files: the raw results have them all
        columns = [
            c[:15] + [f"and {len(c) - 15} more"] * (len(c) > 15)
            for c in (own, prefix, tested, sorted(shared))
        ]
        cells = " | ".join(cell(c) for c in columns)
        print(f"| {data['package']} | {cells} |")


def cmd_cleanup(args: argparse.Namespace) -> None:
    subprocess.run(["docker", "image", "rm", PREINSTALLED, IMAGE, BASE], check=False)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    sub = parser.add_subparsers(dest="action", required=True)
    for name in ("list", "common"):
        sub.add_parser(name).add_argument("--top", type=int, default=3000)
    run = sub.add_parser("run")
    run.add_argument("packages", nargs="+")
    run.add_argument("--jobs", type=int, default=1, help="packages at the same time")
    run.add_argument("--skip-done", action="store_true")
    run.add_argument(
        "--preinstall", type=Path, help="file of `common`: installed in the image"
    )
    inside = sub.add_parser("inside")  # used by `run`, inside the container
    inside.add_argument("package")
    sub.add_parser("report")
    sub.add_parser("cleanup")
    args = parser.parse_args()
    globals()[f"cmd_{args.action}"](args)


if __name__ == "__main__":
    main()
