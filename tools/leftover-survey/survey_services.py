#!/usr/bin/env python3
"""Survey what server software leaves in the system, after it really ran.

survey_commands.py installs and removes Debian packages, but no service runs in
its containers: what a service writes while it works (images of Docker,
databases, certificates) was missing. Here systemd runs in the container, as on
a server, and each service of devops-services.toml is started and used.

    survey_services.py run [SERVICE...]      install, use, remove, purge, compare
        [--jobs N] [--skip-done]
    survey_services.py report                Markdown table from the results

Many administrators install these services from the publisher's own repository
rather than from Debian: devops-services.toml says which.

For each service, in a fresh Debian 13 container:
  1. add the repository, snapshot the system folders, the users and /root;
  2. install, start, and type a few commands as root;
  3. `apt remove --autoremove`, compare; `apt purge`, compare again.

The options --proxy, --ca and --cgroup2 are those of survey_devops.py, whose
network of test servers must be running (`survey_devops.py lab`).
"""

import argparse
import json
import os
import re
import subprocess
import sys
import time
import tomllib
import uuid
from pathlib import Path
from typing import Any

from survey import LABEL, OUT, cell, human, in_parallel
from survey_commands import debian_config_files, debian_packages, topmost
from survey_devops import (
    APT_REPOSITORIES,
    DEBIAN_CA,
    LAB,
    add_options,
    build,
    network_options,
)
from survey_native import system_snapshot, users

HERE = Path(__file__).resolve().parent
SERVICES = HERE / "devops-services.toml"
RESULTS = OUT / "results-services"
IMAGE = "plumeau-survey-services"
TIMEOUT = 1200

# Not shown in the tables: links that start services, records of dpkg's helpers,
# and what the libraries installed with a service leave
BOOKKEEPING = re.compile(
    r"/etc/rc.\.d/|/etc/systemd/(system|user)/.*(\.wants|\.requires|\.service)(/|$)"
    r"|/etc/(alternatives|apparmor\.d|apparmor|runit|fonts|perl|xml|sgml|hosts\.)"
    r"|/var/lib/(ucf|libuuid)|/usr/local/share/fonts"
)

REPOSITORIES = APT_REPOSITORIES | {
    "docker": (
        "https://download.docker.com/linux/debian/gpg",
        "https://download.docker.com/linux/debian trixie stable",
    ),
    "kubernetes": (
        "https://pkgs.k8s.io/core:/stable:/v1.34/deb/Release.key",
        "https://pkgs.k8s.io/core:/stable:/v1.34/deb/ /",
    ),
    "nginx": (
        "https://nginx.org/keys/nginx_signing.key",
        "https://nginx.org/packages/debian trixie nginx",
    ),
    "mysql": (
        "https://repo.mysql.com/RPM-GPG-KEY-mysql-2025",
        "https://repo.mysql.com/apt/debian trixie mysql-8.4-lts",
    ),
    "mongodb": (  # nothing for Debian 13: people use the packages of 12
        "https://pgp.mongodb.com/server-8.0.asc",
        "https://repo.mongodb.org/apt/debian bookworm/mongodb-org/8.0 main",
    ),
    "influxdata": (
        "https://repos.influxdata.com/influxdata-archive.key",
        "https://repos.influxdata.com/debian stable main",
    ),
    "elastic": (
        "https://artifacts.elastic.co/GPG-KEY-elasticsearch",
        "https://artifacts.elastic.co/packages/9.x/apt stable main",
    ),
    "grafana": (
        "https://apt.grafana.com/gpg.key",
        "https://apt.grafana.com stable main",
    ),
    "zabbix": (
        "https://repo.zabbix.com/zabbix-official-repo-apr2024.gpg",
        "https://repo.zabbix.com/zabbix/7.0/debian trixie main",
    ),
    "webmin": (
        "https://download.webmin.com/developers-key.asc",
        "https://download.webmin.com/download/newkey/repository stable contrib",
    ),
    "jenkins": (
        "https://pkg.jenkins.io/debian-stable/jenkins.io-2026.key",
        "https://pkg.jenkins.io/debian-stable binary/",
    ),
    "gitlab-runner": (
        "https://packages.gitlab.com/runner/gitlab-runner/gpgkey",
        "https://packages.gitlab.com/runner/gitlab-runner/debian trixie main",
    ),
    "rundeck": (
        "https://packages.rundeck.com/pagerduty/rundeck/gpgkey",
        "https://packages.rundeck.com/pagerduty/rundeck/any/ any main",
    ),
    "wazuh": (
        "https://packages.wazuh.com/key/GPG-KEY-WAZUH",
        "https://packages.wazuh.com/4.x/apt stable main",
    ),
    "teleport": (
        "https://apt.releases.teleport.dev/gpg",
        "https://apt.releases.teleport.dev/debian trixie stable/v18",
    ),
    "tailscale": (
        "https://pkgs.tailscale.com/stable/debian/trixie.noarmor.gpg",
        "https://pkgs.tailscale.com/stable/debian trixie main",
    ),
    "netbird": (
        "https://pkgs.netbird.io/debian/public.key",
        "https://pkgs.netbird.io/debian stable main",
    ),
    "zerotier": (
        "https://download.zerotier.com/contact%40zerotier.com.gpg",
        "https://download.zerotier.com/debian/trixie trixie main",
    ),
    "cloudflared": (
        "https://pkg.cloudflare.com/cloudflare-main.gpg",
        "https://pkg.cloudflare.com/cloudflared any main",
    ),
}

# A small server: systemd, and what the Debian installer puts on every machine.
DOCKERFILE = (
    "FROM debian:trixie\n"
    + DEBIAN_CA
    + """\
RUN apt-get install -y --no-install-recommends systemd systemd-sysv dbus python3 eatmydata procps \\
      iproute2 iptables kmod cron logrotate udev sudo less nano \\
    && apt-get clean && rm -f /usr/sbin/policy-rc.d /etc/machine-id \\
    && systemctl mask systemd-udevd systemd-resolved getty.target console-getty \\
      systemd-networkd systemd-networkd-wait-online
CMD ["/sbin/init"]
"""
)


def services() -> dict[str, dict[str, Any]]:
    return tomllib.loads(SERVICES.read_text())


def cmd_run(args: argparse.Namespace) -> None:
    catalogue = services()
    names = args.services or list(catalogue)
    RESULTS.mkdir(parents=True, exist_ok=True)
    if args.skip_done:
        names = [n for n in names if not (RESULTS / f"{n}.json").exists()]
    if not args.keep_image:
        build(IMAGE, DOCKERFILE, args)

    def work(name: str, slot: int) -> str:
        container = f"plumeau-survey-{uuid.uuid4().hex}"
        cgroup = args.cgroup2 or "/sys/fs/cgroup"
        subprocess.run(
            [
                *("docker", "run", "-d", "--rm", "--name", container),
                *("--label", LABEL, "--privileged", "--network", LAB),
                *("--memory=4g", "--cpus=2", "--hostname", "server"),
                *("--tmpfs", "/run", "--tmpfs", "/tmp", "-v", f"{HERE}:/survey:ro"),
                # Docker cannot keep its images on the disk of a container
                *("-v", "/var/lib", "-v", f"{cgroup}:/sys/fs/cgroup"),
                *network_options(args),
                IMAGE,
            ],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        inside = ["python3", "/survey/survey_services.py", "inside", name]
        try:
            done = subprocess.run(
                ["docker", "exec", container, *inside],
                check=False,
                capture_output=True,
                text=True,
                timeout=TIMEOUT,
            )
            error = done.stderr[-3000:] if done.returncode else ""
        except subprocess.TimeoutExpired:
            error = f"not finished after {TIMEOUT} s"
        subprocess.run(
            ["docker", "rm", "-fv", container], check=False, capture_output=True
        )
        if error:
            (RESULTS / f"{name}.failed").write_text(error)
            return f"   FAILED:\n{error}"
        (RESULTS / f"{name}.failed").unlink(missing_ok=True)
        (RESULTS / f"{name}.json").write_text(done.stdout)
        data = json.loads(done.stdout)
        return (
            f"   {data['units']} {[c['exit_code'] for c in data['commands']]}\n"
            f"   removed: {[i['path'] for i in data['after_remove']]}\n"
            f"   purged: {[i['path'] for i in data['after_purge']]}"
        )

    in_parallel(names, args.jobs, work)


# ------------------------------------------- inside the container only ----


def shell(command: str, seconds: int = 900) -> tuple[int, str]:
    try:
        done = subprocess.run(
            command,
            shell=True,
            check=False,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
            timeout=seconds,
            env={**os.environ, "DEBIAN_FRONTEND": "noninteractive", "HOME": "/root"},
            cwd="/root",
        )
    except subprocess.TimeoutExpired:
        return 124, "stopped: still running"
    return done.returncode, done.stdout


def must(command: str) -> None:
    code, output = shell(command)
    if code:
        sys.exit(f"{command} failed:\n{output[-2500:]}")


def everything() -> set[str]:
    """The system folders, and root's home."""
    root = {str(path) for path in Path("/root").rglob("*")}
    # systemd's own records, whatever is installed
    own = (
        "/var/lib/systemd",
        "/var/log/journal",
        "/var/lib/private/systemd",
        "/var/tmp/systemd-private",
    )
    return {p for p in system_snapshot() if not p.startswith(own)} | root


def size(path: str) -> int:
    _, output = shell(f"du -sb '{path}' 2>/dev/null")
    return int(output.split()[0]) if output else 0


def left(before: set[str]) -> list[dict[str, Any]]:
    """What is new, without the files of the packages still there."""
    _, listing = shell(
        "dpkg-query -W -f '${db:Status-Status} ${binary:Package}\\n' "
        "| sed -n 's/^installed //p' | xargs dpkg -L"
    )
    config = debian_config_files()  # what plumeau's deb plugin finds
    config |= {str(folder) for path in config for folder in Path(path).parents}
    now = everything() - before - {line.rstrip("/") for line in listing.splitlines()}
    return [
        {
            "path": path,
            "size": size(path),
            "files": sum(p.startswith(path + "/") for p in now) or 1,
            # every file of it is a configuration file listed by its package
            "seen_by_plumeau": all(
                p in config for p in now if p == path or p.startswith(path + "/")
            ),
            "contents": sorted(p for p in now if p.startswith(path + "/"))[:15],
        }
        for path in topmost(now)
    ]


def cmd_inside(args: argparse.Namespace) -> None:
    service = services()[args.service]
    names = service.get("packages", args.service)
    units = service.get("units", args.service).split()
    for _ in range(30):  # systemd is starting
        if shell("systemctl is-system-running")[1].strip() in ("running", "degraded"):
            break
        time.sleep(1)
    # in /run: not part of what is compared
    proxy = os.environ.get("https_proxy", "")
    if proxy:
        direct = os.environ["no_proxy"]
        shell(
            "systemctl set-environment "
            f"HTTPS_PROXY={proxy} https_proxy={proxy} NO_PROXY={direct}"
        )
    if "repository" in service:
        name = service["repository"]
        key, address = REPOSITORIES[name]
        must(
            f"curl -fsSL {key} -o /tmp/key && (gpg --dearmor < /tmp/key "
            f"> /etc/apt/keyrings/{name}.gpg 2>/dev/null "
            f"|| cp /tmp/key /etc/apt/keyrings/{name}.gpg) && echo 'deb "
            f"[signed-by=/etc/apt/keyrings/{name}.gpg] {address}' "
            f"> /etc/apt/sources.list.d/{name}.list"
        )
    must("rm -rf /root/.gnupg && apt-get update -q")
    before, users_before = everything(), users()
    packages_before = debian_packages()

    code, output = shell(f"eatmydata apt-get install -y -q {names}")
    if "repair" in service:
        must(service["repair"])
        code, output = shell("dpkg --configure -a")
    if code:
        sys.exit(f"the installation failed:\n{output[-2500:]}")
    came_with = debian_packages() - packages_before
    for unit in units:
        shell(
            f"systemctl daemon-reload; systemctl reset-failed; systemctl start {unit}",
            120,
        )
    time.sleep(5)
    commands = []
    for line in service["use"]:
        code, output = shell(line, 120)
        end = [text[-300:] for text in output.splitlines()[-3:]]
        commands.append({"command": line, "exit_code": code, "output_end": end})
    states = {u: shell(f"systemctl is-active {u}")[1].strip() for u in units}
    logs = {
        unit: shell(f"journalctl -u {unit} -n 8 -o cat")[1].splitlines()
        for unit, state in states.items()
        if state != "active"
    }

    must(f"eatmydata apt-get remove -y -q --autoremove {names}")
    after_remove = left(before)
    must(f"eatmydata apt-get purge -y -q --autoremove {names} '~c'")
    json.dump(
        {
            "service": args.service,
            "packages": names,
            "repository": service.get("repository", "debian"),
            "units": states,
            "logs": logs,
            "commands": commands,
            "installed_with": sorted(came_with - set(names.split())),
            "after_remove": after_remove,
            "after_purge": left(before),
            # not removed with it: the tables of leftovers do not count them
            "still_installed": sorted(debian_packages() - packages_before),
            "users": sorted(users() - users_before),
        },
        sys.stdout,
        indent=1,
    )


# -------------------------------------------------------------- report ----


def cmd_report(args: argparse.Namespace) -> None:
    group = ""
    for name, service in services().items():
        if service["group"] != group:
            group = service["group"]
            print(f"\n## {group}\n")
            print(
                "| Service | From | Ran | Left after `remove`, not seen by plumeau "
                "| Still there after `purge` | Users left |"
            )
            print("|---|---|---|---|---|---|")
        file = RESULTS / f"{name}.json"
        source = service.get("repository", "Debian")
        if not file.exists():
            print(f"| {name} | {source} | not measured | | | |")
            continue
        data = json.loads(file.read_text())
        ran = "yes" if set(data["units"].values()) <= {"active"} else "no"
        removed, purged = (
            [
                f"`{item['path']}` ({human(item['size'])})"
                for item in data[key]
                if not BOOKKEEPING.match(item["path"])
                and not (key == "after_remove" and item["seen_by_plumeau"])
            ]
            for key in ("after_remove", "after_purge")
        )
        people = [f"`{user}`" for user in data["users"]]
        print(
            f"| {name} | {source} | {ran} | {cell(removed)} | {cell(purged)} "
            f"| {cell(people)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    add_options(parser)
    sub = parser.add_subparsers(dest="action", required=True)
    run = sub.add_parser("run")
    run.add_argument("services", nargs="*", help="default: the whole list")
    run.add_argument("--jobs", type=int, default=1, help="services at the same time")
    run.add_argument(
        "--skip-done", action="store_true", help="skip services that have a result"
    )
    run.add_argument(
        "--keep-image", action="store_true", help="use the image of the last run"
    )
    # used by `run`, inside the container
    sub.add_parser("inside").add_argument("service")
    sub.add_parser("report")
    args = parser.parse_args()
    globals()[f"cmd_{args.action}"](args)


if __name__ == "__main__":
    main()
