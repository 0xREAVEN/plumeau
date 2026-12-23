#!/usr/bin/env python3
"""Survey what DevOps and system administration tools leave after a real use.

The other surveys start a tool alone, then with --help. That says little about
kubectl or terraform, which only write something once they have a cluster or a
project. Here each tool of devops-tools.toml runs a few typical commands,
against test servers (Kubernetes, Docker, SSH, databases...) on a private
network.

    survey_devops.py lab                     start the test servers
    survey_devops.py run [TOOL...]           install, use, uninstall, compare
        [--jobs N] [--skip-done] [--as-root]
    survey_devops.py report                  Markdown table from the results
    survey_devops.py popularity              refresh data/devops-popularity.json
    survey_devops.py cleanup                 remove servers, images, network

For each tool, in a fresh container:
  1. prepare a home with an SSH key and ~/.kube/config, as an administrator
     has, and a sample project in another folder; snapshot;
  2. install the tool, type its commands as an ordinary user, and note what
     each one adds to the home;
  3. uninstall it and compare the home and the system folders.

With --as-root, the commands are typed as root, as with sudo, and the whole
system is compared instead of the home: results in results-devops-root.

--proxy and --ca are for a machine that only reaches the internet through a
proxy: they are passed to the containers. --cgroup2 is for one that still has
version 1 of cgroups, which Podman and systemd refuse: `mount -t cgroup2 none DIR`.
"""

import argparse
import gzip
import json
import os
import pwd
import shutil
import signal
import subprocess
import sys
import time
import tomllib
import urllib.request
from pathlib import Path
from typing import Any

from survey import (
    HOME,
    LABEL,
    OUT,
    cell,
    fetch_json,
    human,
    in_parallel,
    new_roots,
    run_container,
    snapshot,
)
from survey_brew import DOCKERFILE as BREW_DOCKERFILE
from survey_commands import WORK, my_processes, topmost, try_command
from survey_native import (
    DISTROS,
    HOME_FOLDERS,
    imitate_desktop,
    is_shared,
    system_snapshot,
)
from system_state import BOOKKEEPING, changes, everything, in_memory, left, texts

HERE = Path(__file__).resolve().parent
TOOLS = HERE / "devops-tools.toml"
POPULARITY = HERE / "data" / "devops-popularity.json"
RESULTS = OUT / "results-devops"
RESULTS_ROOT = OUT / "results-devops-root"
LAB = "plumeau-lab"  # the Docker network, and the prefix of the servers
LAB_FILES = OUT / "devops-lab"  # what the tools need to reach the servers
DATABASES = ["postgres", "mysql", "redis", "mongo"]
SERVERS = ["k8s", "docker", "ssh", "registry", *DATABASES]
SERVERS += ["aws", "vault", "consul", "prometheus", "web"]

CHAOTIC = "https://cdn-mirror.chaotic.cx/chaotic-aur"
SALT = "https://packages.broadcom.com/artifactory"
CHAOTIC_KEY = "3056513887B78AEB"

# Where the CA certificate given with --ca goes, and how to trust it
DEBIAN_CA = (
    "COPY ca.crt /usr/local/share/ca-certificates/survey.crt\n"
    "RUN apt-get update && apt-get install -y ca-certificates curl gnupg "
    "&& update-ca-certificates "
    "&& sed -i s,http://,https://, /etc/apt/sources.list.d/debian.sources\n"
)
ARCH_CA = (
    "COPY ca.crt /etc/ca-certificates/trust-source/anchors/survey.crt\n"
    "RUN update-ca-trust\n"
)

# The publishers' own Debian repositories: name, key, address
APT_REPOSITORIES = {
    "hashicorp": (
        "https://apt.releases.hashicorp.com/gpg",
        "https://apt.releases.hashicorp.com trixie main",
    ),
    "1password": (
        "https://downloads.1password.com/linux/keys/1password.asc",
        "https://downloads.1password.com/linux/debian/amd64 stable main",
    ),
    "pgadmin": (
        "https://www.pgadmin.org/static/packages_pgadmin_org.pub",
        "https://ftp.postgresql.org/pub/pgadmin/pgadmin4/apt/trixie pgadmin4 main",
    ),
    "salt": (
        f"{SALT}/api/security/keypair/SaltProjectKey/public",
        f"{SALT}/saltproject-deb stable main",
    ),
}


def apt_repository(name: str, key: str, address: str) -> str:
    return (
        f"RUN curl -fsSL {key} | gpg --dearmor -o /usr/share/keyrings/{name}.gpg "
        f"&& echo 'deb [signed-by=/usr/share/keyrings/{name}.gpg] {address}' "
        f"> /etc/apt/sources.list.d/{name}.list\n"
    )


# Tools that an administrator's computer has anyway are there from the start.
IMAGES = {
    "arch": DISTROS["arch"].dockerfile.replace(
        "FROM archlinux:latest\n", "FROM archlinux:latest\n" + ARCH_CA
    )
    + f"""\
RUN pacman-key --init && pacman-key --populate \\
    && curl -fsSL "https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x{CHAOTIC_KEY}" \\
       | pacman-key --add - && pacman-key --lsign-key {CHAOTIC_KEY} \\
    && pacman -U --noconfirm {CHAOTIC}/chaotic-keyring.pkg.tar.zst \\
       {CHAOTIC}/chaotic-mirrorlist.pkg.tar.zst \\
    && printf '[chaotic-aur]\\nInclude = /etc/pacman.d/chaotic-mirrorlist\\n' \\
       >> /etc/pacman.conf \\
    && pacman -Syu --noconfirm openssh git less nano \\
    && setcap cap_setuid=ep /usr/bin/newuidmap \\
    && setcap cap_setgid=ep /usr/bin/newgidmap \\
    && pacman -Scc --noconfirm
""",
    "brew": BREW_DOCKERFILE.replace(
        "USER root\n",
        "USER root\nCOPY ca.crt /usr/local/share/ca-certificates/survey.crt\n"
        "RUN update-ca-certificates\n",
        1,
    ),
    "apt": "FROM debian:trixie\n"
    + DEBIAN_CA
    + "RUN apt-get install -y --no-install-recommends python3 xvfb xauth "
    "dbus-daemon procps openssh-client git less nano eatmydata\n"
    + "".join(apt_repository(n, *r) for n, r in APT_REPOSITORIES.items())
    + "RUN apt-get update\n"
    + HOME_FOLDERS,
}

AS_USER = "runuser -u tester -- env HOME=/home/tester "
COMMANDS = {  # install, uninstall
    "arch": (
        "eatmydata pacman --noconfirm -Syu --needed {}",
        "eatmydata pacman --noconfirm -Rns {}",
    ),
    "brew": (
        AS_USER + "brew install {}",
        AS_USER + "sh -c 'brew uninstall {} && brew autoremove'",
    ),
    "apt": (
        "eatmydata apt-get install -y -q {}",
        "eatmydata apt-get purge -y -q --autoremove {}",
    ),
}
BREW_PATH = "/home/linuxbrew/.linuxbrew/bin:/home/linuxbrew/.linuxbrew/sbin:"
PATHS = "/usr/local/bin:/usr/bin:/bin:/usr/local/sbin:/usr/sbin:/sbin"
FULL_SCREEN = "tui: "
SECONDS = 90  # for one command
FULL_SCREEN_SECONDS = 12


def tools() -> dict[str, dict[str, Any]]:
    return tomllib.loads(TOOLS.read_text())


def packages(name: str, tool: dict[str, Any]) -> str:
    """The package(s) to install, separated by spaces."""
    default = tool.get("brew", name) if tool.get("via") == "brew" else name
    text: str = tool.get("package") or tool.get("arch") or default
    return text


# ------------------------------------------------------------ test servers ----


def docker(*args: str, **kwargs: Any) -> subprocess.CompletedProcess[Any]:
    return subprocess.run(["docker", *args], check=True, **kwargs)


def network_options(args: argparse.Namespace) -> list[str]:
    """How a container reaches the internet (--proxy)."""
    if not args.proxy:
        return []
    direct = ",".join([*SERVERS, "localhost", "127.0.0.1", "10.0.0.0/8", ".svc"])
    options = []
    for name, value in (("https_proxy", args.proxy), ("no_proxy", direct)):
        options += ["-e", f"{name}={value}", "-e", f"{name.upper()}={value}"]
    return options


def build(tag: str, dockerfile: str, args: argparse.Namespace) -> None:
    context = OUT / "context-devops"
    context.mkdir(parents=True, exist_ok=True)
    (context / "ca.crt").write_text(args.ca.read_text() if args.ca else "")
    proxy = ["--build-arg", f"https_proxy={args.proxy}"] if args.proxy else []
    subprocess.run(
        ["docker", "build", "-q", "--label", LABEL, *proxy, "-t", tag, "-f", "-"]
        + [str(context)],
        input=dockerfile.encode(),
        check=True,
        env={**os.environ, "DOCKER_BUILDKIT": "0"},
    )


def server(name: str, options: list[str], image: str, *command: str) -> None:
    subprocess.run(
        ["docker", "rm", "-fv", f"{LAB}-{name}"], check=False, capture_output=True
    )
    docker(
        *("run", "-d", "--name", f"{LAB}-{name}", "--label", LABEL),
        *("--network", LAB, "--network-alias", name, "--hostname", name),
        *options,
        image,
        *command,
        stdout=subprocess.DEVNULL,
    )


def answer(container: str, *command: str) -> str:
    """The output of a command, tried until the server is ready."""
    for _ in range(60):
        done = subprocess.run(
            ["docker", "exec", container, *command],
            check=False,
            capture_output=True,
            text=True,
        )
        if done.returncode == 0:
            return done.stdout
        time.sleep(2)
    sys.exit(f"{container} did not start:\n{done.stderr}")


def cmd_lab(args: argparse.Namespace) -> None:
    LAB_FILES.mkdir(parents=True, exist_ok=True)
    networks = ["docker", "network", "inspect", LAB]
    if subprocess.run(networks, check=False, capture_output=True).returncode:
        docker("network", "create", "--label", LABEL, LAB)
    build(
        f"{LAB}-ssh",
        "FROM debian:trixie-slim\n"
        + DEBIAN_CA
        + "RUN apt-get install -y openssh-server python3 rsync mosh procps "
        "&& useradd -m -s /bin/bash tester && mkdir -p /run/sshd\n",
        args,
    )
    key = LAB_FILES / "id_ed25519"
    if not key.exists():
        keygen = [
            "ssh-keygen",
            "-q",
            "-t",
            "ed25519",
            "-N",
            "",
            "-f",
            "/lab/id_ed25519",
        ]
        docker("run", "--rm", "-v", f"{LAB_FILES}:/lab", f"{LAB}-ssh", *keygen)
    internet = network_options(args)
    if args.ca:
        internet += ["-v", f"{args.ca}:/etc/ssl/certs/ca-certificates.crt:ro"]

    server("registry", ["-p", "127.0.0.1:5000:5000"], "registry:2")
    server(
        *("k8s", ["--privileged", "--tmpfs", "/run", *internet]),
        *("rancher/k3s:latest", "server", "--tls-san", "k8s"),
        *("--disable", "traefik", "--write-kubeconfig-mode", "644"),
    )
    server(
        *("docker", ["--privileged", "-e", "DOCKER_TLS_CERTDIR=", *internet]),
        # not the usual 172.17.0.1: it can be the address of --proxy
        *("docker:dind", "--insecure-registry", "registry:5000"),
        *(
            "--bip=10.200.0.1/24",
            "--default-address-pool",
            "base=10.201.0.0/16,size=24",
        ),
    )
    server(
        *("ssh", ["-v", f"{key}.pub:/key.pub:ro"], f"{LAB}-ssh", "sh", "-c"),
        "install -d -o tester -m 700 /home/tester/.ssh && install -o tester -m 600 "
        "/key.pub /home/tester/.ssh/authorized_keys && exec /usr/sbin/sshd -D",
    )
    server("postgres", ["-e", "POSTGRES_HOST_AUTH_METHOD=trust"], "postgres:latest")
    server("mysql", ["-e", "MARIADB_ROOT_PASSWORD=root"], "mariadb:latest")
    server("redis", [], "redis:latest")
    server("mongo", [], "mongo:latest")
    server("aws", [], "motoserver/moto:latest")  # imitates the AWS services
    vault = ["-e", "VAULT_DEV_ROOT_TOKEN_ID=root", "--cap-add", "IPC_LOCK"]
    server("vault", vault, "hashicorp/vault:latest")
    server("consul", [], "hashicorp/consul:latest", "agent", "-dev", "-client=0.0.0.0")
    server("prometheus", [], "prom/prometheus:latest")
    # a web site with an (empty) repository of Helm charts and one of git
    server(
        *("web", [], f"{LAB}-ssh", "sh", "-c"),
        "mkdir -p /w/charts && cd /w && echo hello > index.html "
        "&& printf 'apiVersion: v1\\nentries: {}\\n' > charts/index.yaml "
        "&& exec python3 -m http.server 8080",
    )

    docker("pull", "-q", "alpine:latest")
    docker("tag", "alpine:latest", "127.0.0.1:5000/alpine:latest")
    docker("push", "-q", "127.0.0.1:5000/alpine:latest")
    answer(f"{LAB}-docker", "docker", "info")
    text = answer(f"{LAB}-k8s", "cat", "/etc/rancher/k3s/k3s.yaml")
    (LAB_FILES / "kubeconfig").write_text(text.replace("127.0.0.1", "k8s"))
    print("the test servers are ready")


# --------------------------------------------------------------------- run ----


def cmd_run(args: argparse.Namespace) -> None:
    catalogue = tools()
    names = args.tools or list(catalogue)
    unknown = [n for n in names if n not in catalogue]
    if unknown:
        sys.exit(f"not in {TOOLS.name}: {', '.join(unknown)}")
    if not (LAB_FILES / "kubeconfig").exists():
        sys.exit("start the test servers first: survey_devops.py lab")
    results = RESULTS_ROOT if args.as_root else RESULTS
    if args.as_root:  # Homebrew refuses to run as root
        names = [n for n in names if catalogue[n].get("via") != "brew"]
    results.mkdir(parents=True, exist_ok=True)
    if args.skip_done:
        names = [n for n in names if not (results / f"{n}.json").exists()]
    for via in {catalogue[n].get("via", "arch") for n in names}:
        if not args.keep_image:
            build(f"plumeau-survey-devops-{via}", IMAGES[via], args)

    def work(name: str, slot: int) -> str:
        via = catalogue[name].get("via", "arch")
        rights = ["--privileged"] if catalogue[name].get("privileged") else []
        output, error = run_container(
            [
                *rights,
                *("--user", "root", "--network", LAB, *network_options(args)),
                *("-v", f"{HERE}:/survey:ro", "-v", f"{LAB_FILES}:/lab:ro"),
                # programs that build their own sandbox (Podman, Chromium)
                *("--security-opt", "seccomp=unconfined", "--device", "/dev/fuse"),
                *("--cap-add", "IPC_LOCK"),  # vault refuses to start without it
                *("--security-opt", "apparmor=unconfined"),
                *(["-v", f"{args.cgroup2}:/sys/fs/cgroup"] if args.cgroup2 else []),
                f"plumeau-survey-devops-{via}",
                *("python3", "/survey/survey_devops.py", "inside", name),
                *(["--as-root"] if args.as_root else []),
            ]
        )
        if error:
            (results / f"{name}.failed").write_text(error)
            return f"   FAILED:\n{error}"
        (results / f"{name}.failed").unlink(missing_ok=True)
        (results / f"{name}.json").write_text(output)
        data = json.loads(output)
        codes = [c.get("exit_code") for c in data["commands"]]
        return f"   {codes} {[item['path'] for item in data['leftovers']]}"

    in_parallel(names, args.jobs, work)


# ------------------------------------------- inside the container only ----


PROJECT = {
    "README.md": "# Sample\n",
    "main.tf": 'variable "a" {\n  default = 1\n}\n\nresource "random_id" "r" {\n'
    '  byte_length = 4\n}\n\noutput "r" {\n  value = random_id.r.hex\n}\n',
    "Dockerfile": "FROM registry:5000/alpine\nRUN true\n",
    "docker-compose.yml": "services:\n  a:\n    image: registry:5000/alpine\n"
    "    command: sleep 60\n",
    "k8s.yaml": "apiVersion: v1\nkind: ConfigMap\nmetadata:\n  name: demo\n"
    "data:\n  a: b\n",
    "cfn.yaml": "AWSTemplateFormatVersion: '2010-09-09'\nResources:\n  B:\n"
    "    Type: AWS::S3::Bucket\n",
    "hosts": "ssh\n",
    "playbook.yml": "- name: Demo\n  hosts: all\n  tasks:\n"
    "    - name: Ping\n      ansible.builtin.ping:\n",
    "fabfile.py": "from fabric import task\n\n@task\ndef hi(c):\n    c.run('true')\n",
    "config.yaml": "a: 1\nb: [1, 2]\n",
    "app.py": "import os\nprint(os.getcwd())\n",
    "main.go": 'package main\n\nfunc main() { println("hi") }\n',
    "go.mod": "module example.org/sample\n\ngo 1.24\n",
    "package.json": '{"name": "sample", "version": "1.0.0", "license": "MIT"}\n',
    "script.sh": "#!/bin/sh\necho hello\n",
    "app.log": '1.2.3.4 - - [01/Dec/2026:10:00:00 +0000] "GET / HTTP/1.1" 200 5 '
    '"-" "curl"\n',
    ".github/workflows/ci.yml": "name: ci\non: push\njobs:\n  a:\n"
    "    runs-on: ubuntu-latest\n    steps:\n      - run: echo hi\n",
}


def prepare() -> None:
    """The home of an administrator, and a sample project outside of it."""
    os.chmod("/dev/fuse", 0o666)  # as on a desktop, for sshfs
    imitate_desktop()
    user = pwd.getpwnam("tester")
    for folder, source, name in (
        (".ssh", "id_ed25519", "id_ed25519"),
        (".ssh", "id_ed25519.pub", "id_ed25519.pub"),
        (".kube", "kubeconfig", "config"),
    ):
        Path(HOME, folder).mkdir(mode=0o700, exist_ok=True)
        shutil.copyfile(f"/lab/{source}", f"{HOME}/{folder}/{name}")
        os.chmod(f"{HOME}/{folder}/{name}", 0o600)
    Path(HOME, ".ssh/config").write_text("Host *\n  StrictHostKeyChecking accept-new\n")
    bashrc = Path(HOME, ".bashrc")
    if not bashrc.exists():
        bashrc.write_text("# .bashrc\n")
    for name, text in PROJECT.items():
        path = Path(WORK, name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    git = "git -c init.defaultBranch=main -c user.name=T -c user.email=t@example.org"
    script = f"cd {WORK} && {git} init -q && {git} add . && {git} commit -qm Sample"
    subprocess.run(["sh", "-c", script], check=True, stdout=subprocess.DEVNULL)
    # not run() on each file: one command for the whole tree
    for top in (WORK, f"{HOME}/.ssh", f"{HOME}/.kube", str(bashrc)):
        subprocess.run(["chown", "-R", f"{user.pw_uid}:{user.pw_gid}", top], check=True)


def contents() -> dict[str, bytes]:
    """The small files of the home, to see which ones a tool changed."""
    found = {}
    for path in Path(HOME).rglob("*"):
        if path.is_file() and not path.is_symlink() and path.stat().st_size < 100_000:
            found["~/" + str(path.relative_to(HOME))] = path.read_bytes()
    return found


def shell(command: str) -> None:
    done = subprocess.run(
        command, shell=True, check=False, capture_output=True, text=True, cwd="/"
    )
    if done.returncode:
        text = (done.stdout[-1500:] + done.stderr[-1500:]).strip()
        sys.exit(f"{command} failed:\n{text}")


def still_owned(via: str) -> set[str]:
    """The files of the packages still installed (dependencies that were kept)."""
    if via == "brew":
        return set()
    distro = DISTROS["debian" if via == "apt" else via]
    listing = subprocess.run(
        distro.owned.format(), shell=True, check=True, capture_output=True, text=True
    ).stdout
    return {line.rstrip("/") for line in listing.splitlines()}


def cmd_inside(args: argparse.Namespace) -> None:
    tool = tools()[args.tool]
    via = tool.get("via", "arch")
    install, uninstall = (c.format(packages(args.tool, tool)) for c in COMMANDS[via])
    prepare()
    user, home = "tester", HOME
    if args.as_root:
        user, home = "root", "/root"
        copy = "cp -r {0}/.ssh {0}/.kube /root/ && chmod -R go= /root/.ssh /root/.kube"
        shell(copy.format(HOME))
        shell(f"chown -R root:root {WORK}")
    before, small_files = snapshot(), contents()
    system_before = everything() if args.as_root else system_snapshot()
    content_before = texts(system_before) if args.as_root else {}
    memory_before = in_memory()
    shell(install)

    environment = {
        "HOME": home,
        "USER": user,
        "SHELL": "/bin/bash",
        "LANG": "C.UTF-8",
        "TERM": "xterm-256color",
        "PATH": (BREW_PATH if via == "brew" else "") + PATHS,
        "XDG_RUNTIME_DIR": "/run/user/1000",
        "PAGER": "cat",
        "AWS_PAGER": "",
        # Podman's usual way to store images does not work inside a container
        "STORAGE_DRIVER": "vfs",
        "DOCKER_HOST": "tcp://docker:2375",
        # for the tools that bring their own list of certificates (--ca)
        "SSL_CERT_FILE": "/etc/ssl/certs/ca-certificates.crt",
        "REQUESTS_CA_BUNDLE": "/etc/ssl/certs/ca-certificates.crt",
        "NODE_EXTRA_CA_CERTS": "/etc/ssl/certs/ca-certificates.crt",
        **{k: v for k, v in os.environ.items() if k.lower().endswith("_proxy")},
    }
    used = subprocess.run(
        [
            *("runuser", "-u", user, "--", "env", "-i"),
            *(f"{k}={v}" for k, v in environment.items()),
            *("dbus-run-session", "--", "xvfb-run", "-a"),
            *("python3", __file__, "as-user", args.tool),
        ],
        check=False,
        capture_output=True,
        text=True,
        errors="replace",
        stdin=subprocess.DEVNULL,
    )
    lines = [x for x in used.stdout.splitlines() if x.startswith('{"command"')]
    if not lines:
        sys.exit(f"the commands could not be tried:\n{used.stderr[-2000:]}")
    subprocess.run(["pkill", "-KILL", "-u", "tester"], check=False)
    time.sleep(1)

    shell(uninstall)
    if args.as_root:
        distro = "debian" if via == "apt" else via
        now_texts = texts(set(content_before))
        json.dump(
            {
                "tool": args.tool,
                "via": via,
                "packages": packages(args.tool, tool),
                "commands": [json.loads(x) for x in lines],
                "leftovers": left(system_before, distro),
                "changed": {
                    path: changes(old, now_texts.get(path, b""))
                    for path, old in content_before.items()
                    if now_texts.get(path) != old and not path.startswith("/usr/")
                },
                "live": sorted(in_memory() - memory_before),
            },
            sys.stdout,
            indent=1,
        )
        return
    after = snapshot()
    now = contents()
    json.dump(
        {
            "tool": args.tool,
            "via": via,
            "packages": packages(args.tool, tool),
            "commands": [json.loads(x) for x in lines],
            "leftovers": [
                {
                    "path": path,
                    "size": size,
                    "contents": [p for p in sorted(after) if p.startswith(path + "/")][
                        :15
                    ],
                }
                for path, size in new_roots(before, after).items()
                if path != "~/.homebrew"  # Homebrew's own
            ],
            # files that were there before the tool, and that it changed
            "changed": sorted(p for p in small_files if now.get(p) != small_files[p]),
            "system": topmost(system_snapshot() - system_before - still_owned(via)),
        },
        sys.stdout,
        indent=1,
    )


def cmd_as_user(args: argparse.Namespace) -> None:
    """Type the commands of a tool, one JSON line of output for each."""
    session = my_processes()  # the virtual screen and the session D-Bus
    seen = set(snapshot())
    for line in tools()[args.tool]["use"]:
        full_screen = line.startswith(FULL_SCREEN)
        seconds = FULL_SCREEN_SECONDS if full_screen else SECONDS
        command = ["bash", "-c", line.removeprefix(FULL_SCREEN)]
        result = {"command": line, **try_command(command, seconds, session)}
        for pid in my_processes() - session:  # left running in the background
            try:
                os.kill(pid, signal.SIGKILL)
            except OSError:
                continue
        now = set(snapshot())
        result["created"] = topmost(now - seen)[:20]
        seen |= now
        print(json.dumps(result), flush=True)


# ------------------------------------------------------ popularity, report ----


def cmd_popularity(args: argparse.Namespace) -> None:
    """How many times each tool was installed: Homebrew, one year; and on how
    many of the Debian machines that take part in popcon."""
    url = "https://formulae.brew.sh/api/analytics/install/365d.json"
    brew = {
        item["formula"]: int(item["count"].replace(",", ""))
        for item in fetch_json(url)["items"]
    }
    with urllib.request.urlopen("https://popcon.debian.org/by_inst.gz") as answer:
        lines = gzip.decompress(answer.read()).decode(errors="replace").splitlines()
    rows = [line.split() for line in lines if line[:1].isdigit()]
    debian = {row[1]: int(row[2]) for row in rows if len(row) > 2}
    found = {
        name: {
            "homebrew": brew.get(tool.get("brew", name)),
            "debian": debian.get(tool.get("deb", name)),
        }
        for name, tool in tools().items()
    }
    POPULARITY.write_text(json.dumps(found, indent=1) + "\n")


def cmd_report(args: argparse.Namespace) -> None:
    popularity = json.loads(POPULARITY.read_text())
    group = ""
    for name, tool in tools().items():
        if tool["group"] != group:
            group = tool["group"]
            print(f"\n## {group}\n")
            print(
                "| Tool | Homebrew installs | Debian machines "
                "| Left in the home (observed) | Shared with other apps "
                "| Left in the system |"
            )
            print("|---|---|---|---|---|---|")
        counts = [popularity[name][k] for k in ("homebrew", "debian")]
        numbers = " | ".join("" if c is None else f"{c:,}" for c in counts)
        file = RESULTS / f"{name}.json"
        if not file.exists():
            print(f"| {name} | {numbers} | not measured | | |")
            continue
        data = json.loads(file.read_text())
        own: list[str] = []
        shared: list[str] = [f"`{p}` (changed)" for p in data["changed"]]
        for item in data["leftovers"]:
            text = f"`{item['path']}` ({human(item['size'])})"
            (shared if is_shared(item["path"]) else own).append(text)
        system = {p: "" for p in data["system"] if not BOOKKEEPING.match(p)}
        file = RESULTS_ROOT / f"{name}.json"  # looked at the whole system
        if file.exists():
            for item in json.loads(file.read_text())["leftovers"]:
                path = item["path"]
                if not path.startswith("/root/") and not BOOKKEEPING.match(path):
                    system[path] = f" ({human(item['size'])})"
        outside = [f"`{path}`{size}" for path, size in sorted(system.items())]
        print(
            f"| {name} | {numbers} | {cell(own)} | {cell(shared)} | {cell(outside)} |"
        )


def cmd_cleanup(args: argparse.Namespace) -> None:
    for name in SERVERS:
        subprocess.run(["docker", "rm", "-fv", f"{LAB}-{name}"], check=False)
    subprocess.run(["docker", "network", "rm", LAB], check=False)
    images = [f"plumeau-survey-devops-{via}" for via in IMAGES]
    subprocess.run(["docker", "rmi", "-f", f"{LAB}-ssh", *images], check=False)


def add_options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--proxy", help="address of a proxy for the containers")
    parser.add_argument("--ca", type=Path, help="certificates the proxy needs")
    parser.add_argument(
        "--cgroup2", help="where cgroup v2 is mounted, if /sys/fs/cgroup is not one"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    add_options(parser)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("lab")
    run = sub.add_parser("run")
    run.add_argument("tools", nargs="*", help="default: the whole list")
    run.add_argument("--jobs", type=int, default=1, help="tools at the same time")
    run.add_argument(
        "--skip-done", action="store_true", help="skip tools that have a result"
    )
    run.add_argument(
        "--keep-image", action="store_true", help="use the images of the last run"
    )
    run.add_argument("--as-root", action="store_true", help="type them as root")
    for action in ("inside", "as-user"):  # used by `run`, inside the container
        inside = sub.add_parser(action)
        inside.add_argument("tool")
        inside.add_argument("--as-root", action="store_true")
    for action in ("report", "popularity", "cleanup"):
        sub.add_parser(action)
    args = parser.parse_args()
    globals()[f"cmd_{args.action.replace('-', '_')}"](args)


if __name__ == "__main__":
    main()
