#!/usr/bin/env python3
"""What Debian "system" packages (servers, daemons) leave after removal.

    system_packages.py run [PKG...]   measure (default: the PACKAGES list)
    system_packages.py report         Markdown table from the results

The leftover survey launched desktop apps and looked at the home folder.
Services write elsewhere: /etc, /var/lib, /var/log, system users. For each
package, in a fresh debian:13 container (system_inside.sh):
  1. install it;
  2. remove it with "apt remove --autoremove", the usual command, which
     keeps the configuration ("rc" state, what plumeau's deb plugin finds);
  3. purge what is left, which also runs each package's postrm script.
What is new after step 2 is what plumeau could be asked to clean; what is
still there after step 3 is left even by Debian's own clean-up.

Behind a TLS-intercepting proxy, put its certificate in out/proxy.crt.
"""

import argparse
import json
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "out" / "system"
IMAGE = "plumeau-cross-check-debian"

# Servers and daemons people install on Debian, picked by hand: web, data
# bases, mail, file sharing, network, monitoring, containers, security.
PACKAGES = [
    "nginx",
    "apache2",
    "lighttpd",
    "mariadb-server",
    "postgresql",
    "redis-server",
    "memcached",
    "mosquitto",
    "rabbitmq-server",
    "cups",
    "samba",
    "nfs-kernel-server",
    "openssh-server",
    "vsftpd",
    "proftpd-core",
    "postfix",
    "exim4-daemon-light",
    "dovecot-imapd",
    "bind9",
    "dnsmasq",
    "unbound",
    "chrony",
    "ntpsec",
    "fail2ban",
    "ufw",
    "firewalld",
    "docker.io",
    "podman",
    "containerd",
    "libvirt-daemon-system",
    "lxc",
    "incus",
    "snapd",
    "flatpak",
    "avahi-daemon",
    "tor",
    "squid",
    "haproxy",
    "varnish",
    "openvpn",
    "strongswan",
    "wireguard-tools",
    "slapd",
    "sssd",
    "auditd",
    "apparmor",
    "unattended-upgrades",
    "smartmontools",
    "lm-sensors",
    "tlp",
    "fwupd",
    "zram-tools",
    "collectd",
    "munin",
    "icinga2",
    "zabbix-agent",
    "prometheus",
    "prometheus-node-exporter",
    "nut-server",
    "cockpit",
    "php-fpm",
    "tomcat10",
    "jetty12",
    "nodejs",
]

DOCKERFILE = """\
FROM debian:13
COPY proxy.crt /usr/local/share/ca-certificates/proxy.crt
RUN update-ca-certificates 2>/dev/null || true; \\
    apt-get update && apt-get install -y --no-install-recommends python3 \\
    && rm -rf /var/lib/apt/lists/*
"""


def build_image() -> None:
    context = HERE / "out" / "image"
    context.mkdir(parents=True, exist_ok=True)
    (context / "Dockerfile").write_text(DOCKERFILE)
    proxy = HERE / "out" / "proxy.crt"
    # The Dockerfile copies a certificate: an empty file when there is none.
    if proxy.exists():
        shutil.copy(proxy, context / "proxy.crt")
    else:
        (context / "proxy.crt").write_text("")
    subprocess.run(["docker", "build", "-q", "-t", IMAGE, str(context)], check=True)


def measure(package: str) -> str:
    subprocess.run(
        [
            "docker", "run", "--rm",
            "-v", f"{HERE}:/w:ro",
            "-v", f"{RESULTS}:/out",
            IMAGE, "bash", "/w/system_inside.sh", package,
        ],
        capture_output=True,
        check=False,  # a failed install is recorded in its result file
    )  # fmt: skip
    return package


def cmd_run(args: argparse.Namespace) -> None:
    RESULTS.mkdir(parents=True, exist_ok=True)
    build_image()
    with ThreadPoolExecutor(args.jobs) as pool:
        for done in pool.map(measure, args.packages or PACKAGES):
            print("done", done, flush=True)


def cell(paths: list[str]) -> str:
    return "<br>".join(f"`{p}`" for p in paths) or "none"


def cmd_report(args: argparse.Namespace) -> None:
    print(
        "| Package | Left after `apt remove`, not a conffile | Left after purge | System users left after purge |"
    )
    print("|---|---|---|---|")
    for file in sorted(RESULTS.glob("*.json")):
        result = json.loads(file.read_text())
        if "error" in result:
            print(f"| {result['package']} | {result['error']} | | |")
            continue
        print(
            f"| {result['package']} | {cell(result['left_after_remove_not_conffile'])} "
            f"| {cell(result['left_after_purge'])} | {', '.join(result['users_left_after_purge']) or 'none'} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    commands = parser.add_subparsers(required=True)
    run = commands.add_parser("run")
    run.add_argument("packages", nargs="*")
    run.add_argument("--jobs", type=int, default=4)
    run.set_defaults(run=cmd_run)
    commands.add_parser("report").set_defaults(run=cmd_report)
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
