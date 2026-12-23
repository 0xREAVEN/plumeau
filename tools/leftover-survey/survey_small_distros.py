#!/usr/bin/env python3
"""Same survey as survey_native.py, for three small distributions.

Solus (eopkg), Slackware 15.0 (pkgtools, with the SlackDCE community packages)
and AerynOS (moss). They are kept apart because each one needs something the
large distributions do not: see FINDINGS-small-distros.md.

    survey_small_distros.py D image [--preinstall FILE]   build the test image
    survey_small_distros.py D run PKG... [--jobs N] [--skip-done] [--seconds S]
    survey_small_distros.py slackware plan [--max-mb N]   what to install, JSON
    survey_small_distros.py D report                      Markdown table

D is solus, slackware or aerynos. MIRROR is the address of a local copy (or
cache) of the package repositories: the containers download from it.
"""

from __future__ import annotations

import argparse
import bz2
import json
import os
import re
import shlex
import subprocess
import sys
import urllib.request
from pathlib import Path
from typing import NamedTuple
from urllib.parse import quote, unquote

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
    HOME_FOLDERS,
    desktop_command,
    imitate_desktop,
    is_shared,
    launch,
    system_snapshot,
    users,
)

MIRROR = os.environ.get("MIRROR", "http://172.17.0.1:8099")
HERE = Path(__file__).resolve().parent
# Where `aerynos-root.sh make` put the AerynOS test system, on the host
AERYNOS_ROOTS = os.environ.get("AERYNOS_ROOTS", "/var/tmp/aerynos-roots")


class Distro(NamedTuple):
    dockerfile: str
    results: str  # folder under out/
    # Shell commands. {} is replaced by the package names (on Slackware, by the
    # addresses of the package files for `install`).
    install: str
    remove: str
    files: str  # list the files of the installed package {}
    owned: str  # list the files of every installed package
    # Written by the package manager itself for any package (path prefixes)
    noise: tuple[str, ...]
    # Folders where the package manager keeps old packages: measured, because
    # they grow with every install and nothing empties them by itself
    kept: tuple[str, ...]
    options: tuple[str, ...] = ()  # more `docker run` options
    # Start the app from a login shell: on Slackware, /etc/profile.d holds what
    # some apps need (the path of Java...)
    login_shell: bool = False
    enter: tuple[str, ...] = ()  # command that opens the test system


# runuser opens a login session, which wants systemd on these distributions
SIMPLE_LOGIN = """\
RUN mkdir -p /etc/pam.d && printf '%s\\n' 'auth sufficient pam_rootok.so' \\
    'account required pam_permit.so' 'session required pam_permit.so' \\
    > /etc/pam.d/runuser
"""

# eopkg writes one files.xml per installed package
EOPKG_PATHS = "sed -n 's|.*<Path>\\(.*\\)</Path>.*|/\\1|p'"

DISTROS = {
    "solus": Distro(
        dockerfile=f"""\
FROM silkeh/solus:base
ENV PYTHONIOENCODING=utf-8 LANG=C.UTF-8
RUN eopkg remove-repo -y Solus \\
    && eopkg add-repo -y Solus \\
       {MIRROR}/packages.getsol.us/polaris/eopkg-index.xml.xz \\
    && eopkg install -y -N xorg-server-xvfb xauth dbus python3 procps-ng \\
       util-linux shadow {{preinstall}} \\
    && eopkg delete-cache
# an install makes eopkg build the index it keeps in its cache: saves 5 s per app
RUN eopkg install -y aha && eopkg remove -y aha \\
    && rm -rf /var/cache/eopkg/packages/*
"""
        + SIMPLE_LOGIN
        + HOME_FOLDERS,
        results="results-solus",
        install="eopkg install -y -N {}",
        # also removes the dependencies nothing else needs
        remove="eopkg autoremove -y -N {}",
        files=f"{EOPKG_PATHS} $(ls -d /var/lib/eopkg/package/{{}}-[0-9]*/files.xml)",
        owned=f"cat /var/lib/eopkg/package/*/files.xml | {EOPKG_PATHS}",
        noise=(
            "/var/lib/eopkg",
            "/var/cache/eopkg",
            "/var/eopkg",
            "/var/log/eopkg.log",
            "/var/log/usysconf.log",
        ),
        kept=("/var/cache/eopkg/packages",),
    ),
    "slackware": Distro(
        # Slackware is meant to be installed in full, and SlackDCE packages
        # expect that: the image holds every official package.
        dockerfile="""\
FROM aclemons/slackware:15.0-full
COPY xvfb-run-slackware /usr/local/bin/xvfb-run
"""
        + HOME_FOLDERS
        + SIMPLE_LOGIN
        # As on a running Slackware: the machine id D-Bus makes when it starts,
        # and the groups `adduser` proposes (JACK apps are only for "audio").
        + """\
RUN dbus-uuidgen --ensure && usermod -g users \\
       -G audio,cdrom,floppy,plugdev,video,power,netdev,lp,scanner,input tester \\
    && chown -R tester:users /home/tester /run/user/1000
""",
        results="results-slackware",
        install="mkdir -p /var/tmp/survey && cd /var/tmp/survey && "
        'for url in {}; do wget -q -t 5 "$url" || exit 1; '
        'file=$(ls); installpkg --terse "$file" || exit 1; rm "$file"; done; '
        "cd / && rmdir /var/tmp/survey",
        # no dependencies in Slackware: the packages that came with this one are
        # removed too (see cmd_inside), as a careful user would do
        remove="removepkg {}",
        files="cat /var/lib/pkgtools/packages/{}-*-*-* | sed '1,/^FILE LIST:/d;s|^|/|'",
        owned="cat /var/lib/pkgtools/packages/* | sed 's|^|/|'",
        noise=(
            "/var/lib/pkgtools",
            "/var/log/pkgtools",
            "/var/log/packages",
            "/var/log/scripts",
            "/var/log/removed_",
        ),
        kept=(),
        # some audio apps have these rights and do not start without them
        options=("--cap-add=SYS_NICE", "--cap-add=IPC_LOCK"),
        login_shell=True,
    ),
    "aerynos": Distro(
        dockerfile="FROM debian:trixie-slim\n",  # see aerynos-root.sh
        results="results-aerynos",
        install="moss -y pkg add {}",
        # also removes the dependencies nothing else needs
        remove="moss -y pkg remove {}",
        files="moss pkg info -f {} | sed -n 's|^ *\\(/.*\\) ([0-9a-f]*)$|\\1|p'",
        owned="true",  # packages only hold files in /usr
        noise=("/etc/moss", "/var/lib/moss"),
        kept=("/.moss",),
        options=(
            "--cap-add=SYS_ADMIN",
            "--security-opt=seccomp=unconfined",
            "--security-opt=apparmor=unconfined",
            "--security-opt=systempaths=unconfined",
            f"--volume={AERYNOS_ROOTS}:/roots",
        ),
        enter=("/survey/aerynos-root.sh", "enter", "{slot}"),
    ),
}


# ---------------------------------------------------------------- host ----


def image_name(distro: str) -> str:
    return f"plumeau-survey-{distro}:latest"


def cmd_image(args: argparse.Namespace) -> None:
    preinstall = args.preinstall.read_text().split() if args.preinstall else []
    dockerfile = DISTROS[args.distro].dockerfile.replace(
        "{preinstall}", shlex.join(preinstall)
    )
    subprocess.run(
        [
            *["docker", "build", "-q", "--label", LABEL],
            *["-t", image_name(args.distro), "-f", "-", str(HERE)],
        ],
        check=True,
        input=dockerfile.encode(),
        env={**os.environ, "DOCKER_BUILDKIT": "0"},
    )


def cmd_run(args: argparse.Namespace) -> None:
    distro = DISTROS[args.distro]
    results = OUT / distro.results
    results.mkdir(parents=True, exist_ok=True)
    packages = args.packages
    if args.skip_done:
        packages = [p for p in packages if not (results / f"{p}.json").exists()]
    # Slackware packages carry no dependency: a JSON file, made on the host,
    # gives for each one the package files to install, dependencies first.
    plan = json.loads(args.plan.read_text()) if args.plan else {}

    def work(package: str, slot: int) -> str:
        output, error = run_container(
            [
                *distro.options,
                *(["-e", "LD_PRELOAD=/nosync.so"] if args.nosync else []),
                *(["-v", f"{args.nosync}:/nosync.so:ro"] if args.nosync else []),
                "-v",
                f"{HERE}:/survey:ro",
                image_name(args.distro),
                *[word.replace("{slot}", str(slot)) for word in distro.enter],
                "python3",
                "/survey/survey_small_distros.py",
                args.distro,
                "inside",
                package,
                "--seconds",
                str(args.seconds),
                "--install",
                *plan.get(package, [package]),
            ]
        )
        if error:
            return f"   FAILED:\n{error}"
        (results / f"{package}.json").write_text(output)
        data = json.loads(output)
        return (
            f"   command: {data['command']}, exit code: {data['exit_code']}, "
            f"leftovers: {[item['path'] for item in data['leftovers']]}"
        )

    in_parallel(packages, args.jobs, work)


SLACKWARE = "slackware.uk/slackware/slackware64-15.0"
SLACKDCE = "slackware.uk/slackdce/packages/15.0/x86_64"


class SlackwarePackage(NamedTuple):
    url: str
    needs: list[str]
    size: float  # MB to download
    has_menu_entry: bool


def slackware_packages(repository: str, manifest: str) -> dict[str, SlackwarePackage]:
    """Every package of a repository, from its two index files."""

    def fetch(file: str) -> bytes:
        with urllib.request.urlopen(f"{MIRROR}/{repository}/{file}") as answer:
            data: bytes = answer.read()
            return data

    # MANIFEST: "||   Package:  ./ap/joe-4.6-x86_64-4.txz", then its files
    with_menu = set()
    file = ""
    for line in bz2.decompress(fetch(manifest)).decode(errors="replace").splitlines():
        if line.startswith("||   Package:"):
            file = line.rsplit("/", 1)[1]
        elif " usr/share/applications/" in line and line.endswith(".desktop"):
            with_menu.add(file)
    packages = {}
    text = fetch("PACKAGES.TXT").decode(errors="replace")
    for block in text.split("PACKAGE NAME:")[1:]:
        fields = dict(re.findall(r"^PACKAGE (.+?):[ \t]*(.*)$", block, re.MULTILINE))
        file = block.split()[0]
        # "a|b" means either: the first one will do
        needs = re.split(r"[,\s]+", fields.get("REQUIRED", ""))
        packages[file.rsplit("-", 3)[0]] = SlackwarePackage(
            url=f"{MIRROR}/{repository}/"
            + quote(f"{fields['LOCATION'].removeprefix('./')}/{file}"),
            needs=[name.split("|")[0] for name in needs if name],
            size=int(fields["SIZE (compressed)"].split()[0]) / 1024,
            has_menu_entry=file in with_menu,
        )
    return packages


def cmd_plan(args: argparse.Namespace) -> None:
    """Slackware packages name no dependency, only SlackDCE's index does."""
    official = slackware_packages(SLACKWARE, "slackware64/MANIFEST.bz2")
    community = slackware_packages(SLACKDCE, "MANIFEST.bz2")
    plan = {name: [p.url] for name, p in official.items() if p.has_menu_entry}

    def add(name: str, order: list[str]) -> None:
        # official packages are all in the image already
        if name in community and name not in official and name not in order:
            for need in community[name].needs:
                add(need, order)
            order.append(name)

    for name, package in community.items():
        order: list[str] = []
        add(name, order)
        size = sum(community[n].size for n in order)
        if package.has_menu_entry and order and size <= args.max_mb:
            plan[name] = [community[n].url for n in order]
    json.dump(plan, sys.stdout, indent=1)


# ------------------------------------------- inside the container only ----


def shell(command: str, *words: str) -> str:
    """Run one of a Distro's commands, as root."""
    script = command.replace("{}", shlex.join(words))
    result = subprocess.run(
        ["sh", "-c", script],
        check=False,
        capture_output=True,
        text=True,
        errors="replace",
        stdin=subprocess.DEVNULL,  # never wait for an answer to a question
    )
    if result.returncode != 0:
        sys.exit(f"{script[:300]} failed:\n{(result.stdout + result.stderr)[-1500:]}")
    return result.stdout


def tree_size(folders: tuple[str, ...]) -> int:
    """Disk space of some folders; a file with several names counts once."""
    total = 0
    seen = set()
    for top in folders:
        for root, _dirs, files in os.walk(top):
            for name in files:
                info = os.lstat(os.path.join(root, name))
                if info.st_ino not in seen:
                    seen.add(info.st_ino)
                    total += info.st_size
    return total


def new_system_paths(distro: Distro, before: set[str]) -> list[str]:
    """Top-most new system paths that belong to no installed package."""
    owned = {line.rstrip("/") for line in shell(distro.owned).splitlines()}
    roots: list[str] = []
    for path in sorted(system_snapshot() - before - owned):
        if path.startswith(distro.noise):
            continue
        if not any(path.startswith(root + "/") for root in roots):
            roots.append(path)
    return roots


def kept_configuration(files: list[str]) -> list[str]:
    """Slackware: configuration files put in place by the packages.

    A package holds /etc/x.new, and its install script renames it to /etc/x.
    removepkg does not know about /etc/x, so it stays. This finds it even for
    an official package, installed (and removed) before the first snapshot.
    """
    names = [f.removesuffix(".new") for f in files if f.endswith(".new")]
    return [name for name in names if os.path.lexists(name)]


def topmost(paths: set[str]) -> list[str]:
    """The paths that are not inside another one of the list."""
    return sorted(
        path for path in paths if not any(str(p) in paths for p in Path(path).parents)
    )


def without_sandbox(command: list[str], files: list[str]) -> list[str]:
    """Chromium's own sandbox cannot start in a container: turn it off.

    It changes nothing to the files the app writes.
    """
    # chrome-sandbox, vivaldi-sandbox, opera_sandbox...
    if "--no-sandbox" in command or not any(
        f.endswith(("-sandbox", "_sandbox")) for f in files
    ):
        return command
    program = 0
    while program < len(command) - 1 and (
        command[program] == "env" or "=" in command[program]
    ):
        program += 1
    return [*command[: program + 1], "--no-sandbox", *command[program + 1 :]]


def cmd_inside(args: argparse.Namespace) -> None:
    distro = DISTROS[args.distro]
    imitate_desktop()
    # On Slackware, an official package is already there: start without it
    names = [args.package]
    if args.distro == "slackware":
        files_in = [unquote(url).rsplit("/", 1)[1] for url in args.install]
        names = [file.rsplit("-", 3)[0] for file in files_in]
        if len(names) == 1:
            shell("removepkg {} || true", args.package)
    owned_before = set(shell(distro.owned).splitlines())
    system_before = system_snapshot()
    users_before = users()
    kept_before = tree_size(distro.kept)
    shell(distro.install, *args.install)
    files = shell(distro.files, args.package).splitlines()
    command = desktop_command(args.package, files, "/usr/share/applications/")
    command = without_sandbox(command, files)
    if distro.login_shell:
        command = ["bash", "-lc", f"exec {shlex.join(command)}"]
    if args.distro == "slackware":
        files = shell(distro.owned).splitlines()  # with the added dependencies
        files = [f for f in files if f not in owned_before]
    before = snapshot()

    run, exit_code = launch(command, args.seconds)
    if exit_code == 133 and "--no-sandbox" not in command:
        # Chromium's sandbox stopped it, in an app whose files do not show it
        if distro.login_shell:
            command[-1] += " --no-sandbox"
        else:
            command.append("--no-sandbox")
        run, exit_code = launch(command, args.seconds)
    if run.returncode != 0:
        # the app was not even started: "nothing left" would be wrong
        sys.exit(f"could not start a session: {run.stderr[-1000:]}")

    shell(distro.remove, *names)
    after = snapshot()
    system = set(new_system_paths(distro, system_before))
    if args.distro == "slackware":
        system.update(kept_configuration(files))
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
            "system": {
                "after_remove": topmost(system),
                "users": sorted(users() - users_before),
                # bytes the package manager still keeps for the removed packages
                "kept_by_package_manager": tree_size(distro.kept) - kept_before,
            },
        },
        sys.stdout,
        indent=2,
    )


# -------------------------------------------------------------- report ----


def cmd_report(args: argparse.Namespace) -> None:
    print(
        "| Package | Ran | Left in the home after uninstall (observed) "
        "| Also written, shared with other apps | Left in the system |"
    )
    print("|---|---|---|---|---|")
    for file in sorted((OUT / DISTROS[args.distro].results).glob("*.json")):
        data = json.loads(file.read_text())
        own: list[str] = []
        shared: list[str] = []
        for i in data["leftovers"]:
            text = f"`{i['path']}` ({human(i['size'])})"
            (shared if is_shared(i["path"]) else own).append(text)
        system = [
            f"`{path}`"
            for path in data["system"]["after_remove"]
            if not path.startswith(DISTROS[args.distro].noise)
        ]
        print(
            f"| {data['package']} | {ran_text(data)} | {cell(own)} "
            f"| {cell(shared)} | {cell(system)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    parser.add_argument("distro", choices=DISTROS)
    sub = parser.add_subparsers(dest="command", required=True)
    image = sub.add_parser("image")
    image.add_argument("--preinstall", type=Path, help="file listing common libraries")
    run = sub.add_parser("run")
    run.add_argument("packages", nargs="+")
    run.add_argument("--seconds", type=int, default=90)
    run.add_argument("--jobs", type=int, default=1, help="apps run at the same time")
    run.add_argument("--skip-done", action="store_true", help="skip what has a result")
    run.add_argument(
        "--plan", type=Path, help="Slackware: what to install, per package"
    )
    run.add_argument(
        "--nosync", type=Path, help="library that skips waits for the disk"
    )
    plan = sub.add_parser("plan")
    plan.add_argument("--max-mb", type=int, default=150, help="leave out bigger ones")
    inside = sub.add_parser("inside")  # used by `run`, inside the container
    inside.add_argument("package")
    inside.add_argument("--seconds", type=int, default=90)
    inside.add_argument("--install", nargs="+", required=True)
    sub.add_parser("report")
    args = parser.parse_args()
    globals()[f"cmd_{args.command}"](args)


if __name__ == "__main__":
    main()
