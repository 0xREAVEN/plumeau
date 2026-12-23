#!/usr/bin/env python3
"""Same survey as survey_native.py, for the packages of Nix and Guix.

    survey_nix.py [--store S] run [NAME...]   launch, compare the home folder
        [--jobs N] [--skip-done]
    survey_nix.py [--store S] report          Markdown table
    survey_nix.py [--store S] cleanup         remove the image and the GC roots

`--store` is nix (default) or guix. The packages, with their paths in the
store, are listed in data/nix-apps.json and data/guix-apps.json, made by
survey_nix_apps.py; without a NAME, all of them are run.

Nix and Guix put each package in its own read-only folder (/nix/store/... or
/gnu/store/...) and nowhere else. So there is nothing to install in the
container: the host downloads the package into its own store, and the container
sees that store read only. Removing a package never touches the home, by
design: what is new in the home after the launch is what stays.

Needs Docker, and on the host the package manager itself (with its daemon
running for Guix). The host stores are emptied of what nothing uses when the
disk is nearly full: do not run this on a machine where Nix or Guix matters.
"""

import argparse
import fcntl
import json
import os
import re
import shutil
import subprocess
import sys
import threading
from pathlib import Path
from typing import Any, NamedTuple

from survey import (
    LABEL,
    OUT,
    SANDBOX,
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
    docker,
    imitate_desktop,
    is_shared,
    launch,
)

DATA = Path(__file__).resolve().parent / "data"
# Links that keep a package from the garbage collector. Outside the repository:
# mypy and ruff would follow them into the store.
ROOTS = Path("/var/tmp/plumeau-survey-roots")

# mesa draws in software; Debian's own copy is for the virtual screen (Xvfb).
# Fonts are also put in /opt: Nix hides Debian's /usr from some apps, and Java
# stops when it finds no font at all.
IMAGE = "plumeau-survey-nix:latest"
BASE = "debian:trixie-slim"
DOCKERFILE = (
    f"""\
FROM {BASE}
RUN apt-get update && apt-get install -y --no-install-recommends \\
       xvfb xauth dbus python3 procps ca-certificates libgl1-mesa-dri \\
       libegl-mesa0 libglx-mesa0 fontconfig fonts-dejavu-core \\
       shared-mime-info hicolor-icon-theme xdg-utils at-spi2-core \\
    && rm -rf /var/lib/apt/lists/*
RUN cp -r /usr/share/fonts/truetype /opt/fonts \\
    && sed -i 's|</fontconfig>|<dir>/opt/fonts</dir></fontconfig>|' /etc/fonts/fonts.conf
"""
    + HOME_FOLDERS
)


class Store(NamedTuple):
    folder: str
    results: str  # folder under out/
    fetch: list[str]  # download store paths, followed by the paths
    collect: list[str]  # empty the store of what no root keeps


STORES = {
    "nix": Store(
        folder="/nix/store",
        results="results-nix",
        # only download: a package missing from the cache is not built here
        fetch=["nix-store", "--option", "auto-optimise-store", "false"]
        + ["-j0", "--realise", "--add-root", "{root}"],
        collect=["nix-store", "--gc"],
    ),
    "guix": Store(
        folder="/gnu/store",
        results="results-guix",
        fetch=["guix", "build", "--no-grafts", "-M1", "--root={root}"],
        collect=["guix", "gc"],
    ),
}

# Downloads at the same time: more would only fight for the network
DOWNLOADS = threading.Semaphore(8)
MIN_FREE = 18 * 2**30  # bytes: collect the garbage below that


def app_list(store: str) -> dict[str, list[str]]:
    """Package name -> its folders in the store, dependencies it exposes included."""
    apps: dict[str, list[str]] = json.loads((DATA / f"{store}-apps.json").read_text())
    return apps


def collect_garbage(store: Store) -> None:
    """Free the disk, one collection at a time.

    It takes minutes. Nix and Guix keep working meanwhile, so the other apps
    do not wait for it.
    """
    if shutil.disk_usage("/").free > MIN_FREE:
        return
    with open(ROOTS / "collecting", "w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        subprocess.run(store.collect, check=False, capture_output=True)


def ensure_image() -> None:
    known = subprocess.run(
        ["docker", "image", "inspect", IMAGE], check=False, capture_output=True
    )
    if known.returncode:
        docker(
            "build",
            "-q",
            "--label",
            LABEL,
            "-t",
            IMAGE,
            "-",
            input=DOCKERFILE.encode(),
            env={**os.environ, "DOCKER_BUILDKIT": "0"},
        )


def cmd_run(args: argparse.Namespace) -> None:
    store = STORES[args.store]
    apps = app_list(args.store)
    names = args.names or list(apps)
    if unknown := [n for n in names if n not in apps]:
        sys.exit(f"not in {args.store}-apps.json: {' '.join(unknown)}")
    results = OUT / store.results
    results.mkdir(parents=True, exist_ok=True)
    ROOTS.mkdir(parents=True, exist_ok=True)
    if args.skip_done:
        names = [n for n in names if not (results / f"{n}.json").exists()]
    ensure_image()
    here = Path(__file__).resolve().parent

    def work(name: str, _slot: int) -> str:
        collect_garbage(store)
        root = ROOTS / f"{args.store}-{name}"
        fetch = [word.format(root=root) for word in store.fetch]
        with DOWNLOADS:
            got = subprocess.run(
                fetch + apps[name],
                check=False,
                capture_output=True,
                text=True,
                errors="replace",
            )
        try:
            if got.returncode:
                return f"   FAILED, download:\n{got.stderr[-600:]}"
            output, error = run_container(
                [
                    *SANDBOX,  # Nix starts some apps in bubblewrap
                    "-v",
                    f"{store.folder}:{store.folder}:ro",
                    "-v",
                    f"{here}:/survey:ro",
                    *(["-v", f"{args.ca}:/ca.crt:ro"] if args.ca else []),
                    IMAGE,
                    "python3",
                    "/survey/survey_nix.py",
                    "inside",
                    name,
                    "--seconds",
                    str(args.seconds),
                    "--mesa",
                    args.mesa,
                    "--paths",
                    *apps[name],
                ]
            )
        finally:
            # several paths make several links: root, root-2, root-3...
            for link in ROOTS.glob(f"{args.store}-*"):
                if re.fullmatch(re.escape(root.name) + r"(-\d+)?", link.name):
                    link.unlink()
        if error:
            return f"   FAILED:\n{error}"
        (results / f"{name}.json").write_text(output)
        data = json.loads(output)
        return (
            f"   still running: {data['still_running_at_stop']}, leftovers: "
            f"{[item['path'] for item in data['leftovers']]}"
        )

    in_parallel(names, args.jobs, work)


# ------------------------------------------- inside the container only ----


def with_propagated(paths: list[str]) -> list[str]:
    """Add the packages that Nix puts in the user's profile along with these."""
    found: list[str] = []
    waiting = list(paths)
    while waiting:
        path = waiting.pop(0)
        if path not in found:
            found.append(path)
            more = Path(path) / "nix-support" / "propagated-user-env-packages"
            if more.exists():
                waiting += more.read_text().split()
    return found


def cmd_inside(args: argparse.Namespace) -> None:
    imitate_desktop()
    if args.mesa:
        # where the graphics library of Nix looks for its drivers, as on NixOS
        Path("/run/opengl-driver").symlink_to(args.mesa)
    profile = with_propagated(args.paths)
    files = [
        str(f) for p in args.paths for f in Path(p, "share/applications").glob("*")
    ]
    command = desktop_command(args.name, files, "/")

    def search(folder: str, last: str) -> str:
        return ":".join([f"{p}/{folder}" for p in profile] + [last])

    # what a login sets for a package in the user's profile
    environment = [
        "PATH=" + search("bin", "/usr/local/bin:/usr/bin:/bin"),
        "XDG_DATA_DIRS=" + search("share", "/usr/local/share:/usr/share"),
        *(
            f"{name}=/ca.crt"
            for name in ("SSL_CERT_FILE", "NIX_SSL_CERT_FILE", "CURL_CA_BUNDLE")
            if Path("/ca.crt").exists()
        ),
    ]
    before = snapshot()
    run, exit_code = launch(["env", *environment, *command], args.seconds)
    after = snapshot()
    json.dump(
        {
            "package": args.name,
            "store_paths": args.paths,
            "command": command,
            "still_running_at_stop": "APP_STILL_RUNNING" in run.stdout,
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
        },
        sys.stdout,
        indent=2,
    )


# -------------------------------------------------------------- report ----


def cmd_report(args: argparse.Namespace) -> None:
    print(
        "| Package | Ran | Left in the home after uninstall (observed) "
        "| Also written, shared with other apps |"
    )
    print("|---|---|---|---|")
    for file in sorted((OUT / STORES[args.store].results).glob("*.json")):
        data: dict[str, Any] = json.loads(file.read_text())
        own: list[str] = []
        shared: list[str] = []
        for item in data["leftovers"]:
            text = f"`{item['path']}` ({human(item['size'])})"
            (shared if is_shared(item["path"]) else own).append(text)
        ran = ran_text(data)
        print(f"| {data['package']} | {ran} | {cell(own)} | {cell(shared)} |")


def cmd_cleanup(args: argparse.Namespace) -> None:
    subprocess.run(["docker", "image", "rm", IMAGE, BASE], check=False)
    for link in ROOTS.glob(f"{args.store}-*"):
        link.unlink()


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    parser.add_argument("--store", choices=STORES, default="nix")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run")
    run.add_argument("names", nargs="*")
    run.add_argument("--seconds", type=int, default=90)
    run.add_argument("--jobs", type=int, default=1, help="apps run at the same time")
    run.add_argument(
        "--skip-done", action="store_true", help="skip packages that have a result"
    )
    run.add_argument("--mesa", default="", help="Nix: store path of mesa")
    run.add_argument("--ca", type=Path, help="extra certificates (behind a proxy)")
    inside = sub.add_parser("inside")  # used by `run`, inside the container
    inside.add_argument("name")
    inside.add_argument("--seconds", type=int, default=90)
    inside.add_argument("--mesa", default="")
    inside.add_argument("--paths", nargs="+", required=True)
    sub.add_parser("report")
    sub.add_parser("cleanup")
    args = parser.parse_args()
    globals()[f"cmd_{args.command}"](args)


if __name__ == "__main__":
    main()
