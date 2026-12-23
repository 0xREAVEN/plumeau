#!/usr/bin/env python3
"""Same survey as survey_native.py, for Gentoo.

Gentoo compiles packages on the user's machine, but also publishes many of them
already built (https://www.gentoo.org/news/2023/12/29/Gentoo-binary.html).
This script measures those.

    survey_gentoo.py fetch             base system, package tree and index
    survey_gentoo.py image             build the image
    survey_gentoo.py plan FILE         which packages each app of FILE needs
    survey_gentoo.py build FILE [--jobs N]
                                       compile the apps of FILE that Gentoo does
                                       not publish already built, before `plan`
    survey_gentoo.py run [--jobs N] [--skip-done] [PKG...]
                                       install, launch, uninstall (all the
                                       planned apps by default)
    survey_gentoo.py report            Markdown table
    survey_gentoo.py cleanup           remove the image

For each app, named "category/package", in a fresh container: install it and its
dependencies with emerge, snapshot the home, launch it 90 seconds, remove the
app and what was installed with it, snapshot again. The system folders are
compared too.
"""

import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import threading
import urllib.request
from pathlib import Path
from typing import Any

from survey import (
    LABEL,
    OUT,
    cell,
    human,
    in_parallel,
    new_roots,
    ran_text,
    run_container,
    snapshot,
)
from survey_native import (
    EXTRA_ARGS,
    HOME_FOLDERS,
    SANDBOX_FAILED,
    desktop_command,
    imitate_desktop,
    is_shared,
    launch,
    system_snapshot,
    users,
)

RELEASES = "https://distfiles.gentoo.org/releases/amd64"
PACKAGES = f"{RELEASES}/binpackages/23.0/x86-64"
SNAPSHOT = "https://distfiles.gentoo.org/snapshots/gentoo-latest.tar.xz"
STAGE = "stage3-amd64-desktop-systemd"  # the base system, with the desktop options

BASE = "plumeau-survey-gentoo-stage3:latest"
IMAGE = "plumeau-survey-gentoo:latest"
# Everything downloaded. Hidden: mypy would read the Python files of the tree.
FILES = OUT / ".gentoo"
TREE = "/var/db/repos/gentoo"  # where Gentoo looks for its package tree
RESULTS = OUT / "results-gentoo"
PLAN = FILES / "plan.json"
COMMON = Path(__file__).resolve().parent / "data" / "gentoo-common-packages.txt"
# Always needed: the virtual screen, and `script` for text-mode apps
SCREEN = "x11-base/xorg-server[xvfb] x11-apps/xauth sys-process/procps"

# The sandboxes protect the machine while a package is built or installed; they
# cannot start in a container, which is thrown away anyway. "merge-sync" waits
# for the disk.
FEATURES = (
    "-sandbox -usersandbox -ipc-sandbox -mount-sandbox -network-sandbox "
    "-pid-sandbox -merge-sync -news binpkg-request-signature"
)
EMERGE = "emerge --quiet --nodeps --oneshot --usepkgonly --color=n"


def mounts() -> list[str]:
    files = FILES.resolve()
    here = Path(__file__).resolve().parent
    return [
        "-v",
        f"{here}:/survey:ro",
        "-v",
        f"{files}/tree:{TREE}:ro",
        "-v",
        f"{files}/packages:/packages:ro",
    ]


# --------------------------------------------------------------- setup ----


def download(url: str, target: Path) -> None:
    """Never leaves half a file under the final name."""
    target.parent.mkdir(parents=True, exist_ok=True)
    part = target.with_name(f"{target.name}.{threading.get_ident()}.part")
    subprocess.run(
        ["curl", "-sSf", "--retry", "5", "--retry-all-errors", "-o", part, url],
        check=True,
    )
    part.rename(target)


def cmd_fetch(args: argparse.Namespace) -> None:
    latest = f"{RELEASES}/autobuilds/latest-{STAGE}.txt"
    with urllib.request.urlopen(latest, timeout=60) as response:
        found = re.search(rf"^\S+/{STAGE}-\S+", response.read().decode(), re.MULTILINE)
    assert found is not None, latest
    download(f"{RELEASES}/autobuilds/{found[0]}", FILES / "stage3.tar.xz")
    download(SNAPSHOT, FILES / "tree.tar.xz")
    download(f"{PACKAGES}/Packages", FILES / "packages" / "Packages")
    (FILES / "tree").mkdir(exist_ok=True)
    subprocess.run(
        ["tar", "-xf", "tree.tar.xz", "-C", "tree", "--strip-components=1"],
        check=True,
        cwd=FILES,
    )


def make_plan(
    image: str, lines: list[str], sources: bool = False
) -> dict[str, dict[str, Any]]:
    """Ask gentoo_plan.py, which needs Portage, in a container."""
    script = ["python3", "/survey/gentoo_plan.py", "plan", "/packages/Packages"]
    if sources:
        script.append("/packages/Sources")
    answer = subprocess.run(
        ["docker", "run", "--rm", "-i", "--label", LABEL, *mounts(), image, *script],
        input="\n".join(lines),
        stdout=subprocess.PIPE,
        text=True,
        check=True,
    )
    plans: dict[str, dict[str, Any]] = json.loads(answer.stdout)
    return plans


def fetch_packages(paths: list[str]) -> None:
    for path in paths:
        target = FILES / "packages" / path
        if not target.exists():
            download(f"{PACKAGES}/{path}", target)


def cmd_image(args: argparse.Namespace) -> None:
    """The base system, a virtual screen, a user, and common libraries.

    The libraries that many apps need are installed once, here (see
    preinstalled_image in survey_native.py).
    """
    known = subprocess.run(
        ["docker", "image", "inspect", BASE], check=False, capture_output=True
    )
    if known.returncode:
        subprocess.run(["docker", "import", FILES / "stage3.tar.xz", BASE], check=True)
    wanted = SCREEN
    if COMMON.exists() and not args.minimal:
        wanted += " " + " ".join(COMMON.read_text().split())
    plan = make_plan(BASE, [wanted])[wanted]
    for problem in plan["problems"] + plan["missing_libraries"]:
        print(f"   {problem}")
    fetch_packages(plan["paths"])
    # `docker build` cannot mount a folder with the classic builder: run the
    # commands in a container and keep the result.
    name = "plumeau-survey-gentoo-build"
    commands = "\n".join(
        [
            "set -e",
            "mkdir -p /usr/local/share/ca-certificates",
            f"echo 'FEATURES=\"{FEATURES}\"' >> /etc/portage/make.conf",
            # one file per certificate, or OpenSSL does not find them
            "[ ! -f /proxy.crt ] || csplit -sz -b %03d.crt /proxy.crt"
            + " -f /usr/local/share/ca-certificates/proxy- /BEGIN/ '{*}'",
            "update-ca-certificates",
            # emerge wants the package files in the folder it knows
            "echo 'PKGDIR=/packages' >> /etc/portage/make.conf",
            "getuto",  # Gentoo's keys, to check that the packages come from it
            f"{EMERGE} --jobs=4 {shlex.join('/packages/' + p for p in plan['paths'])}",
            # Debian's script that starts an app on a virtual screen: a small
            # package that Gentoo does not publish already built
            "ACCEPT_KEYWORDS='~amd64' emerge --quiet --nodeps --oneshot "
            + "dev-util/patchutils x11-misc/xvfb-run",
            "rm -rf /var/cache/distfiles/* /var/tmp/portage",
            HOME_FOLDERS.replace("RUN ", "", 1),
        ]
    )
    extra = (
        ["-v", f"{args.certificate.resolve()}:/proxy.crt:ro"]
        if args.certificate
        else []
    )
    subprocess.run(["docker", "rm", "-f", name], check=False, capture_output=True)
    subprocess.run(
        ["docker", "run", "--name", name, "--label", LABEL, *mounts(), *extra]
        + [BASE, "bash", "-c", commands],
        check=True,
    )
    subprocess.run(["docker", "commit", name, IMAGE], check=True)
    subprocess.run(["docker", "rm", name], check=True)


def cmd_plan(args: argparse.Namespace) -> None:
    plans = make_plan(IMAGE, args.file.read_text().split())
    args.plan.write_text(json.dumps(plans, indent=1))
    for name, plan in plans.items():
        for problem in plan["problems"] + plan["missing_libraries"]:
            print(f"{name}: {problem}")
    print(f"{len(plans)} apps planned")


# --------------------------------------------------------------- build ----


def cmd_build(args: argparse.Namespace) -> None:
    """Compile apps, and the dependencies that are not published either.

    The results go next to the downloaded packages, and in the same index.
    """
    sources = FILES / "packages" / "Sources"
    if not sources.exists():
        script = ["python3", "/survey/gentoo_plan.py", "sources", "/packages/Packages"]
        keywords = ["-e", "ACCEPT_KEYWORDS=~amd64"]  # testing versions too
        with sources.open("w") as file:
            subprocess.run(
                ["docker", "run", "--rm", *keywords, *mounts(), IMAGE, *script],
                check=True,
                stdout=file,
            )
    plans = make_plan(IMAGE, args.file.read_text().split(), sources=True)
    # what needs the least work first
    names = sorted(plans, key=lambda n: (len(plans[n]["compile"]), plans[n]["size"]))
    lock = threading.Lock()
    failed: set[str] = set()

    def work(name: str, slot: int) -> str:
        plan = plans[name]
        steps = [step[0] for step in plan["compile"]]
        if not steps:
            return "   nothing to compile"
        if hopeless := failed & set(steps):
            return f"   SKIPPED: {sorted(hopeless)} did not compile"
        room = FILES.resolve() / f"building-{slot}"
        shutil.rmtree(room, ignore_errors=True)
        room.mkdir()
        (room / "plan.json").write_text(json.dumps(plan))
        try:
            fetch_packages(plan["paths"])
        except subprocess.CalledProcessError as error:
            return f"   FAILED:\n{error}"
        _, error_text = run_container(
            [
                *mounts(),
                # apps being measured at the same time go first
                *["--cpu-shares", "100", "-v", f"{room}:/built", IMAGE],
                *["python3", "/survey/survey_gentoo.py", "compile"],
            ],
            timeout=args.timeout,
        )
        with lock:
            kept = keep_built(room)
            if error_text:
                # the first one that is not there is the one that failed
                failed.update([s for s in steps if s not in kept][:1])
        return f"   built {kept}" + (
            f"\n   FAILED:\n{error_text}" if error_text else ""
        )

    in_parallel(names, args.jobs, work)


def keep_built(room: Path) -> list[str]:
    """Move the new packages next to the others, and add them to the index."""
    index = room / "Packages"
    if not index.exists():
        return []
    kept = []
    for entry in index.read_text().split("\n\n")[1:]:
        data = dict(line.split(": ", 1) for line in entry.split("\n") if ": " in line)
        if "PATH" not in data or not (room / data["PATH"]).exists():
            continue
        kept.append(f"={data['CPV']}")
        target = FILES / "packages" / data["PATH"]
        if target.exists():  # another job needed it too, and finished first
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        (room / data["PATH"]).rename(target)
        # emerge only sees the packages of this index
        with (FILES / "packages" / "Packages").open("a") as file:
            file.write(f"{entry.strip()}\n\n")
    return kept


def cmd_compile(args: argparse.Namespace) -> None:
    """Inside the container: the build command for one app."""
    plan = json.loads(Path("/built/plan.json").read_text())
    with open("/etc/portage/make.conf", "a") as file:
        # quick to compile matters more here than quick to run
        file.write('CFLAGS="-O0 -pipe"\nCXXFLAGS="-O0 -pipe"\nMAKEOPTS="-j3"\n')
        file.write('ACCEPT_LICENSE="*"\nACCEPT_KEYWORDS="~amd64"\n')
        file.write('GENTOO_MIRRORS="https://distfiles.gentoo.org"\n')
    if plan["paths"]:
        emerge(EMERGE, [f"/packages/{path}" for path in plan["paths"]])
    for package, *use in plan["compile"]:
        flags = Path("/etc/portage/package.use/survey")
        # all off, then those of the plan
        flags.write_text(f"{package} -* {' '.join(use)}\n")
        emerge(
            "emerge --quiet --nodeps --oneshot --buildpkg --color=n",
            [package],
            {"PKGDIR": "/built"},
        )


# ----------------------------------------------------------------- run ----


def result_file(package: str) -> Path:
    return RESULTS / f"{package.replace('/', '__')}.json"


def cmd_run(args: argparse.Namespace) -> None:
    plans = json.loads(args.plan.read_text())
    RESULTS.mkdir(parents=True, exist_ok=True)
    packages = args.packages or list(plans)
    if args.skip_done:
        packages = [p for p in packages if not result_file(p).exists()]
    print(f"{len(packages)} apps to measure", flush=True)

    def work(package: str, slot: int) -> str:
        plan = plans[package]
        try:
            fetch_packages(plan["paths"])
        except subprocess.CalledProcessError as error:
            return f"   FAILED:\n{error}"
        output, error_text = run_container(
            [
                *mounts(),
                "-v",
                f"{args.plan.resolve()}:/plan.json:ro",
                IMAGE,
                *["python3", "/survey/survey_gentoo.py", "inside", package],
                *["--seconds", str(args.seconds)],
            ]
        )
        if error_text:
            return f"   FAILED:\n{error_text}"
        result_file(package).write_text(output)
        data = json.loads(output)
        return (
            f"   command: {data['command']}, exit code: {data['exit_code']}, "
            f"leftovers: {[item['path'] for item in data['leftovers']]}"
        )

    in_parallel(packages, args.jobs, work)


# ------------------------------------------- inside the container only ----

# Written by Portage itself for any package (see SYSTEM_NOISE)
PORTAGE_NOISE = (
    "/var/db/pkg",
    "/var/db/repos",
    "/var/cache/binhost",
    "/var/cache/binpkgs",
    "/var/cache/distfiles",
    "/var/cache/edb",
    "/var/lib/portage",
    "/var/log/portage",
    "/var/log/emerge.log",
    "/var/log/emerge-fetch.log",
    "/var/tmp/portage",
    "/var/cache/revdep-rebuild",
    "/var/lib/polkit-1/.cache",  # polkit's own service, started by D-Bus
)


def emerge(
    command: str, packages: list[str], variables: dict[str, str] | None = None
) -> None:
    run = subprocess.run(
        [*command.split(), *packages],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        errors="replace",
        stdin=subprocess.DEVNULL,
        env={
            **os.environ,
            "CLEAN_DELAY": "0",
            "EMERGE_WARNING_DELAY": "0",
            # Gentoo's signature is checked if there is one; ours have none.
            # The others are slow checks for a system that lives on.
            "FEATURES": "-binpkg-request-signature -preserve-libs "
            "-protect-owned -collision-protect -merge-wait",
            **(variables or {}),
        },
    )
    if run.returncode != 0:
        sys.exit(f"{command} failed:\n{run.stdout[-3000:]}")


def installed_files(name: str = "*/*") -> list[str]:
    """Files listed by Portage, for "category/package-version" or for all."""
    files = []
    for contents in Path("/var/db/pkg").glob(f"{name}/CONTENTS"):
        for line in contents.read_text(errors="replace").splitlines():
            # "obj PATH MD5 TIME", "dir PATH", "sym PATH -> TARGET TIME"
            kind, rest = line.split(" ", 1)
            if kind == "obj":
                rest = rest.rsplit(" ", 2)[0]
            elif kind == "sym":
                rest = rest.split(" -> ", 1)[0]
            files.append(rest)
    return files


def system_state() -> set[str]:
    return {
        path
        for path in system_snapshot()
        if not any(path == n or path.startswith(n + "/") for n in PORTAGE_NOISE)
        # configuration updates of Portage's own files
        and "/._cfg" not in path
    }


def cmd_inside(args: argparse.Namespace) -> None:
    plan = json.loads(Path("/plan.json").read_text())[args.package]
    imitate_desktop()
    system_before = system_state()
    users_before = users()
    if plan["paths"]:
        emerge(EMERGE, [f"/packages/{path}" for path in plan["paths"]])
    command = desktop_command(
        args.package,
        installed_files(plan["app"].lstrip("=")),
        "/usr/share/applications/",
    )
    command[1:1] = EXTRA_ARGS.get(args.package.split("/")[1], [])
    before = snapshot()
    # a login shell reads /etc/profile, where Gentoo puts /opt/bin and others
    login = ["bash", "-lc", 'exec "$@"', "bash"]
    run, exit_code = launch([*login, *command], args.seconds)
    if exit_code == SANDBOX_FAILED and "--no-sandbox" not in command:
        # Chromium and Electron stop when their own sandbox cannot start, which
        # is the case in a container (see EXTRA_ARGS)
        command.insert(1, "--no-sandbox")
        run, exit_code = launch([*login, *command], args.seconds)

    # the app first, then what came with it
    added = [package for package in plan["added"] if package != plan["app"]]
    emerge("emerge --quiet --color=n --unmerge", [plan["app"], *added[::-1]])
    after = snapshot()
    left = system_state() - system_before - set(installed_files())
    json.dump(
        {
            "package": args.package,
            "version": plan["app"].lstrip("="),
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
            "system": {
                "after_remove": top_most(left),
                "users": sorted(users() - users_before),
            },
        },
        sys.stdout,
        indent=2,
    )


def top_most(paths: set[str]) -> list[str]:
    return list(new_roots({}, dict.fromkeys(paths, 0)))


# -------------------------------------------------------------- report ----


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
        print(
            f"| {data['package']} | {ran_text(data)} | {cell(own)} | {cell(shared)} |"
        )


def cmd_cleanup(args: argparse.Namespace) -> None:
    subprocess.run(["docker", "image", "rm", IMAGE, BASE], check=False)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("fetch")
    image = sub.add_parser("image")
    image.add_argument(
        "--minimal", action="store_true", help="without the common libraries"
    )
    image.add_argument(
        "--certificate", type=Path, help="a proxy's certificates, for the apps to trust"
    )
    build = sub.add_parser("build")
    build.add_argument("file", type=Path)
    build.add_argument("--jobs", type=int, default=1)
    build.add_argument("--timeout", type=int, default=2700, help="seconds, per app")
    sub.add_parser("compile")  # used by `build`, inside the container
    plan = sub.add_parser("plan")
    plan.add_argument("file", type=Path)
    plan.add_argument("--plan", type=Path, default=PLAN, help="where to write it")
    run = sub.add_parser("run")
    run.add_argument("packages", nargs="*")
    run.add_argument("--plan", type=Path, default=PLAN, help="where to read it")
    run.add_argument("--seconds", type=int, default=90)
    run.add_argument("--jobs", type=int, default=1, help="apps run at the same time")
    run.add_argument(
        "--skip-done", action="store_true", help="skip packages that have a result"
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
