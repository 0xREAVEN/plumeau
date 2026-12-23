#!/usr/bin/env python3
"""List what a brand new system puts in the home folder, before any app.

survey.py and survey_native.py measure what one app adds. This script
measures the other side: what the distribution and its desktop create by
themselves when a new user logs in for the first time. plumeau must never
offer those files. Here: the rpm family (Bazzite, Fedora, openSUSE).

    base_files_rpm.py run SYSTEM [SYSTEM...]    measure (names: see SYSTEMS)
    base_files_rpm.py report                    Markdown table
    base_files_rpm.py list                      data/base-files-rpm.txt
    base_files_rpm.py cleanup SYSTEM            remove the image of a system

For each system, in a container that starts the real systemd:
  1. create a user, as an installer does ("new-user": copy of /etc/skel);
  2. open a real GNOME or Plasma session for 90 seconds, drawn on a virtual
     screen, then list the home folder ("first-session");
  3. log out, open a second session, log out ("second-session"): some files
     are written only when a session ends, or the next time.

The containers are privileged, because systemd and logind need it: run this
on a throwaway machine. They have no network: a new system without Wi-Fi.
"""

import argparse
import json
import os
import re
import subprocess
import time
from pathlib import Path
from typing import Any, NamedTuple

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "results-base-rpm"
SESSION_SECONDS = 90
USER = "alice"


class System(NamedTuple):
    desktop: str  # "gnome" or "kde"
    image: str
    # Packages to add to the image, for systems that do not publish an image
    # with the desktop. Bazzite, Silverblue and Kinoite do: it is the very
    # image they install.
    setup: str = ""


# "tsflags=nodocs" is a setting of the container image only.
# The kernel is left out: a container uses the one of its host.
FEDORA = (
    "sed -i '/tsflags=nodocs/d' /etc/dnf/dnf.conf "
    "&& rm -f /etc/yum.repos.d/fedora-cisco-openh264.repo "
    "&& dnf install -y -q --allowerasing --exclude=kernel --exclude=kernel-core "
    "@{} && dnf clean all"
)
# The container image turns recommended packages off, a real openSUSE installs
# them. 107: installed, but the script of a package failed (no systemd here).
OPENSUSE = (
    "(rpm -e zypp-no-recommends || true) "
    "&& (zypper -n install -l -t pattern base enhanced_base {} || [ $? -eq 107 ]) "
    "&& zypper clean"
)
TUMBLEWEED = "registry.opensuse.org/opensuse/tumbleweed:latest"

SYSTEMS = {
    "bazzite-kde": System("kde", "ghcr.io/ublue-os/bazzite:stable"),
    "bazzite-gnome": System("gnome", "ghcr.io/ublue-os/bazzite-gnome:stable"),
    "fedora-workstation": System(
        "gnome",
        "quay.io/fedora/fedora:45",
        FEDORA.format("workstation-product-environment"),
    ),
    "fedora-kde": System(
        "kde", "quay.io/fedora/fedora:45", FEDORA.format("kde-desktop-environment")
    ),
    "silverblue": System("gnome", "quay.io/fedora-ostree-desktops/silverblue:45"),
    "kinoite": System("kde", "quay.io/fedora-ostree-desktops/kinoite:45"),
    "opensuse-gnome": System("gnome", TUMBLEWEED, OPENSUSE.format("gnome")),
    "opensuse-kde": System("kde", TUMBLEWEED, OPENSUSE.format("kde")),
}

# Start systemd in a cgroup tree of its own. Recent versions refuse to start
# with the older "cgroup v1" that some hosts still give to containers.
INIT = """\
mkdir -p /run/cg && mount -t cgroup2 cgroup2 /run/cg
mkdir -p /run/cg/$HOSTNAME && echo $$ > /run/cg/$HOSTNAME/cgroup.procs
exec unshare -C sh -c 'umount /run/cg; umount -R /sys/fs/cgroup
mount -t cgroup2 cgroup2 /sys/fs/cgroup; exec /sbin/init'
"""

# A container may not raise these limits, and the login would then fail.
# They have nothing to do with files.
PREPARE = f"""\
for file in /etc/security/limits.conf /etc/security/limits.d/*; do
    [ ! -f "$file" ] || : > "$file"
done
useradd -m {USER}
echo {USER}:a-long-Passw0rd-for-tests | chpasswd
"""

# GDM can open a session without a screen: it was made for remote desktops.
# Fedora and openSUSE ship a different command for it.
START_GNOME = f"""\
old=/usr/libexec/gdm-headless-login-session
if [ -x $old ]; then
    systemd-run --quiet --unit=test-session $old --user={USER}
else
    systemd-run --quiet --unit=test-session \\
        /usr/libexec/gdm/gdm-new-session {USER} --headless
fi
"""

# Plasma has no such tool: do what the login screen does (open a PAM session,
# then run the command of its .desktop file), and tell KWin, which draws the
# windows, to use a virtual screen.
START_KDE = f"""\
folder=/run/systemd/user/plasma-kwin_wayland.service.d
mkdir -p $folder
cat > $folder/virtual.conf <<END
[Service]
ExecStart=
ExecStart=/usr/bin/kwin_wayland_wrapper --virtual --width 1280 --height 800 --xwayland
END
for pam in plasmalogin-autologin sddm-autologin login; do
    [ ! -e /etc/pam.d/$pam ] && [ ! -e /usr/lib/pam.d/$pam ] || break
done
command=$(sed -n 's/^Exec=//p' /usr/share/wayland-sessions/plasma*.desktop)
cat > /run/systemd/system/test-session.service <<END
[Service]
User={USER}
PAMName=$pam
WorkingDirectory=~
Environment=XDG_SESSION_TYPE=wayland XDG_SESSION_CLASS=user
Environment=XDG_CURRENT_DESKTOP=KDE XDG_SESSION_DESKTOP=KDE DESKTOP_SESSION=plasma
ExecStart=/bin/bash -l -c "exec $command"
END
systemctl daemon-reload
systemctl start test-session
"""

STOP = f"loginctl terminate-user {USER}; systemctl stop test-session 2>/dev/null; true"

# The part of each desktop that must run, or the measure means nothing.
MAIN_SERVICE = {"gnome": "org.gnome.Shell@", "kde": "plasma-plasmashell.service"}


def docker(*args: str, text: str | None = None) -> str:
    result = subprocess.run(
        ["docker", *args], input=text, stdout=subprocess.PIPE, text=True, check=True
    )
    return result.stdout


def sh(name: str, script: str) -> str:
    """Run a shell script as root in a running container."""
    return docker("exec", "-i", name, "sh", text="umask 022\n" + script)


def build(name: str, system: System) -> str:
    """Return an image that has the desktop, building it when needed."""
    if not system.setup:
        return system.image
    image = f"plumeau-base-{name}:latest"
    certificates = Path(os.environ.get("SSL_CERT_FILE", "/nonexistent"))
    lines = [f"FROM {system.image}"]
    # Behind a proxy that has its own certificate, the container needs it too
    trust = ""
    if certificates.exists():
        trust = (
            "for f in /etc/pki/ca-trust/source/anchors /etc/pki/trust/anchors; do "
            "[ ! -d $f ] || cp /certificates $f/proxy.pem; done; "
            "(update-ca-trust || update-ca-certificates); "
        )
    mount = "--mount=type=secret,id=certificates,target=/certificates "
    lines.append(f"RUN {mount}{trust}{system.setup}")
    options = ["--network", "host", "-t", image]
    if trust:
        options += ["--secret", f"id=certificates,src={certificates}"]
    for variable in ("HTTPS_PROXY", "https_proxy"):
        if variable in os.environ:
            options += ["--build-arg", variable]
    docker("build", "-q", *options, "-", text="\n".join(lines) + "\n")
    return image


def listing(name: str) -> dict[str, int]:
    """Every path in the home folder, folders with a final "/", and its size."""
    # %y: d for a folder; %s: size; %P: path from the home folder
    raw = sh(name, f"cd ~{USER} && find . -mindepth 1 -printf '%y %s %P\\0'")
    paths = {}
    for entry in raw.split("\0")[:-1]:
        kind, size, path = entry.split(" ", 2)
        paths[path + "/" * (kind == "d")] = 0 if kind == "d" else int(size)
    return dict(sorted(paths.items()))


def wait_for_boot(name: str) -> None:
    # "degraded" is expected: a container has no hardware to set up
    for _ in range(60):
        time.sleep(2)
        state = sh(name, "systemctl is-system-running 2>/dev/null; true").strip()
        if state in ("running", "degraded"):
            return
    raise SystemExit(f"{name}: systemd did not finish starting ({state})")


def session(name: str, system: System) -> None:
    """Open a session, check that the desktop runs, leave it some time."""
    sh(name, START_GNOME if system.desktop == "gnome" else START_KDE)
    time.sleep(SESSION_SECONDS)
    units = sh(
        name,
        f"systemctl --user --machine={USER}@.host list-units --plain --no-legend "
        "--state=running",
    )
    if MAIN_SERVICE[system.desktop] not in units:
        raise SystemExit(f"{name}: the desktop is not running\n{units}")


def measure(name: str) -> None:
    system = SYSTEMS[name]
    image = build(name, system)
    container = f"plumeau-base-{name}"
    docker(
        *("run", "-d", "--name", container, "--hostname", name),
        *("--privileged", "--cgroupns=host", "--network", "none"),
        *("--tmpfs", "/run", "--tmpfs", "/tmp"),
        *("--entrypoint", "sh", image, "-c", INIT),
    )
    try:
        wait_for_boot(container)
        sh(container, PREPARE)
        phases = {"new-user": listing(container)}
        for phase in ("first-session", "second-session"):
            session(container, system)
            phases[phase] = listing(container)
            sh(container, STOP)
            time.sleep(10)
        phases["logged-out"] = listing(container)
        result = {
            "system": name,
            "desktop": system.desktop,
            "image": image,
            "os_release": sh(container, "cat /etc/os-release"),
            "packages": sh(container, "rpm -qa | sort").splitlines(),
            "phases": phases,
        }
    finally:
        docker("rm", "-f", container)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.json").write_text(json.dumps(result, indent=1) + "\n")
    print(f"{name}: {len(phases['logged-out'])} paths")


# Folders that hold one entry per app: what matters is the entry inside
PARENTS = {
    ".cache",
    ".config",
    ".config/autostart",
    ".local",
    ".local/share",
    ".local/state",
    ".var",
    ".var/app",
}


def places(paths: dict[str, int]) -> set[str]:
    """Reduce a listing to places: ~/.config/dconf, not each file in it."""
    found = set()
    for path in paths:
        parts = path.rstrip("/").split("/")
        depth = 1
        while depth < len(parts) and "/".join(parts[:depth]) in PARENTS:
            depth += 1
        place = "/".join(parts[:depth])
        if place not in PARENTS:
            found.add("~/" + place)
    return found


# Apps that come with a system but can be uninstalled: their files are then
# real leftovers. ~/.var/app is the job of the Flatpak plugin.
APPS = re.compile(
    r"discover|plasma-welcome|opensuse-welcome|gnome-software|gsconnect|kdeconnect"
    r"|/glow$|/mozc$|/mozilla$|ibus-typing-booster|nautilus-python|Ptyxis"
    r"|[Ss]team|xwaylandvideobridge|kalendarac|akonadi_snooze|/abrt$|/autostart/|/\.var/app/"
)
# Names that hold the identity of the machine or of the session
VARIABLE = re.compile(r"/(event-sound-cache|ksycoca)")

LIST_HEADER = """\
# What a new system of the rpm family (Bazzite, Fedora, openSUSE) creates in
# the home folder by itself, before any app: never one app's leftover. See
# ../BASE-FILES-RPM.md. Written by `base_files_rpm.py list`."""


def read_results() -> list[dict[str, Any]]:
    return [json.loads(file.read_text()) for file in sorted(OUT.glob("*.json"))]


def cmd_list() -> None:
    found = set().union(
        *(places(paths) for r in read_results() for paths in r["phases"].values())
    )
    print(LIST_HEADER)
    for place in sorted(found):
        if not APPS.search(place) and not VARIABLE.search(place):
            print(place)


def cmd_report() -> None:
    results = read_results()
    new = {r["system"]: places(r["phases"]["new-user"]) for r in results}
    # Every phase counts: a file may be there only while the session runs
    seen = {
        r["system"]: set().union(*(places(p) for p in r["phases"].values()))
        for r in results
    }
    print("| Place | " + " | ".join(seen) + " |")
    print("|---|" + "---|" * len(seen))
    for place in sorted(set().union(*seen.values()), key=str.lower):
        cells = [
            "new user" if place in new[s] else "session" if place in seen[s] else ""
            for s in seen
        ]
        print(f"| `{place}` | " + " | ".join(cells) + " |")


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("run", "cleanup"):
        sub = commands.add_parser(command)
        sub.add_argument("systems", nargs="+", choices=SYSTEMS, metavar="SYSTEM")
    commands.add_parser("report")
    commands.add_parser("list")
    args = parser.parse_args()
    if args.command == "report":
        cmd_report()
        return
    if args.command == "list":
        cmd_list()
        return
    for name in args.systems:
        if args.command == "run":
            measure(name)
        else:
            system = SYSTEMS[name]
            image = f"plumeau-base-{name}:latest" if system.setup else system.image
            docker("rmi", image)


if __name__ == "__main__":
    main()
