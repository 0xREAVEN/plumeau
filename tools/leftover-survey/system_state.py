"""What a machine holds, and what a program added to it or changed.

Used by survey_services.py and survey_devops.py, inside a container that is
thrown away afterwards: files of the whole system (survey_native.py looks at a
few folders only), and what stays in memory until the next restart.
"""

import difflib
import grp
import os
import pwd
import re
import subprocess
from pathlib import Path
from typing import Any

from survey_commands import debian_config_files, topmost
from survey_native import SYSTEM_NOISE

# Not shown in the tables: links that start services, records of dpkg's helpers,
# and what the libraries installed with a service leave
BOOKKEEPING = re.compile(
    r"/etc/rc.\.d/|/etc/systemd/(system|user)/.*(\.wants|\.requires|\.service)(/|$)"
    r"|/etc/(alternatives|apparmor\.d|apparmor|runit|fonts|perl|xml|sgml|hosts\.)"
    r"|/var/lib/(ucf|libuuid)|/usr/local/share/fonts"
    r"|/var/lib/selinux/.*/modules|/usr/share/selinux|/usr/libexec/initscripts"
    r"|/usr/lib/fontconfig|/usr/(local/)?share/(mime|icons|applications|fish)"
    r"|/etc/(dconf|debuginfod)"
)

OWNED = {  # lists the files of every installed package
    "debian": "dpkg-query -W -f '${db:Status-Status} ${binary:Package}\\n' "
    "| sed -n 's/^installed //p' | xargs dpkg -L",
    "fedora": "rpm -qal",
    "arch": "pacman -Qlq",
}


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


# Folders that are not files on a disk, the survey itself, and the records of
# systemd and of the package managers, written whatever is installed.
ELSEWHERE = (
    *("/proc", "/sys", "/dev", "/run", "/tmp", "/survey"),
    *("/var/lib/systemd", "/var/log/journal", "/var/lib/private/systemd"),
    *("/var/lib/rpm", "/usr/lib/sysimage", "/var/cache/dnf"),
    *("/var/log/wtmp.db", "/var/lib/wtmpdb", "/root/.gnupg", "/etc/resolv.conf"),
    *SYSTEM_NOISE,
)
# Rebuilt at each installation, or a copy of another one: no news in them.
REBUILT = re.compile(
    r"/etc/(ld\.so\.cache|mtab|.*-)$|/etc/(passwd|group|shadow|gshadow|subuid|subgid)$"
    r"|/var/log/|/usr/share/(mime|icons|applications|info|glib-2.0)/|.*\.pyc$"
    r"|/usr/lib(64)?/(locale|gdk-pixbuf|gio)|/usr/lib/udev/hwdb.bin|/etc/udev/hwdb.bin"
)


def noise(path: str) -> bool:
    if path.startswith(("/var/tmp/systemd-private", "/var/log/dnf5.log")):
        return True
    return any(path == top or path.startswith(top + "/") for top in ELSEWHERE)


def everything() -> set[str]:
    """Every file and folder of the system, root's home included."""
    found: set[str] = set()
    for root, dirs, files in os.walk("/"):
        dirs[:] = [d for d in dirs if not noise(os.path.join(root, d))]
        found.update(os.path.join(root, name) for name in dirs + files)
    return {path for path in found if not noise(path)}


def texts(paths: set[str]) -> dict[str, bytes]:
    """The small files, to see which ones a service changed."""
    found = {}
    for path in paths:
        if REBUILT.match(path) or os.path.islink(path) or not os.path.isfile(path):
            continue
        if os.path.getsize(path) < 1_000_000:
            found[path] = Path(path).read_bytes()
    return found


def changes(old: bytes, new: bytes) -> list[str]:
    """The lines added (+) and removed (-), the first ones."""
    if b"\0" in old + new:
        return ["(not a text file)"]
    before, after = (x.decode(errors="replace").splitlines() for x in (old, new))
    lines = difflib.unified_diff(before, after, n=0, lineterm="")
    return [x[:200] for x in lines if not x.startswith(("---", "+++", "@@"))][:15]


def in_memory() -> set[str]:
    """What stays until the next restart, without being a file."""
    found = set()
    for command, label in (
        ("ps -eo comm= --ppid 2 -p 2 --deselect", "process"),
        ("ip -br link | cut -d' ' -f1 | cut -d@ -f1", "network interface"),
        ("nft list tables", "firewall"),
        ("cut -d' ' -f2 /proc/mounts", "mount"),
    ):
        _, output = shell(command)
        found |= {f"{label} {line.strip()}" for line in output.splitlines()}
    # those of this script, and those that systemd starts and stops by itself
    own = re.compile(
        r"process (ps|sh|python3|\(.*|systemd.*|agetty|dbus.*|sleep|sd-.*)$"
        r"|network interface veth|mount /(proc|sys|dev)"
    )
    return {x for x in found if not own.match(x)}


def owned(distro: str) -> set[str]:
    """The files of the installed packages."""
    _, listing = shell(OWNED[distro])
    folders: dict[str, str] = {}  # /lib is a link to /usr/lib: use one name
    found = set()
    for line in listing.splitlines():
        folder, _, name = line.rstrip("/").rpartition("/")
        real = folders.setdefault(folder, os.path.realpath(folder or "/"))
        found.add(os.path.join(real, name))
    return found


def seen_by_plumeau(distro: str, paths: set[str]) -> set[str]:
    """What the deb or the rpm plugin finds, and the folders above."""
    if distro == "debian":
        config = debian_config_files()
    else:
        config = {  # on Arch there is no plugin, and no such file
            p
            for p in paths
            if p.startswith("/etc/") and p.endswith((".rpmsave", ".rpmnew"))
        }
    return config | {str(folder) for path in config for folder in Path(path).parents}


def owner(path: str) -> str:
    """The user and group of a file: a number when the account is gone."""
    info = os.lstat(path)
    try:
        user = pwd.getpwuid(info.st_uid).pw_name
    except KeyError:
        user = str(info.st_uid)
    try:
        return f"{user}:{grp.getgrgid(info.st_gid).gr_name}"
    except KeyError:
        return f"{user}:{info.st_gid}"


def size(path: str) -> int:
    _, output = shell(f"du -sb '{path}' 2>/dev/null")
    return int(output.split()[0]) if output else 0


def left(before: set[str], distro: str) -> list[dict[str, Any]]:
    """What is new, without the files of the packages still there."""
    now = everything() - before - owned(distro)
    config = seen_by_plumeau(distro, now)
    return [
        {
            "path": path,
            "size": size(path),
            "files": sum(p.startswith(path + "/") for p in now) or 1,
            "owner": owner(path),
            # every file of it is a configuration file listed by its package
            "seen_by_plumeau": all(
                p in config for p in now if p == path or p.startswith(path + "/")
            ),
            "contents": sorted(p for p in now if p.startswith(path + "/"))[:40],
        }
        for path in topmost(now)
    ]
