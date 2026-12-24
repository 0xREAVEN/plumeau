#!/bin/bash
# Runs inside a fresh debian:13 container, started by system_packages.py.
# Installs one package, removes it (what most people do: "apt remove"), then
# purges what is left in the "rc" state, and records the system folders after
# each step. Result: /out/<package>.json
#
# The container has no systemd, and Debian's image forbids starting services
# (policy-rc.d), so daemons are installed but never run: what a running
# service writes (logs, databases) is only seen when the install script
# itself creates it.
set -u
pkg=$1
export DEBIAN_FRONTEND=noninteractive

# List every path under the system folders, without the package manager's
# own bookkeeping, which changes with every install.
snapshot() {
    find /etc /var /srv /opt /usr/local /root /home -xdev \
        \( -path /var/lib/apt -o -path /var/lib/dpkg -o -path /var/cache/apt \
        -o -path /var/cache/debconf -o -path /var/log/apt -o -path /var/lib/ucf/cache \) -prune \
        -o -print 2>/dev/null |
        grep -v -E '^/var/log/(dpkg|alternatives)\.log$|^/etc/ld\.so\.cache$' |
        sort >"$1"
}

apt-get update -qq >/dev/null
snapshot /tmp/before
cp /etc/passwd /tmp/passwd0
if ! apt-get install -y -qq --no-install-recommends "$pkg" >/tmp/install.log 2>&1; then
    printf '{"package": "%s", "error": "install failed"}\n' "$pkg" >"/out/$pkg.json"
    exit 0
fi
snapshot /tmp/installed

apt-get remove -y -qq --autoremove "$pkg" >/tmp/remove.log 2>&1
# Packages removed but not purged ("rc"): dpkg still knows their conffiles,
# and keeps their postrm script so that a later purge can run it.
dpkg-query -W -f='${db:Status-Abbrev} ${Package}\n' | awk '$1 == "rc" {print $2}' >/tmp/rc
: >/tmp/conffiles
mkdir -p /tmp/postrm
while read -r rc; do
    dpkg-query -W -f='${Conffiles}\n' "$rc" | awk 'NF {print $1}' >>/tmp/conffiles
    for script in "/var/lib/dpkg/info/$rc.postrm" "/var/lib/dpkg/info/$rc:amd64.postrm"; do
        if [ -f "$script" ]; then cp "$script" "/tmp/postrm/$rc"; fi
    done
done </tmp/rc
snapshot /tmp/removed
cp /etc/passwd /tmp/passwd1

if [ -s /tmp/rc ]; then
    xargs apt-get purge -y -qq </tmp/rc >/tmp/purge.log 2>&1
fi
snapshot /tmp/purged
cp /etc/passwd /tmp/passwd2

python3 - "$pkg" <<'EOF'
import json, os, sys

def lines(path):
    return set(open(path).read().split("\n")) - {""}

def users(path):
    return {line.split(":")[0] for line in open(path) if line.strip()}

def highest(paths):
    # keep only the top of each new tree: /var/log/nginx, not its files
    kept = []
    for path in sorted(paths):
        if not (kept and path.startswith(kept[-1] + "/")):
            kept.append(path)
    return kept

before = lines("/tmp/before")
conffiles = lines("/tmp/conffiles")
removed = lines("/tmp/removed") - before
not_conffile = {
    p for p in removed
    if p not in conffiles and not any(c.startswith(p + "/") for c in conffiles)
}
pkg = sys.argv[1]
json.dump({
    "package": pkg,
    "rc_packages": sorted(lines("/tmp/rc")),
    "new_paths_after_install": len(lines("/tmp/installed") - before),
    "left_after_remove": highest(removed),
    "left_after_remove_not_conffile": highest(not_conffile),
    "left_after_purge": highest(lines("/tmp/purged") - before),
    "users_left_after_remove": sorted(users("/tmp/passwd1") - users("/tmp/passwd0")),
    "users_left_after_purge": sorted(users("/tmp/passwd2") - users("/tmp/passwd0")),
    "postrm": {name: open("/tmp/postrm/" + name).read() for name in os.listdir("/tmp/postrm")},
}, open(f"/out/{pkg}.json", "w"), indent=1)
EOF
