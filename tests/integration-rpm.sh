#!/bin/bash
# Integration test with the real rpm and dnf: remove a real package whose
# configuration was changed, then check that plumeau finds the copy rpm
# kept, backs it up and deletes it.
#
# It changes the system it runs on, so it refuses to run outside a
# container. The CI runs it; to run it yourself, from the repository:
#
#   docker run --rm -v "$PWD:/src" -w /src fedora:43 sh -c '
#     dnf install -y python3 &&
#     python3 -m venv /venv && /venv/bin/pip install . &&
#     tests/integration-rpm.sh /venv/bin/plumeau /venv/bin/python -I -m plumeau.system'
#
# Arguments: the plumeau command, then the command that removes system
# files as root (the one "plumeau clean" gives to pkexec).
set -euo pipefail

PLUMEAU="${1:?usage: integration-rpm.sh <plumeau command> <root helper command...>}"
shift
[ $# -gt 0 ] || { echo "missing: the root helper command" >&2; exit 1; }
if [ ! -e /.dockerenv ] && [ ! -e /run/.containerenv ]; then
    echo "integration-rpm.sh only runs inside a container" >&2
    exit 1
fi

fail() {
    echo "FAIL: $1" >&2
    exit 1
}

# vsftpd ships /etc/vsftpd/vsftpd.conf. When the user changed it, "dnf
# remove" keeps it as vsftpd.conf.rpmsave; unchanged files are deleted.
saved=/etc/vsftpd/vsftpd.conf.rpmsave
dnf install -y -q vsftpd >/dev/null
echo "# changed by the user" >>/etc/vsftpd/vsftpd.conf
dnf remove -y -q vsftpd >/dev/null 2>&1
[ -f "$saved" ] || fail "dnf remove did not keep $saved"
[ ! -e /etc/vsftpd/ftpusers ] || fail "dnf remove kept an unchanged file"

echo "scan finds the copy, with an unknown origin"
"$PLUMEAU" scan --json >/tmp/scan.json
grep -q "\"path\": \"$saved\"" /tmp/scan.json || fail "$saved not reported"
grep -q '"origin": null' /tmp/scan.json || fail "the origin is not unknown"
grep -q '"confidence": "uncertain"' /tmp/scan.json || fail "not uncertain"

echo "a file of an installed package is not reported"
grep -q '/etc/passwd' /tmp/scan.json && fail "/etc/passwd reported"

echo "the root helper backs up, then deletes"
archive="$("$@" "$saved")"
[ ! -e "$saved" ] || fail "$saved is still there"
# Written to a file first: see integration.sh.
tar -tzf "$archive" >/tmp/list.txt
grep -qx "${saved#/}" /tmp/list.txt || fail "$saved is not in $archive"

echo "a new scan no longer reports it"
"$PLUMEAU" scan --json >/tmp/scan.json
grep -q "$saved" /tmp/scan.json && fail "$saved still reported"

echo "OK"
