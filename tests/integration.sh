#!/bin/bash
# Integration test with the real dpkg: remove a real package, then check
# that plumeau finds its configuration file, backs it up and deletes it.
#
# It changes the system it runs on, so it refuses to run outside a
# container. The CI runs it; to run it yourself, from the repository:
#
#   docker run --rm -v "$PWD:/src" -w /src debian:13 sh -c '
#     apt-get update && apt-get install -y python3-venv &&
#     python3 -m venv /venv && /venv/bin/pip install . &&
#     tests/integration.sh /venv/bin/plumeau /venv/bin/python -I -m plumeau.system'
#
# Arguments: the plumeau command, then the command that removes system
# files as root (the one "plumeau clean" gives to pkexec).
set -euo pipefail

PLUMEAU="${1:?usage: integration.sh <plumeau command> <root helper command...>}"
shift
[ $# -gt 0 ] || { echo "missing: the root helper command" >&2; exit 1; }
if [ ! -e /.dockerenv ] && [ ! -e /run/.containerenv ]; then
    echo "integration.sh only runs inside a container" >&2
    exit 1
fi

fail() {
    echo "FAIL: $1" >&2
    exit 1
}

# nano ships one configuration file, /etc/nanorc. "remove" keeps it.
export DEBIAN_FRONTEND=noninteractive
apt-get install -y -qq --no-install-recommends nano >/dev/null
apt-get remove -y -qq nano >/dev/null
[ -f /etc/nanorc ] || fail "apt remove did not keep /etc/nanorc"

echo "scan finds the leftover of the removed package"
"$PLUMEAU" scan --json >/tmp/scan.json
grep -q '"path": "/etc/nanorc"' /tmp/scan.json || fail "/etc/nanorc not reported"
grep -q '"origin": "nano"' /tmp/scan.json || fail "origin is not nano"

echo "the root helper refuses a file that is not a leftover"
if "$@" /etc/passwd 2>/dev/null; then
    fail "/etc/passwd was accepted"
fi
[ -f /etc/passwd ] || fail "/etc/passwd was deleted"

echo "the root helper backs up, then deletes"
# An access list: the account "nobody" may read the file.
apt-get install -y -qq --no-install-recommends acl >/dev/null
setfacl --modify user:nobody:r /etc/nanorc
archive="$("$@" /etc/nanorc)"
[ ! -e /etc/nanorc ] || fail "/etc/nanorc is still there"
# Lists are written to a file before grep reads them: with pipefail,
# "cmd | grep -q" fails when grep stops early and cmd gets SIGPIPE, which
# could hide a failure or invent one.
tar -tzf "$archive" >/tmp/list.txt
grep -qx etc/nanorc /tmp/list.txt || fail "/etc/nanorc is not in $archive"
[ "$(stat -c %a "$archive")" = 600 ] || fail "the backup can be read by others"

echo "a new scan no longer reports it"
"$PLUMEAU" scan --json >/tmp/scan.json
grep -q /etc/nanorc /tmp/scan.json && fail "/etc/nanorc still reported"

echo "the backup puts the file back, as plumeau says"
tar -xzf "$archive" -C / --acls --xattrs --xattrs-include='*' --selinux
[ -f /etc/nanorc ] || fail "/etc/nanorc was not restored from $archive"
getfacl --absolute-names /etc/nanorc >/tmp/acl.txt
grep -qx "user:nobody:r--" /tmp/acl.txt || fail "the access list was not restored"
rm /etc/nanorc

echo "reinstalling with --force-confmiss gets the file back, as plumeau says"
apt-get install -y -qq --no-install-recommends \
    -o Dpkg::Options::=--force-confmiss nano >/dev/null
[ -f /etc/nanorc ] || fail "/etc/nanorc not back after reinstalling nano"

echo "the links to a removed file are found, saved, removed and put back"
# cron creates links such as /etc/rc2.d/S01cron to its /etc/init.d/cron.
apt-get install -y -qq --no-install-recommends cron >/dev/null
apt-get remove -y -qq cron >/dev/null
link="$(find /etc/rc2.d -name 'S*cron')"
[ -L "$link" ] || fail "cron left no link in /etc/rc2.d"
"$PLUMEAU" scan --json >/tmp/scan.json
grep -qF "\"path\": \"$link\"" /tmp/scan.json || fail "$link not reported"
archive="$("$@" "$link" /etc/init.d/cron)"
[ ! -L "$link" ] || fail "$link is still there"
tar -xzf "$archive" -C / --acls --xattrs --xattrs-include='*' --selinux
[ -L "$link" ] || fail "$link was not put back"
[ -f /etc/init.d/cron ] || fail "/etc/init.d/cron was not put back"

echo "a conffile whose name is not valid UTF-8 is found, shown and removed"
# A file name is bytes: here 0xff and 0xe9 (latin-1 "é"), and a space.
# Build a tiny package that ships it as a conffile, then remove it.
odd="$(printf '/etc/plumeau-odd/caf\xff ou\xe9.conf')"
tree="$(mktemp -d)"
mkdir -p "$tree/DEBIAN" "$tree/etc/plumeau-odd"
printf x >"$tree$odd"
printf '%s\n' "$odd" >"$tree/DEBIAN/conffiles"
printf 'Package: plumeau-odd\nVersion: 1\nArchitecture: all\nMaintainer: t <t@example.com>\nDescription: test\n' \
    >"$tree/DEBIAN/control"
dpkg-deb --build "$tree" /tmp/plumeau-odd.deb >/dev/null
dpkg --install /tmp/plumeau-odd.deb >/dev/null
dpkg --remove plumeau-odd >/dev/null
"$PLUMEAU" scan >/tmp/scan.txt
grep -qF '/etc/plumeau-odd/caf\xff ou\xe9.conf' /tmp/scan.txt ||
    fail "the odd name is not shown escaped"
"$PLUMEAU" scan --json >/tmp/scan.json
iconv -f UTF-8 -t UTF-8 /tmp/scan.json >/dev/null || fail "the JSON is not valid UTF-8"
"$@" "$odd" >/dev/null
[ ! -e "$odd" ] || fail "the file with an odd name is still there"

echo "a conffile that an installed package now ships as a plain file is kept"
# plumeau-old ships /etc/plumeau-shared.conf as a conffile and is removed;
# plumeau-new then ships the same file, but not as a conffile. dpkg still
# lists it as a conffile of plumeau-old, yet it belongs to plumeau-new.
shared=/etc/plumeau-shared.conf
for name in plumeau-old plumeau-new; do
    tree="$(mktemp -d)"
    mkdir -p "$tree/DEBIAN" "$tree/etc"
    printf '%s\n' "$name" >"$tree$shared"
    printf 'Package: %s\nVersion: 1\nArchitecture: all\nMaintainer: t <t@example.com>\nDescription: test\n' \
        "$name" >"$tree/DEBIAN/control"
    if [ "$name" = plumeau-old ]; then
        printf '%s\n' "$shared" >"$tree/DEBIAN/conffiles"
    fi
    dpkg-deb --build "$tree" "/tmp/$name.deb" >/dev/null
done
dpkg --install /tmp/plumeau-old.deb >/dev/null
dpkg --remove plumeau-old >/dev/null
dpkg --install /tmp/plumeau-new.deb >/dev/null
dpkg-query --show --showformat='${Conffiles}' plumeau-old >/tmp/list.txt
grep -qF " $shared " /tmp/list.txt || fail "dpkg no longer lists $shared for plumeau-old"
"$PLUMEAU" scan --json >/tmp/scan.json
grep -qF "$shared" /tmp/scan.json && fail "$shared of plumeau-new is reported"
if "$@" "$shared" 2>/dev/null; then
    fail "the root helper accepted $shared"
fi
[ -f "$shared" ] || fail "$shared was deleted"

echo "a conffile in a folder only root can open is mentioned, and root finds it"
# Like /etc/sudoers.d: a folder that only root may open (0750).
closed=/etc/plumeau-closed/secret.conf
tree="$(mktemp -d)"
mkdir -p "$tree/DEBIAN" "$tree/etc/plumeau-closed"
chmod 0750 "$tree/etc/plumeau-closed"
printf x >"$tree$closed"
printf '%s\n' "$closed" >"$tree/DEBIAN/conffiles"
printf 'Package: plumeau-closed\nVersion: 1\nArchitecture: all\nMaintainer: t <t@example.com>\nDescription: test\n' \
    >"$tree/DEBIAN/control"
dpkg-deb --root-owner-group --build "$tree" /tmp/plumeau-closed.deb >/dev/null
dpkg --install /tmp/plumeau-closed.deb >/dev/null
dpkg --remove plumeau-closed >/dev/null
# As "nobody", an account without administrator rights, with its own home.
HOME=/tmp setpriv --reuid=65534 --regid=65534 --clear-groups \
    "$PLUMEAU" scan >/tmp/scan.txt 2>/tmp/err.txt
grep -qF "$closed" /tmp/scan.txt && fail "$closed reported without being seen"
grep -qF "could not be checked without administrator rights: 1" /tmp/err.txt ||
    fail "the unchecked file is not mentioned"
grep -qxF "  $closed" /tmp/err.txt || fail "$closed is not listed as unchecked"
# Given with its full path, even if this script was given a relative one.
grep -qF "To check them: sudo $(realpath -s "$PLUMEAU") scan" /tmp/err.txt ||
    fail "the command to check them is not the one of this plumeau"
"$@" --check >/tmp/check.json
grep -qF "\"path\": \"$closed\"" /tmp/check.json || fail "root --check misses $closed"
[ -f "$closed" ] || fail "--check changed something"

echo "a file in a folder that another account can change stays, the others go"
# Like /etc/redis, which Debian gives to the account "redis": as root,
# plumeau refuses to touch it, but still removes the rest.
apt-get remove -y -qq nano >/dev/null
[ -f /etc/nanorc ] || fail "no /etc/nanorc to remove"
chown nobody /etc/plumeau-closed
"$@" "$closed" /etc/nanorc >/tmp/out.txt || fail "the root helper stopped"
[ -f "$closed" ] || fail "$closed was deleted"
[ ! -e /etc/nanorc ] || fail "/etc/nanorc is still there"
grep -qF "$closed: " /tmp/out.txt || fail "nothing is said about $closed"

echo "a file whose package was installed again since the scan stays, the others go"
# The user's scan saw /etc/nanorc as a leftover; nano is installed again
# before the removal. As root, plumeau scans again and no longer finds it:
# it stays, out of the backup too, and the leftover of cron still goes.
apt-get install -y -qq --no-install-recommends \
    -o Dpkg::Options::=--force-confmiss nano >/dev/null
[ -f /etc/nanorc ] || fail "no /etc/nanorc to keep"
"$@" /etc/nanorc /etc/init.d/cron >/tmp/out.txt || fail "the root helper stopped"
[ -f /etc/nanorc ] || fail "/etc/nanorc of the installed nano was deleted"
[ ! -e /etc/init.d/cron ] || fail "/etc/init.d/cron is still there"
grep -qF "/etc/nanorc: " /tmp/out.txt || fail "nothing is said about /etc/nanorc"
tar -tzf "$(head -n 1 /tmp/out.txt)" >/tmp/list.txt
grep -qx etc/nanorc /tmp/list.txt && fail "/etc/nanorc is in the backup"

echo "OK"
