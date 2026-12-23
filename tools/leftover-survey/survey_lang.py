#!/usr/bin/env python3
"""Survey what tools installed by a language's package manager leave behind.

pipx (Python), npm (JavaScript), cargo (Rust) and go install command-line
tools in the user's own folder, without administrator rights. Same measure as
survey_native.py: a fresh container per tool, install, run, uninstall, compare.

    survey_lang.py build cargo|go LIST       compile the tools once (see below)
    survey_lang.py run MANAGER LIST          install, run, uninstall, compare
        [--jobs N] [--skip-done] [--first N] [--plain]
    survey_lang.py report MANAGER            Markdown table from the results
    survey_lang.py cleanup                   remove the images and the caches

MANAGER is pipx, npm, cargo or go. LIST is a JSON file: a list of
{"name": ..., "version": ..., "bins": [commands]} (see data/README-lang.md).

These tools have no window and no menu entry, so "launch it for 90 seconds"
makes no sense. Each command (at most 3 per package) is run in a small project,
in a terminal, with --version, --help, no argument, then "." (this folder). The
first one is also run with the subcommands its help lists (at most 8). A command
that waits for something is stopped after 10 seconds.

cargo and go compile each tool on the user's machine, which is slow. `build`
does it once, with a cache shared by all the tools; `run` then copies the
program where the package manager would put it. What the package manager
itself leaves is measured apart, on a few tools, with `run --plain`: no copy
and no shared cache, exactly what a user would type.

Everything downloaded is code from strangers: it only runs in containers, as an
ordinary user that cannot become root.
"""

import argparse
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, NamedTuple

from survey import (
    LABEL,
    OUT,
    cell,
    human,
    in_parallel,
    low_disk,
    new_roots,
    remove_volumes,
    run_container,
    slot_volume,
    snapshot,
)
from survey_native import HOME_FOLDERS, is_shared

HERE = Path(__file__).resolve().parent
HOME = "/home/tester"
PROJECT = "~/Documents/project"
BUILT = OUT / "built"
CACHE = "plumeau-survey-lang-"  # + the manager's name
ARCH_CACHE = "plumeau-survey-lang-arch"


class Manager(NamedTuple):
    install: str  # shell commands; {} is the package, @version included
    uninstall: str  # {} is the package name, {bins} its commands
    bin: str  # where the commands are put
    cache: str  # environment variable that moves the download cache


MANAGERS = {
    "pipx": Manager(
        "pipx install {}", "pipx uninstall {}", "~/.local/bin", "PIP_CACHE_DIR"
    ),
    # npm's own advice to install without root: a folder of the home
    "npm": Manager(
        "npm install -g {}",
        "npm uninstall -g {}",
        "~/.npm-global/bin",
        "npm_config_cache",
    ),
    "cargo": Manager("cargo install {}", "cargo uninstall {}", "~/.cargo/bin", ""),
    # go has no uninstall command: users delete the program
    "go": Manager("go install {}", "cd ~/go/bin && rm -f {bins}", "~/go/bin", ""),
}

# cargo and go tools that Arch Linux has already compiled.
ARCH_IMAGE = "plumeau-survey-lang-arch:latest"
ARCH_DOCKERFILE = (
    """\
FROM archlinux:latest
COPY ca.crt /etc/ca-certificates/trust-source/anchors/survey.crt
RUN update-ca-trust && pacman -Syu --noconfirm xorg-server-xvfb python git \\
       procps-ng less nano inetutils && pacman -Scc --noconfirm
"""
    + HOME_FOLDERS
    + "RUN chown -R tester:tester /home/tester\n"
)

CA = "/etc/ssl/certs/ca-certificates.crt"

# Python and Node with what their packages need to compile an extension.
IMAGE = "plumeau-survey-lang:latest"
DOCKERFILE = (
    """\
FROM node:24-trixie-slim AS node
FROM debian:trixie-slim
COPY ca.crt /usr/local/share/ca-certificates/survey.crt
RUN apt-get update && apt-get install -y --no-install-recommends \\
       pipx python3-dev build-essential pkg-config git curl ca-certificates \\
       procps less nano xvfb xauth libffi-dev libssl-dev \\
       libgl1 libglib2.0-0t64 libxkbcommon0 libnss3 libasound2t64 libdbus-1-3 \\
    && rm -rf /var/lib/apt/lists/* && update-ca-certificates
COPY --from=node /usr/local/bin/node /usr/local/bin/node
COPY --from=node /usr/local/lib/node_modules/npm /usr/local/lib/node_modules/npm
RUN ln -s ../lib/node_modules/npm/bin/npm-cli.js /usr/local/bin/npm \\
    && ln -s ../lib/node_modules/npm/bin/npx-cli.js /usr/local/bin/npx
"""
    + HOME_FOLDERS
    # The part of pipx common to all its tools (pip itself): done once here.
    + f"""\
RUN chown -R tester:tester /home/tester \\
    && runuser -u tester -- env HOME=/home/tester PIP_CERT={CA} \\
       pipx upgrade-shared
"""
)

# The same, with the compilers and the libraries that tools often link to.
BUILD_IMAGE = "plumeau-survey-lang-build:latest"
BUILD_DOCKERFILE = f"""\
FROM golang:1-trixie AS go
FROM rust:1-slim-trixie AS rust
FROM {IMAGE}
COPY --from=go /usr/local/go /usr/local/go
COPY --from=rust /usr/local/rustup /usr/local/rustup
COPY --from=rust /usr/local/cargo/bin /usr/local/cargo/bin
RUN apt-get update && apt-get install -y --no-install-recommends \\
       clang cmake mold protobuf-compiler libsqlite3-dev zlib1g-dev \\
       libxcb1-dev libasound2-dev libdbus-1-dev libudev-dev \\
       libpcap-dev libgit2-dev libssh2-1-dev libzstd-dev \\
    && rm -rf /var/lib/apt/lists/*
ENV RUSTUP_HOME=/usr/local/rustup GOTOOLCHAIN=local \\
    PATH=/usr/local/cargo/bin:/usr/local/go/bin:/usr/local/bin:/usr/bin:/bin
"""

USER_ENV = {
    "HOME": HOME,
    "USER": "tester",
    "SHELL": "/bin/bash",
    "LANG": "C.UTF-8",
    "TERM": "xterm-256color",
    "XDG_RUNTIME_DIR": "/run/user/1000",
    "npm_config_prefix": f"{HOME}/.npm-global",
    # the certificate of the network the survey runs in (--ca)
    "NODE_EXTRA_CA_CERTS": CA,
    "REQUESTS_CA_BUNDLE": CA,
    "PIP_CERT": CA,
    "SSL_CERT_FILE": CA,
}


def build_image(image: str, dockerfile: str, ca: Path | None) -> None:
    if not subprocess.run(
        ["docker", "image", "inspect", image], check=False, capture_output=True
    ).returncode:
        return
    context = OUT / "context"
    context.mkdir(parents=True, exist_ok=True)
    (context / "Dockerfile").write_text(dockerfile)
    (context / "ca.crt").write_text(ca.read_text() if ca else "")
    subprocess.run(
        ["docker", "build", "-q", "--label", LABEL, "-t", image, str(context)],
        check=True,
        env={**os.environ, "DOCKER_BUILDKIT": "0"},
    )


def safe(name: str) -> str:
    """A file name for a package name (@scope/name, github.com/owner/name)."""
    return name.replace("/", "__")


def cmd_run(args: argparse.Namespace) -> None:
    build_image(IMAGE, DOCKERFILE, args.ca)
    image = IMAGE
    if args.arch:
        build_image(ARCH_IMAGE, ARCH_DOCKERFILE, args.ca)
        image = ARCH_IMAGE
    if args.plain:  # needs the compilers
        build_image(BUILD_IMAGE, BUILD_DOCKERFILE, args.ca)
        image = BUILD_IMAGE
    results = OUT / f"results-{args.manager}{'-plain' if args.plain else ''}"
    results.mkdir(parents=True, exist_ok=True)
    packages = {p["name"]: p for p in json.loads(args.list.read_text())}
    names = list(packages)[: args.first]
    compiled = args.manager in ("cargo", "go") and not args.plain
    if compiled and not args.arch:
        names = [n for n in names if (BUILT / args.manager / safe(n)).is_dir()]
    if args.skip_done:
        names = [n for n in names if not (results / f"{safe(n)}.json").exists()]
    print(f"{len(names)} packages", flush=True)

    def work(name: str, slot: int) -> str:
        options = ["--security-opt", "no-new-privileges", "-v", f"{HERE}:/survey:ro"]
        for host in args.block:
            options += ["--add-host", f"{host}:0.0.0.0"]
        package = dict(packages[name], manager=args.manager, plain=args.plain)
        if args.arch:
            options += ["-v", f"{slot_volume(ARCH_CACHE, slot)}:/var/cache/pacman/pkg"]
        elif compiled:
            folder = BUILT / args.manager / safe(name)
            options += ["-v", f"{folder}:/built:ro"]
            package["bins"] = sorted(p.name for p in folder.iterdir())
        elif not args.plain and not args.no_cache:
            volume = slot_volume(CACHE + args.manager, slot)
            if low_disk(args.jobs // 4 + 1):
                subprocess.run(
                    ["docker", "volume", "rm", "-f", volume],
                    check=False,
                    capture_output=True,
                )
            options += ["-v", f"{volume}:/cache"]
        output, error = run_container(
            [
                *options,
                image,
                "python3",
                "/survey/survey_lang.py",
                "inside",
                json.dumps(package),
            ]
        )
        if error:
            (results / f"{safe(name)}.failed").write_text(error)
            return f"   FAILED:\n{error[-600:]}"
        (results / f"{safe(name)}.json").write_text(output)
        (results / f"{safe(name)}.failed").unlink(missing_ok=True)
        data = json.loads(output)
        return f"   {ran(data)}: {[item['path'] for item in data['leftovers']]}"

    in_parallel(names, args.jobs, work)


# ------------------------------------------- inside the container only ----


def as_user(
    command: list[str], env: dict[str, str], cwd: str = HOME, seconds: int = 900
) -> tuple[int | None, str]:
    """Run a command as the ordinary user; None if it had to be stopped."""
    with subprocess.Popen(
        ["setpriv", "--reuid=1000", "--regid=1000", "--init-groups", *command],
        # an open pipe that says nothing: a person who does not type
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        errors="replace",
        env=env,
        cwd=cwd,
        start_new_session=True,
    ) as process:
        try:
            output, _ = process.communicate(timeout=seconds)
            return process.returncode, output
        except subprocess.TimeoutExpired:
            # `script` puts the command in a session of its own, so stop
            # everything this user runs: politely, then for good
            for sign in ("-TERM", "-KILL"):
                subprocess.run(["pkill", sign, "-u", "tester"], check=False)
                time.sleep(1)
            return None, ""


def arch_programs(package: str) -> str:
    """Install an Arch package as root, and give the paths of its commands."""
    for command in ("pacman -S --noconfirm --needed", "pacman -Qlq"):
        result = subprocess.run(
            [*command.split(), package], check=False, capture_output=True, text=True
        )
        if result.returncode:
            sys.exit(f"{command} failed:\n{result.stderr[-2000:]}")
    paths = [Path(p) for p in result.stdout.splitlines() if p.startswith("/usr/bin/")]
    programs = [str(p) for p in paths if p.is_file()]
    if not programs:
        sys.exit("no command in this package")
    return shlex.join(programs)


def make_project() -> None:
    """A small project with a file for the usual linters and formatters."""
    folder = Path(PROJECT.replace("~", HOME))
    files = {
        "README.md": "# Sample\n\nA  small project.\n",
        "app.py": "import os\ndef add(a,b):\n    return a+b\nprint(add(1, 2))\n",
        "test_app.py": "from app import add\ndef test_add():\n    assert add(1,2)==3\n",
        "requirements.txt": "requests\n",
        "pyproject.toml": '[project]\nname = "sample"\nversion = "0.1.0"\n',
        "index.js": "const a = 1\nconsole.log( a )\n",
        "index.ts": "export const a: number = 1\n",
        "index.html": "<!doctype html><title>Sample</title><p>Hello\n",
        "style.css": "p{color:red}\n",
        "package.json": '{"name": "sample", "version": "1.0.0", "license": "MIT"}\n',
        "main.go": 'package main\nfunc main() { println("hi") }\n',
        "go.mod": "module example.org/sample\n\ngo 1.24\n",
        "Cargo.toml": '[package]\nname = "sample"\nversion = "0.1.0"\n'
        'edition = "2021"\n',
        "src/main.rs": 'fn main() { println!("hi"); }\n',
        "script.sh": "#!/bin/sh\necho $1\n",
        "config.yaml": "a: 1\nb: [1,2]\n",
        "main.tf": 'variable "a" {}\n',
        "Dockerfile": "FROM debian\nRUN true\n",
    }
    for name, text in files.items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text)
    subprocess.run(["chown", "-R", "tester:tester", str(folder)], check=True)
    git = "git init -q && git add . && git -c user.name=T -c user.email=t@example.org "
    as_user(["sh", "-c", git + "commit -qm Sample"], USER_ENV, str(folder))


def file_hashes() -> dict[str, str]:
    """The files directly in the home (.bashrc, .profile...), to see edits."""
    return {
        f"~/{path.name}": hashlib.sha256(path.read_bytes()).hexdigest()
        for path in Path(HOME).iterdir()
        if path.is_file()
    }


def processes() -> list[str]:
    """Names of the programs of the test user that are still running."""
    listing = subprocess.run(
        ["ps", "-u", "tester", "-o", "stat=,comm="], check=False, capture_output=True
    )
    lines = [line.split(None, 1) for line in listing.stdout.decode().splitlines()]
    return sorted({line[1] for line in lines if not line[0].startswith("Z")})


def main_bins(name: str, bins: list[str]) -> list[str]:
    """At most 3 commands, the one named after the package first."""
    short = name.split("/")[-1].lower()
    return sorted(bins, key=lambda b: (b.lower() != short, len(b)))[:3]


def subcommands(command: str, help_text: str) -> list[str]:
    """The first 8 subcommands listed by --help.

    Many tools do nothing at all without one: `atuin` prints its help, `atuin
    stats` opens its database. They run without arguments.
    """
    # changes nothing to what is measured, or would change the installation
    skipped = {"help", "completion", "completions", "version", "options", "commands"}
    skipped |= {"uninstall", "update", "upgrade", "self-update", "self", "usage"}
    found: list[str] = []
    in_section = False
    for line in re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", help_text).splitlines():
        if line and not line[0].isspace() or line.rstrip().endswith(":"):
            in_section = bool(re.search(r"commands?\b", line, re.IGNORECASE))
            continue
        # "  build, b   Compile", or "  tool build [options]   Compile"
        words = rf"\s{{1,8}}(?:{re.escape(command)} )?([a-z][\w:-]*)(?=[,\s]|$)"
        match = re.match(words, line)
        if in_section and match and match[1] not in skipped | {command, *found}:
            found.append(match[1])
    return found[:8]


def in_home(before: dict[str, int], after: dict[str, int]) -> list[dict[str, Any]]:
    """New places of the home, outside the sample project."""
    outside = {p: s for p, s in after.items() if not p.startswith(PROJECT)}
    return [
        {
            "path": path,
            "size": size,
            "contents": [p for p in sorted(outside) if p.startswith(path + "/")][:15],
        }
        for path, size in new_roots(before, outside).items()
    ]


def cmd_inside(args: argparse.Namespace) -> None:
    package = json.loads(args.package)
    name, manager = package["name"], MANAGERS[package["manager"]]
    bin_folder = manager.bin.replace("~", HOME)
    env = dict(USER_ENV, PATH=f"{bin_folder}:{os.environ['PATH']}")
    if "RUSTUP_HOME" in os.environ:  # the Rust compiler of the build image
        env["RUSTUP_HOME"] = os.environ["RUSTUP_HOME"]
    built = "/built/*"
    if package.get("arch"):
        built = arch_programs(package["arch"])
    make_project()
    Path("/cache").mkdir(exist_ok=True)
    subprocess.run(["chown", "tester:tester", "/cache"], check=True)
    if package["plain"]:  # forget the preparation of pipx done in the image
        for made in (".local/share/pipx", ".local/state/pipx", ".local/bin"):
            shutil.rmtree(f"{HOME}/{made}", ignore_errors=True)
        shutil.rmtree(f"{HOME}/.cache/pip", ignore_errors=True)
    start = snapshot(HOME)

    # 1. install
    compiled = package["manager"] in ("cargo", "go") and not package["plain"]
    at = "==" if package["manager"] == "pipx" else "@"
    if compiled:
        script = f"mkdir -p {bin_folder} && cp {built} {bin_folder}/"
    else:
        script = manager.install.format(
            shlex.quote(package.get("install", name) + at + package["version"])
        )
    # These only save time: no .pyc files, no report about the packages, C
    # extensions compiled without optimisation.
    install_env = dict(
        env,
        PIP_NO_COMPILE="1",
        PIP_DISABLE_PIP_VERSION_CHECK="1",
        npm_config_audit="false",
        npm_config_fund="false",
        CFLAGS="-O0",
        CXXFLAGS="-O0",
    )
    if manager.cache and not package["plain"]:
        install_env[manager.cache] = "/cache/" + package["manager"]
    code, output = as_user(["sh", "-c", script], install_env)
    if code != 0:
        sys.exit(f"install failed ({code}):\n{output[-3000:]}")
    installed = snapshot(HOME)
    hashes = file_hashes()
    present = sorted(os.listdir(bin_folder)) if os.path.isdir(bin_folder) else []

    # 2. run
    runs = []
    daemons: set[str] = set()  # still there after a command ended by itself
    screen = subprocess.Popen(
        ["Xvfb", ":9", "-screen", "0", "1280x800x24"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    project = PROJECT.replace("~", HOME)
    bins = [b for b in package["bins"] if b in present] or present
    todo = [
        [command, *arguments]
        for command in main_bins(name, bins)
        for arguments in (["--version"], ["--help"], [], ["."])
    ]
    for words in todo:  # grows while we read the first command's help
        in_terminal = f"stty rows 40 cols 120; exec {shlex.join(words)}"
        code, output = as_user(
            ["script", "-qec", in_terminal, "/dev/null"],
            dict(env, DISPLAY=":9"),
            project,
            10,
        )
        if words == [todo[0][0], "--help"]:
            todo += [[words[0], sub] for sub in subcommands(words[0], output)]
        daemons.update(processes())
        runs.append({"command": words, "exit_code": code, "output": output[-300:]})
    time.sleep(1)  # let helpers started in the background write their files
    subprocess.run(["pkill", "-TERM", "-u", "tester"], check=False)
    time.sleep(1)
    subprocess.run(["pkill", "-KILL", "-u", "tester"], check=False)
    screen.kill()

    # 3. uninstall
    if compiled:
        script = f"cd {bin_folder} && rm -f {shlex.join(present)}"
    else:
        script = manager.uninstall.format(shlex.quote(name), bins=shlex.join(present))
    code, output = as_user(["sh", "-c", script], install_env)
    if code != 0:
        sys.exit(f"uninstall failed ({code}):\n{output[-3000:]}")
    after = snapshot(HOME)
    changed = file_hashes()
    json.dump(
        {
            **package,
            "runs": runs,
            "still_running": sorted(daemons),
            # written by the tool when it ran
            "leftovers": in_home(installed, after),
            # there since the installation, and still there
            "from_install": in_home(
                start, {p: s for p, s in after.items() if p in installed}
            ),
            "edited": sorted(p for p, h in hashes.items() if changed.get(p, h) != h),
            "in_project": list(
                new_roots(
                    installed, {p: s for p, s in after.items() if p.startswith(PROJECT)}
                )
            )[:30],
            "in_tmp": sorted(
                p.name for p in Path("/tmp").iterdir() if not p.name.startswith(".X")
            )[:30],
        },
        sys.stdout,
        indent=1,
    )


# --------------------------------------------------------------- build ----


def cmd_build(args: argparse.Namespace) -> None:
    """Compile the tools in one long-lived container per job."""
    build_image(IMAGE, DOCKERFILE, args.ca)
    build_image(BUILD_IMAGE, BUILD_DOCKERFILE, args.ca)
    built = BUILT / args.manager
    built.mkdir(parents=True, exist_ok=True)
    os.chown(built, 1000, 1000)
    packages = {p["name"]: p for p in json.loads(args.list.read_text())}
    names = [
        name
        for name in list(packages)[: args.first]
        if not (built / safe(name)).exists()
        and not (built / f"{safe(name)}.failed").exists()
    ]
    print(f"{len(names)} to build", flush=True)
    folder = OUT / f"build-{args.manager}"
    folder.mkdir(exist_ok=True)
    os.chown(folder, 1000, 1000)

    def work(name: str, slot: int) -> str:
        target = folder / f"target-{slot}"
        # the shared build cache grows without limit
        if target.exists() and shutil.disk_usage("/").free < 20 * 2**30:
            shutil.rmtree(target)
        output, error = run_container(
            [
                "--security-opt",
                "no-new-privileges",
                *[o for h in args.block for o in ("--add-host", f"{h}:0.0.0.0")],
                "-v",
                f"{HERE}:/survey:ro",
                "-v",
                f"{folder}:/work",
                "-v",
                f"{built}:/built",
                BUILD_IMAGE,
                "python3",
                "/survey/survey_lang.py",
                "compile",
                args.manager,
                json.dumps(packages[name]),
                str(slot),
            ]
        )
        if error:
            (built / f"{safe(name)}.failed").write_text(error)
            return f"   FAILED: {error[-300:]}"
        return f"   {output.strip()}"

    in_parallel(names, args.jobs, work)


def go_commands(module_folder: Path, short: str) -> list[str]:
    """Folders of a Go module that hold a program, the likely main one first."""
    found = []
    for path in sorted(module_folder.rglob("*.go")):
        relative = path.parent.relative_to(module_folder)
        unwanted = {"internal", "examples", "example", "test", "tests", "testdata"}
        if path.name.endswith("_test.go") or unwanted & set(relative.parts):
            continue
        text = path.read_text(errors="replace")
        if "\npackage main" in "\n" + text and "func main()" in text:
            found.append(str(relative))
    found = list(dict.fromkeys(found))
    return sorted(
        found, key=lambda f: (f.split("/")[-1].lower() != short, f != ".", f.count("/"))
    )


def cmd_compile(args: argparse.Namespace) -> None:
    """Inside the build container: compile one tool into /built/<name>."""
    package = json.loads(args.package)
    name = package["name"]
    destination = f"/built/{safe(name)}"
    part = f"/work/part-{args.slot}"
    env = dict(
        USER_ENV,
        PATH=os.environ["PATH"],
        RUSTUP_HOME=os.environ["RUSTUP_HOME"],
        GOTOOLCHAIN="auto",
        CARGO_HOME="/work/cargo",
        CARGO_TARGET_DIR=f"/work/target-{args.slot}",
        CARGO_HTTP_CAINFO=CA,
        CARGO_BUILD_JOBS="2",
        CARGO_INCREMENTAL="0",
        # what the tool writes does not depend on how optimised it is
        CARGO_PROFILE_DEV_DEBUG="0",
        RUSTFLAGS="-Clink-arg=-fuse-ld=mold -Cstrip=symbols --cap-lints=allow",
        GOPATH="/work/go",
        GOCACHE="/work/go-cache",
        GOBIN=f"{part}/bin",
        GOFLAGS="-modcacherw",
    )
    if args.manager == "cargo":
        spec = shlex.quote(f"{name}@{package['version']}")
        install = f"cargo install --debug --root {part} {spec}"
        # Newest dependencies first: most tools then share the same ones, already
        # compiled for another tool. --locked is the version the author tested.
        script = f"rm -rf {part}; {install} || {install} --locked"
    else:
        code, output = as_user(
            ["go", "mod", "download", "-json", f"{name}@{package['version']}"], env
        )
        if code != 0:
            sys.exit(f"download failed:\n{output[-1500:]}")
        folder = Path(json.loads(output[output.index("{") :])["Dir"])
        commands = go_commands(folder, package["short"].lower())
        if not commands:
            sys.exit("no program in this module")
        path = name if commands[0] == "." else f"{name}/{commands[0]}"
        output_file = f"{part}/bin/{package['short']}"
        # a module with "replace" lines cannot be installed by name: build it
        # from its folder instead
        script = (
            f"rm -rf {part}; mkdir -p {part}/bin; "
            f"go install {shlex.quote(path)}@{package['version']} || "
            f"(cd {shlex.quote(str(folder))} && cp go.mod {part}/ && "
            f"(cp go.sum {part}/ || true) && go build -mod=mod "
            f"-modfile={part}/go.mod -o {shlex.quote(output_file)} "
            f"./{shlex.quote(commands[0])})"
        )
    code, output = as_user(["sh", "-c", script], env, seconds=args.seconds)
    if code != 0 or not os.listdir(f"{part}/bin"):
        sys.exit(f"build failed ({code}):\n{output[-2500:]}")
    as_user(["sh", "-c", f"mv {part}/bin {shlex.quote(destination)}"], env)
    print(sorted(os.listdir(destination)))


# -------------------------------------------------------------- report ----


def ran(data: dict[str, Any]) -> str:
    """Did at least one command do something else than fail?"""
    codes = [run["exit_code"] for run in data["runs"]]
    if any(run["exit_code"] is None for run in data["runs"]):
        return "yes, still running"
    return "yes" if 0 in codes else "only errors"


# Written by the package manager for any tool, or by a library that unrelated
# tools use: not one tool's own place. Also the user's own files.
COMMON = (
    "~/.npm",
    "~/.npm-global",
    "~/.cache/node-gyp",
    "~/.cache/pip",
    "~/.local/bin",
    "~/.local/share/pipx",
    "~/.local/state/pipx",
    "~/.local/share/man",
    "~/.cargo",
    "~/.rustup",
    "~/go",
    "~/.cache/go-build",
    "~/.config/go",
    "~/.cache/goimports",
    "~/.cache/huggingface",
    "~/.cache/js-v8flags",
    "~/.cache/matplotlib",
    "~/.cache/Microsoft",
    "~/.cache/ms-playwright",
    "~/.cache/puppeteer",
    "~/.cache/python-entrypoints",
    "~/.cache/snowflake",
    "~/.cache/swc-native-1000",
    "~/.cache/update-informer-rs",
    "~/.config/configstore",
    "~/.config/matplotlib",
    "~/.config/simple-update-notifier",
    "~/.jupyter",
    "~/.agents",
    "~/.bash_completion",
    "~/.node_repl_history",
)


def is_common(path: str) -> bool:
    return is_shared(path) or any(
        path == place or path.startswith((place + "/", "~/.local/state/less"))
        for place in COMMON
    )


def cmd_report(args: argparse.Namespace) -> None:
    results = [
        json.loads(file.read_text())
        for file in sorted((OUT / f"results-{args.manager}").glob("*.json"))
    ]
    with_own = [
        data
        for data in results
        if any(not is_common(item["path"]) for item in data["leftovers"])
    ]
    print(
        f"{len(results)} tools measured with {args.manager}: {len(with_own)} left "
        f"a place of their own, {sum(ran(d) == 'only errors' for d in results)} "
        "only printed errors. Tools that left nothing are not listed.\n"
    )
    print(
        "| Package | Ran | Left in the home after uninstall (observed) "
        "| Also written, shared with other apps |"
    )
    print("|---|---|---|---|")
    for data in results:
        own: list[str] = []
        shared: list[str] = []
        for item in data["leftovers"]:
            text = f"`{item['path']}` ({human(item['size'])})"
            (shared if is_common(item["path"]) else own).append(text)
        shared = [s for s in shared if "/.local/state/pipx/" not in s]  # its logs
        if not own and not shared:
            continue
        print(f"| {data['name']} | {ran(data)} | {cell(own)} | {cell(shared)} |")


def cmd_cleanup(args: argparse.Namespace) -> None:
    subprocess.run(
        ["docker", "image", "rm", BUILD_IMAGE, IMAGE, ARCH_IMAGE], check=False
    )
    for manager in MANAGERS:
        remove_volumes(CACHE + manager)
    remove_volumes(ARCH_CACHE)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    for command in ("run", "build"):
        run = sub.add_parser(command)
        run.add_argument(
            "manager", choices=MANAGERS if command == "run" else ("cargo", "go")
        )
        run.add_argument("list", type=Path)
        run.add_argument("--jobs", type=int, default=1)
        run.add_argument("--first", type=int, help="only the first N of the list")
        run.add_argument("--ca", type=Path, help="certificate of a company network")
        run.add_argument(
            "--block", action="append", default=[], help="host made unreachable"
        )
        if command == "run":
            run.add_argument("--skip-done", action="store_true")
            run.add_argument("--plain", action="store_true")
            run.add_argument("--arch", action="store_true")
            run.add_argument(
                "--no-cache", action="store_true", help="keep no downloaded package"
            )
    inside = sub.add_parser("inside")  # used by `run`, inside the container
    inside.add_argument("package")
    compile_ = sub.add_parser("compile")  # used by `build`, inside the container
    compile_.add_argument("manager")
    compile_.add_argument("package")
    compile_.add_argument("slot")
    compile_.add_argument("--seconds", type=int, default=900)
    report = sub.add_parser("report")
    report.add_argument("manager", choices=MANAGERS)
    sub.add_parser("cleanup")
    args = parser.parse_args()
    globals()[f"cmd_{args.command}"](args)


if __name__ == "__main__":
    main()
