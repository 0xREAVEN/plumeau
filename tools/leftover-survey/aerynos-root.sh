#!/bin/sh
# The AerynOS test system of survey_small_distros.py. AerynOS has no container
# image, and moss cannot work inside a Docker image: it installs with links and
# swaps whole folders, which Docker's file system copies or refuses. So the
# system lives in the folder /roots (from the host), and each app gets a copy.
#
#   aerynos-root.sh make PKG...       create /roots/base (needs moss in /moss,
#                                     taken from its .stone package)
#   aerynos-root.sh enter SLOT COMMAND...
#                                     run a command as root in a copy; each app
#                                     measured at the same time has its own slot
#
# Runs in a debian:trixie-slim container that may mount (CAP_SYS_ADMIN).
set -eu
base=/roots/base

# run_in ROOT COMMAND...
run_in() {
    mkdir -p "$1/proc" "$1/sys" "$1/dev" "$1/survey" "$1/run" "$1/var"
    # moss runs its own steps in a sandbox, which wants / to be a mount point
    # shellcheck disable=SC2016  # expanded by the inner shell
    unshare -m sh -ec '
        mount --bind "$1" "$1"
        cd "$1"
        shift
        for d in proc sys dev survey; do mount --rbind "/$d" "./$d"; done
        [ ! -e /nosync.so ] || cp /nosync.so ./nosync.so
        mkdir -p .old
        pivot_root . .old
        umount -l /.old
        rmdir /.old
        export PATH=/usr/bin:/usr/sbin HOME=/root
        exec "$@"' sh "$@"
}

make_base() {
    ln -s /lib64/ld-linux-x86-64.so.2 /usr/lib/ld-linux-x86-64.so.2
    mkdir -p "$base"
    chmod 755 "$base"
    /moss/moss -y -D "$base" repo add unstable \
        "$MIRROR/cdn.aerynos.dev" --root-index version=stream/unstable
    /moss/moss -y -D "$base" pkg add "$@"
    rm -rf "$base/.moss/cache/downloads"
    # moss owns /usr: what the survey adds goes elsewhere. /snap/bin is in the
    # PATH of survey_native.py.
    mkdir -p "$base/snap/bin" "$base/etc/pam.d" "$base/tmp" "$base/home"
    cp /survey/xvfb-run-aerynos "$base/snap/bin/xvfb-run"
    printf '%s\n' 'auth sufficient pam_rootok.so' 'account required pam_permit.so' \
        'session required pam_permit.so' >"$base/etc/pam.d/runuser"
    chroot "$base" /usr/bin/bash -ec '
        export PATH=/usr/bin:/usr/sbin
        chmod 1777 /tmp
        useradd -m -u 1000 tester
        install -d -m 700 -o tester -g tester /run/user/1000
        cd /home/tester
        install -d -o tester -g tester .config .cache .local .local/share \
            .local/state Desktop Documents Downloads Music Pictures Videos'
    # The first install from inside also creates /var and /usr/local: do it now,
    # not during the first measure. Then forget the states and files it kept.
    run_in "$base" bash -ec '
        moss -y pkg add tree
        moss -y pkg remove tree
        moss -y state remove 1-2
        moss -y cache prune'
}

new_copy() {
    rm -rf "$1"
    mkdir "$1"
    chmod 755 "$1"
    # moss never changes an installed file, it links to it: do the same
    mkdir "$1/.moss"
    cp -al "$base/usr" "$1/"
    cp -al "$base/.moss/assets" "$1/.moss/"
    (cd "$base" && tar -cf - --exclude=./usr --exclude=./.moss/assets .) |
        tar -xpf - -C "$1"
}

# enter SLOT COMMAND...: the copy of a slot serves again if it can be put back
# as it was: /usr by moss, the rest from the base. Much faster than a new copy.
enter() {
    root=/roots/slot-$1
    shift
    [ -e "$root/.clean" ] || new_copy "$root"
    rm -f "$root/.clean"
    run_in "$root" "$@"
    # moss keeps the removed app until its old states are removed
    run_in "$root" bash -ec '
        states=$(moss state list | sed -n "s/^State #\([0-9]*\).*/\1/p" | sort -n)
        for state in $(echo "$states" | sed "\$d"); do
            moss -y state remove "$state"
        done' >&2
    for folder in etc home opt root run snap srv tmp var; do
        rm -rf "${root:?}/$folder"
        [ ! -e "$base/$folder" ] || cp -a "$base/$folder" "$root/"
    done
    touch "$root/.clean"
}

action=$1
shift
case "$action" in
make) make_base "$@" ;;
enter) enter "$@" ;;
*) echo "usage: $0 make|enter ..." >&2 && exit 2 ;;
esac
