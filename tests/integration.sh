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
#     tests/integration.sh /venv/bin'
#
# Argument: the folder that holds the "plumeau" and "python" commands.
set -euo pipefail

BIN="${1:?usage: integration.sh <folder of the plumeau command>}"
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
"$BIN/plumeau" scan --json >/tmp/scan.json
grep -q '"path": "/etc/nanorc"' /tmp/scan.json || fail "/etc/nanorc not reported"
grep -q '"origin": "nano"' /tmp/scan.json || fail "origin is not nano"

echo "the root helper refuses a file that is not a leftover"
if "$BIN/python" -I -m plumeau.system /etc/passwd 2>/dev/null; then
    fail "/etc/passwd was accepted"
fi
[ -f /etc/passwd ] || fail "/etc/passwd was deleted"

echo "the root helper backs up, then deletes"
archive="$("$BIN/python" -I -m plumeau.system /etc/nanorc)"
[ ! -e /etc/nanorc ] || fail "/etc/nanorc is still there"
tar -tzf "$archive" | grep -qx etc/nanorc || fail "/etc/nanorc is not in $archive"
[ "$(stat -c %a "$archive")" = 600 ] || fail "the backup can be read by others"

echo "a new scan no longer reports it"
"$BIN/plumeau" scan --json | grep -q /etc/nanorc && fail "/etc/nanorc still reported"

echo "OK"
