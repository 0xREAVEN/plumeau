#!/usr/bin/env python3
"""Survey what server software leaves in the system, after it really ran.

survey_commands.py installs and removes Debian packages, but no service runs in
its containers: what a service writes while it works (images of Docker,
databases, certificates) was missing. Here systemd runs in the container, as on
a server, and each service of devops-services.toml is started and used.

    survey_services.py run [SERVICE...]      install, use, remove, purge, compare
        [--distro debian|fedora] [--jobs N] [--skip-done]
    survey_services.py report                Markdown table from the results
        [--distro debian|fedora]

Many administrators install these services from the publisher's own repository
rather than from Debian: devops-services.toml says which.
devops-services-fedora.toml does the same for Fedora, the base of Bazzite.

For each service, in a fresh container:
  1. add the repository, snapshot the whole system: files, users, and what
     only lives in memory (processes, network interfaces, firewall rules);
  2. install, start, and type a few commands as root;
  3. `apt remove --autoremove`, compare; `apt purge`, compare again. Fedora has
     only `dnf remove`: compared once.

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
from survey_commands import debian_packages
from survey_devops import (
    APT_REPOSITORIES,
    DEBIAN_CA,
    LAB,
    add_options,
    build,
    network_options,
)
from survey_native import users
from system_state import BOOKKEEPING, changes, everything, in_memory, left, shell, texts

HERE = Path(__file__).resolve().parent
SERVICES = HERE / "devops-services.toml"
SERVICES_FEDORA = HERE / "devops-services-fedora.toml"
RESULTS = {
    "debian": OUT / "results-services",
    "fedora": OUT / "results-services-fedora",
}
TIMEOUT = 2400

# Files of the mail server that several services bring with them, and that apt
# does not remove with them: Exim, or Postfix with its certificate.
MAIL = {
    "exim4-base": re.compile(
        r"/etc/(aliases|mailname|email-addresses|exim4|default/exim4)"
        r"|/var/(lib|log|spool)/exim4|/usr/bin/[Mm]ailx?$"
        r"|/usr/share/man/man1/[Mm]ailx?\."
    ),
    "postfix": re.compile(
        r"/etc/(aliases|postfix|mailname)|/var/(lib|spool)/postfix"
        r"|/etc/ssl/(certs|private)/"
    ),
}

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
    "clickhouse": (
        "https://packages.clickhouse.com/rpm/lts/repodata/repomd.xml.key",
        "https://packages.clickhouse.com/deb stable main",
    ),
    "pgdg": (
        "https://www.postgresql.org/media/keys/ACCC4CF8.asc",
        "https://apt.postgresql.org/pub/repos/apt trixie-pgdg main",
    ),
    "mariadb": (
        "https://mariadb.org/mariadb_release_signing_key.asc",
        "https://deb.mariadb.org/11.8/debian trixie main",
    ),
    "neo4j": (
        "https://debian.neo4j.com/neotechnology.gpg.key",
        "https://debian.neo4j.com stable latest",
    ),
    "opensearch": (
        "https://artifacts.opensearch.org/publickeys/opensearch-release.pgp",
        "https://artifacts.opensearch.org/releases/bundle/opensearch/3.x/apt stable main",
    ),
    "fluentbit": (
        "https://packages.fluentbit.io/fluentbit.key",
        "https://packages.fluentbit.io/debian/trixie trixie main",
    ),
    "vector": (
        "https://install.datadoghq.com/vector/keys/vector-packages.asc",
        "https://apt.vector.dev/ stable vector-0",
    ),
    "datadog": (
        "https://keys.datadoghq.com/DATADOG_APT_KEY_CURRENT.public",
        "https://apt.datadoghq.com/ stable 7",
    ),
    "falco": (
        "https://falco.org/repo/falcosecurity-packages.asc",
        "https://download.falco.org/packages/deb stable main",
    ),
    "openvox": (
        "https://apt.voxpupuli.org/openvox-keyring.gpg",
        "https://apt.voxpupuli.org debian13 openvox8",
    ),
    "smallstep": (
        "https://packages.smallstep.com/keys/apt/repo-signing-key.gpg",
        "https://packages.smallstep.com/stable/debian debs main",
    ),
    "syncthing": (
        "https://syncthing.net/release-key.gpg",
        "https://apt.syncthing.net/ syncthing stable-v2",
    ),
    "crowdsec": (
        "https://packagecloud.io/crowdsec/crowdsec/gpgkey",
        "https://packagecloud.io/crowdsec/crowdsec/any any main",
    ),
    "microsoft": (
        "https://packages.microsoft.com/keys/microsoft-2025.asc",
        "https://packages.microsoft.com/debian/13/prod trixie main",
    ),
    "nodesource": (
        "https://deb.nodesource.com/gpgkey/nodesource.gpg.key",
        "https://deb.nodesource.com/node_24.x nodistro main",
    ),
    "google": (
        "https://packages.cloud.google.com/apt/doc/apt-key.gpg",
        "https://packages.cloud.google.com/apt cloud-sdk main",
    ),
    "proxmox": (
        "https://enterprise.proxmox.com/debian/proxmox-archive-keyring-trixie.gpg",
        "https://download.proxmox.com/debian/pbs-client trixie main",
    ),
    "caddy": (
        "https://dl.cloudsmith.io/public/caddy/stable/gpg.key",
        "https://dl.cloudsmith.io/public/caddy/stable/deb/debian any-version main",
    ),
    "haproxy": (
        "https://haproxy.debian.net/haproxy-archive-keyring.gpg",
        "https://haproxy.debian.net trixie-backports-3.2 main",
    ),
    "bareos": (
        "https://download.bareos.org/current/Debian_13/Release.key",
        "https://download.bareos.org/current/Debian_13 /",
    ),
    "foreman": (
        "https://deb.theforeman.org/foreman.asc",
        "https://deb.theforeman.org/ bookworm 3.16",
    ),
    "gitlab": (
        "https://packages.gitlab.com/gitlab/gitlab-ce/gpgkey",
        "https://packages.gitlab.com/gitlab/gitlab-ce/debian trixie main",
    ),
    "crio": (
        "https://download.opensuse.org/repositories/isv:/cri-o:/stable:/v1.34/deb/Release.key",
        "https://download.opensuse.org/repositories/isv:/cri-o:/stable:/v1.34/deb/ /",
    ),
    "cloudflarewarp": (
        "https://pkg.cloudflareclient.com/pubkey.gpg",
        "https://pkg.cloudflareclient.com/ trixie main",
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


# The same for Fedora: name of the repository, its address.
FEDORA_REPOSITORIES = {
    "docker": "https://download.docker.com/linux/fedora/$releasever/$basearch/stable",
    "hashicorp": "https://rpm.releases.hashicorp.com/fedora/$releasever/$basearch/stable",
    "kubernetes": "https://pkgs.k8s.io/core:/stable:/v1.34/rpm/",
    "grafana": "https://rpm.grafana.com",
    "elastic": "https://artifacts.elastic.co/packages/9.x/yum",
    "influxdata": "https://repos.influxdata.com/stable/$basearch/main",
    "jenkins": "https://pkg.jenkins.io/rpm-stable/",
    "mongodb": "https://repo.mongodb.org/yum/redhat/9/mongodb-org/8.0/$basearch/",
    "gitlab-runner": "https://packages.gitlab.com/runner/gitlab-runner/fedora/43/$basearch",
    "pgdg": "https://download.postgresql.org/pub/repos/yum/18/fedora/fedora-$releasever-$basearch",
    "clickhouse": "https://packages.clickhouse.com/rpm/stable/",
    "crowdsec": "https://packagecloud.io/crowdsec/crowdsec/fedora/43/$basearch",
    "wazuh": "https://packages.wazuh.com/4.x/yum/",
    "tailscale": "https://pkgs.tailscale.com/stable/fedora/$basearch",
    "netbird": "https://pkgs.netbird.io/yum/",
    "zerotier": "https://download.zerotier.com/redhat/fc/43",
    "cloudflared": "https://pkg.cloudflare.com/cloudflared/rpm",
    "zabbix": "https://repo.zabbix.com/zabbix/7.0/rhel/9/$basearch/",
    "microsoft": "https://packages.microsoft.com/fedora/43/prod/",
}

DOCKERFILE_FEDORA = """\
FROM fedora:43
COPY ca.crt /etc/pki/ca-trust/source/anchors/survey.crt
RUN update-ca-trust \\
    && dnf install -y systemd dbus-broker python3 eatmydata procps-ng iproute iptables-nft \\
      nftables kmod cronie logrotate sudo less nano openssl policycoreutils findutils selinux-policy-targeted \\
    && dnf clean all && rm -f /etc/machine-id \\
    && systemctl mask systemd-udevd systemd-resolved getty.target console-getty \\
      systemd-networkd systemd-networkd-wait-online dnf-makecache.timer
CMD ["/sbin/init"]
"""
DOCKERFILES = {"debian": DOCKERFILE, "fedora": DOCKERFILE_FEDORA}


def image(distro: str) -> str:
    return f"plumeau-survey-services-{distro}"


def services(distro: str) -> dict[str, dict[str, Any]]:
    debian = tomllib.loads(SERVICES.read_text())
    if distro == "debian":
        return debian
    found = {}
    for name, service in tomllib.loads(SERVICES_FEDORA.read_text()).items():
        # what is typed is the same, unless the Fedora list says otherwise
        same = {k: debian[name][k] for k in ("group", "use") if name in debian}
        found[name] = same | service
    return found


def cmd_run(args: argparse.Namespace) -> None:
    catalogue = services(args.distro)
    results = RESULTS[args.distro]
    names = args.services or list(catalogue)
    results.mkdir(parents=True, exist_ok=True)
    if args.skip_done:
        names = [n for n in names if not (results / f"{n}.json").exists()]
    if not args.keep_image:
        build(image(args.distro), DOCKERFILES[args.distro], args)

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
                image(args.distro),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        inside = ["python3", "/survey/survey_services.py", "inside", name]
        inside += ["--distro", args.distro]
        try:
            done = subprocess.run(
                ["docker", "exec", container, *inside],
                check=False,
                capture_output=True,
                text=True,
                timeout=TIMEOUT,
            )
            error = done.stderr[-3000:] if done.returncode else ""
            if not error and not done.stdout:
                error = "no result: the container stopped"
        except subprocess.TimeoutExpired:
            error = f"not finished after {TIMEOUT} s"
        subprocess.run(
            ["docker", "rm", "-fv", container], check=False, capture_output=True
        )
        if error:
            (results / f"{name}.failed").write_text(error)
            return f"   FAILED:\n{error}"
        (results / f"{name}.failed").unlink(missing_ok=True)
        (results / f"{name}.json").write_text(done.stdout)
        data = json.loads(done.stdout)
        return (
            f"   {data['units']} {[c['exit_code'] for c in data['commands']]}\n"
            f"   removed: {[i['path'] for i in data['after_remove']]}\n"
            f"   purged: {[i['path'] for i in data['after_purge']]}\n"
            f"   changed: {list(data['changed'])} live: {data['live']}"
        )

    in_parallel(names, args.jobs, work)


# ------------------------------------------- inside the container only ----


def must(command: str) -> None:
    code, output = shell(command)
    if code:
        sys.exit(f"{command} failed:\n{output[-2500:]}")


def packages_now(distro: str) -> set[str]:
    if distro == "debian":
        return debian_packages()
    return set(shell("rpm -qa --qf '%{NAME}\\n'")[1].split())


def add_repository(distro: str, name: str) -> None:
    if distro == "fedora":
        Path(f"/etc/yum.repos.d/{name}.repo").write_text(
            f"[{name}]\nname={name}\nbaseurl={FEDORA_REPOSITORIES[name]}\ngpgcheck=0\n"
        )
        return
    key, address = REPOSITORIES[name]
    must(
        f"curl -fsSL '{key}' -o /tmp/key && (gpg --dearmor < /tmp/key "
        f"> /etc/apt/keyrings/{name}.gpg 2>/dev/null "
        f"|| cp /tmp/key /etc/apt/keyrings/{name}.gpg) && echo 'deb "
        f"[signed-by=/etc/apt/keyrings/{name}.gpg] {address}' "
        f"> /etc/apt/sources.list.d/{name}.list"
    )


def cmd_inside(args: argparse.Namespace) -> None:
    distro = args.distro
    service = services(distro)[args.service]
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
    os.environ.update(x.split("=", 1) for x in service.get("env", "").split())
    if "repository" in service:
        add_repository(distro, service["repository"])
    if distro == "debian":
        must("rm -rf /root/.gnupg && apt-get update -q")
        install = f"eatmydata apt-get install -y -q {names}"
        remove = f"eatmydata apt-get remove -y -q --autoremove {names}"
        purge = f"eatmydata apt-get purge -y -q --autoremove {names} '~c'"
    else:
        must("dnf makecache -q")
        install = f"eatmydata dnf install -y -q {names}"
        remove = f"eatmydata dnf remove -y -q --setopt=protected_packages= {names}"
        purge = ""
    before, users_before = everything(), users()
    content_before, memory_before = texts(before), in_memory()
    packages_before = packages_now(distro)

    code, output = shell(service.get("install", install))
    if "repair" in service:
        must(service["repair"])
        if distro == "debian":
            code, output = shell("dpkg --configure -a")
    if code:
        sys.exit(f"the installation failed:\n{output[-2500:]}")
    came_with = packages_now(distro) - packages_before
    for unit in units:
        shell(
            f"systemctl daemon-reload; systemctl reset-failed; systemctl start {unit}",
            120,
        )
    time.sleep(5)
    commands = []
    for line in service["use"]:
        code, output = shell(line, service.get("seconds", 120))
        end = [text[-300:] for text in output.splitlines()[-3:]]
        commands.append({"command": line, "exit_code": code, "output_end": end})
    states = {
        unit: shell(f"systemctl is-active {unit}")[1].strip()
        if shell(f"systemctl cat {unit}")[0] == 0
        else "no such unit"
        for unit in units
    }
    logs = {
        unit: shell(f"journalctl -u {unit} -n 8 -o cat")[1].splitlines()
        for unit, state in states.items()
        if state != "active"
    }

    must(service.get("remove", remove))
    after_remove = left(before, distro)
    purge = service.get("purge", "" if "remove" in service else purge)
    if purge:
        must(purge)
    after = left(before, distro) if purge else after_remove
    now = texts(set(content_before))
    json.dump(
        {
            "service": args.service,
            "packages": names,
            "repository": service.get("repository", distro),
            "units": states,
            "logs": logs,
            "commands": commands,
            "repair": service.get("repair", ""),
            "installed_with": sorted(came_with - set(names.split())),
            "after_remove": after_remove,
            "after_purge": after,
            # files that were there before the service, and that it changed
            "changed": {
                path: changes(content_before[path], now.get(path, b""))
                for path in sorted(content_before)
                # under /usr: a newer version of a package, or its removal
                if now.get(path) != content_before[path]
                and not path.startswith("/usr/")
            },
            "live": sorted(in_memory() - memory_before),
            # not removed with it: the tables of leftovers do not count them
            "still_installed": sorted(packages_now(distro) - packages_before),
            "users": sorted(users() - users_before),
        },
        sys.stdout,
        indent=1,
    )


# -------------------------------------------------------------- report ----


def leaves(item: dict[str, Any]) -> list[str]:
    """The files of a leftover, without the folders above them (first 40)."""
    inside = item["contents"]
    return [p for p in inside if not any(q.startswith(p + "/") for q in inside)]


def shown(data: dict[str, Any], key: str) -> list[dict[str, Any]]:
    """The leftovers that say something about the service itself."""
    typed = " ".join(
        [data.get("repair", ""), *(c["command"] for c in data["commands"])]
    )
    found = []
    for item in data[key]:
        path = item["path"]
        if BOOKKEEPING.match(path):
            continue
        # empty folders shared by many packages, that this small system lacked
        if path.startswith("/usr/") and not item["size"]:
            continue
        # written by the commands of the list, as an administrator would do
        if path.startswith("/srv") or all(p in typed for p in leaves(item) or [path]):
            continue
        # /etc/chrony, when chrony came with the service and was not removed
        if set(re.split(r"[/.]", path)) & set(data["still_installed"]):
            continue
        kept = [
            files for name, files in MAIL.items() if name in data["still_installed"]
        ]
        if any(files.match(path) for files in kept):
            continue
        found.append(item)
    return found


def result(name: str, distro: str) -> dict[str, Any]:
    file = RESULTS[distro] / f"{name}.json"
    data: dict[str, Any] = json.loads(file.read_text()) if file.exists() else {}
    return data


def cmd_report(args: argparse.Namespace) -> None:
    debian = args.distro == "debian"
    groups: dict[str, list[str]] = {}
    catalogue = services(args.distro)
    for name, service in catalogue.items():
        groups.setdefault(service["group"], []).append(name)
    for group, names in groups.items():
        print(f"\n## {group}\n")
        if debian:
            print(
                "| Service | From | Ran | Left after `remove`, not seen by plumeau "
                "| Still there after `purge` | Users left |\n|---|---|---|---|---|---|"
            )
        else:
            print(
                "| Service | From | Ran | Left after `dnf remove` | Users left |\n"
                "|---|---|---|---|---|"
            )
        for name in names:
            source = catalogue[name].get("repository", args.distro.capitalize())
            data = result(name, args.distro)
            if not data:
                print(f"| {name} | {source} | not measured |{' |' * (2 + debian)}")
                continue
            states = set(data["units"].values()) - {"no such unit"}
            ran = "" if not states else "yes" if states == {"active"} else "no"
            columns = [name, source, ran]
            for key in ("after_remove", "after_purge") if debian else ("after_purge",):
                columns.append(
                    cell(
                        [
                            f"`{item['path']}` ({human(item['size'])})"
                            for item in shown(data, key)
                            if key == "after_purge" or not item["seen_by_plumeau"]
                        ]
                    )
                )
            columns.append(cell([f"`{user}`" for user in data["users"]]))
            print(f"| {' | '.join(columns)} |")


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
    inside = sub.add_parser("inside")
    inside.add_argument("service")
    for command in (run, inside, sub.add_parser("report")):
        command.add_argument("--distro", choices=list(RESULTS), default="debian")
    args = parser.parse_args()
    globals()[f"cmd_{args.action}"](args)


if __name__ == "__main__":
    main()
