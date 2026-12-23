#!/bin/bash
# Build Plumeau-x86_64.AppImage. Run it in a Debian 13 container, from the
# root of the repository:
#
#   docker run --rm -v "$PWD:/src" -w /src debian:13 packaging/appimage/build.sh
#
# The AppImage carries Python, GTK 4 and libadwaita from Debian 13, so it
# runs on systems with glibc 2.41 or later (Debian 13, Fedora 42, Bazzite).
# Libraries that must match the machine (glibc, graphics drivers, fonts)
# are left out and come from the system, following the AppImage project's
# exclude list.
set -euo pipefail

export ARCH=x86_64 # appimagetool reads it too
LIB=/usr/lib/x86_64-linux-gnu
OUT="${OUT:-dist}"
APPDIR="$(mktemp -d)/AppDir"
HERE="$(dirname "$(readlink -f "$0")")"

# Download a file and stop if it is not exactly the one we expect: each
# tool is pinned to a version, and its SHA-256 checksum proves that the
# file was not replaced. To update a tool, change its version and checksum.
fetch() { # fetch <url> <sha256> <destination>
    curl -fsSL -o "$3" "$1"
    echo "$2  $3" | sha256sum --check --quiet
}

apt-get update -qq
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
    ca-certificates curl file patchelf python3 python3-gi python3-pip \
    python3-setuptools gir1.2-gtk-4.0 gir1.2-adw-1 librsvg2-common \
    adwaita-icon-theme libglib2.0-bin librsvg2-bin >/dev/null

mkdir -p "$APPDIR/usr/bin" "$APPDIR/usr/lib" "$APPDIR/usr/share" \
    "$APPDIR/usr/lib/gio/modules" "$APPDIR/usr/lib/gdk-pixbuf"

# Every file or folder taken from Debian goes in this list too, so that
# its license can be shipped at the end.
shipped=()

# Python, its standard library and PyGObject. Parts nobody needs here
# (tests, Tk, pip's own installer) are left out to save space.
cp /usr/bin/python3.13 "$APPDIR/usr/bin/python3"
cp -a /usr/lib/python3.13 "$APPDIR/usr/lib/"
rm -rf "$APPDIR"/usr/lib/python3.13/{test,idlelib,tkinter,ensurepip,turtledemo}
rm -f "$APPDIR/usr/lib/python3.13/sitecustomize.py"  # Debian's, a link to /etc
cp "$HERE/sitecustomize.py" "$APPDIR/usr/lib/python3.13/"
mkdir -p "$APPDIR/usr/lib/python3/dist-packages"
cp -a /usr/lib/python3/dist-packages/gi "$APPDIR/usr/lib/python3/dist-packages/"
shipped+=(/usr/bin/python3.13 /usr/lib/python3.13 /usr/lib/python3/dist-packages/gi)

# Plumeau itself, with its metadata (version, plugin entry points).
pip install --quiet --no-deps --no-build-isolation --no-compile \
    --target "$APPDIR/usr/lib/python3/dist-packages" .

# Type libraries: how PyGObject finds the functions of GTK and friends.
cp -a "$LIB/girepository-1.0" "$APPDIR/usr/lib/"
shipped+=("$LIB/girepository-1.0")

# Image loaders (SVG icons), and their list with a placeholder path that
# AppRun replaces at start-up.
cp -a "$LIB/gdk-pixbuf-2.0/2.10.0/loaders" "$APPDIR/usr/lib/gdk-pixbuf/"
shipped+=("$LIB/gdk-pixbuf-2.0/2.10.0/loaders")
GDK_PIXBUF_MODULEDIR="$APPDIR/usr/lib/gdk-pixbuf/loaders" \
    "$LIB/gdk-pixbuf-2.0/gdk-pixbuf-query-loaders" \
    | sed "s|$APPDIR|@APPDIR@|g" >"$APPDIR/usr/lib/gdk-pixbuf/loaders.cache"

# Settings schemas of GTK, and the icons it draws.
mkdir -p "$APPDIR/usr/share/glib-2.0/schemas"
cp /usr/share/glib-2.0/schemas/*.xml "$APPDIR/usr/share/glib-2.0/schemas/"
glib-compile-schemas "$APPDIR/usr/share/glib-2.0/schemas"
mkdir -p "$APPDIR/usr/share/icons"
cp -a /usr/share/icons/Adwaita /usr/share/icons/hicolor "$APPDIR/usr/share/icons/"
shipped+=(/usr/share/glib-2.0/schemas /usr/share/icons/Adwaita /usr/share/icons/hicolor)

# Every shared library these need, except the excluded ones.
fetch https://raw.githubusercontent.com/AppImageCommunity/pkg2appimage/15a64c20dc23a0154622ba25829364323903b6b5/excludelist \
    50db0f894f34b169c47a5cbc0c17dbab61e9edebca5bc8269a1e6ac1bf4bdad9 /tmp/excludelist
excluded() {
    # Python needs expat, which a minimal system may lack: always ship it.
    [ "$1" != libexpat.so.1 ] &&
        grep -qxF "$1" <(sed 's/#.*//; s/[[:space:]]*$//' /tmp/excludelist)
}
find_libs() {
    ldd "$@" 2>/dev/null | awk '/=> \// { print $3 }' | sort -u
}
roots=("$APPDIR/usr/bin/python3" "$LIB/libgtk-4.so.1" "$LIB/libadwaita-1.so.0"
    "$LIB/libgirepository-2.0.so.0" "$LIB/libgirepository-1.0.so.1")
mapfile -t modules < <(find "$APPDIR/usr/lib" -name '*.so*' -type f)
for lib in $(find_libs "${roots[@]}" "${modules[@]}"); do
    name="$(basename "$lib")"
    if ! excluded "$name"; then
        cp -L "$lib" "$APPDIR/usr/lib/$name"
        shipped+=("$(readlink -f "$lib")")
    fi
done
# The roots themselves (loaded by PyGObject with dlopen, not by ldd).
for lib in "${roots[@]:1}"; do
    if [ -e "$lib" ]; then
        cp -L "$lib" "$APPDIR/usr/lib/"
        shipped+=("$(readlink -f "$lib")")
    fi
done

# Licenses. Python, GTK, libadwaita and the others are free software
# whose licenses ask that their text travels with every copy. Debian
# writes each package's licenses in /usr/share/doc/<package>/copyright:
# find which packages the files above come from (dpkg -S), and ship
# their copyright files, as the Debian package does through its
# dependencies.
DOC="$APPDIR/usr/share/doc"
mkdir -p "$DOC/plumeau"
cp LICENSE "$DOC/plumeau/copyright"
# dpkg -S prints "pkg1:amd64, pkg2: /path". Files that no package owns
# (Python's compiled __pycache__) are skipped, hence "|| true".
mapfile -t packages < <(
    find "${shipped[@]}" \( -type f -o -type l \) -print0 |
        xargs -0 dpkg -S 2>/dev/null |
        sed 's/: \/.*//; s/, /\n/g' | sed 's/:.*//' | sort -u || true
)
[ "${#packages[@]}" -gt 0 ] || { echo "no package found for the licenses" >&2; exit 1; }
for package in "${packages[@]}"; do
    mkdir -p "$DOC/$package"
    # cp fails, and stops the build, if a package has no copyright file.
    cp -L "/usr/share/doc/$package/copyright" "$DOC/$package/copyright"
done
# The exact versions, and where to get the source code of each one: the
# GPL and LGPL ask that it can be obtained.
{
    echo "Plumeau AppImage: what it contains, and where the sources are"
    echo
    echo "Plumeau itself: GPL-3.0-or-later, https://github.com/0xREAVEN/plumeau"
    echo
    echo "Taken from Debian 13. The license of each package is in"
    echo "usr/share/doc/<package>/copyright. Source code of any version:"
    echo "https://snapshot.debian.org/package/<source>/<source version>/"
    echo
    echo "package version source source-version"
    # shellcheck disable=SC2016 # the ${...} are for dpkg-query, not the shell
    dpkg-query -W -f '${Package} ${Version} ${source:Package} ${source:Version}\n' \
        "${packages[@]}"
    echo
    echo "The small program at the start of the file that mounts the rest is"
    echo "the AppImage type 2 runtime, version 20251108, MIT license. It is"
    echo "statically linked with libfuse 3 (LGPL-2.1), and with squashfuse,"
    echo "zstd, zlib and mimalloc (permissive licenses). Sources and build:"
    echo "https://github.com/AppImage/type2-runtime/tree/20251108"
} >"$DOC/plumeau/THIRD-PARTY"

# Desktop entry, icon, and the start script.
cp "$HERE/AppRun" "$APPDIR/AppRun"
cp "$HERE/../io.github._0xREAVEN.Plumeau.desktop" "$APPDIR/"
cp "$HERE/../io.github._0xREAVEN.Plumeau.svg" "$APPDIR/"
# The icon file managers show for the AppImage itself must be a PNG.
rsvg-convert -w 256 -h 256 -o "$APPDIR/.DirIcon" "$HERE/../io.github._0xREAVEN.Plumeau.svg"
mkdir -p "$APPDIR/usr/share/applications" "$APPDIR/usr/share/icons/hicolor/scalable/apps"
cp "$HERE/../io.github._0xREAVEN.Plumeau.desktop" "$APPDIR/usr/share/applications/"
cp "$HERE/../io.github._0xREAVEN.Plumeau.svg" "$APPDIR/usr/share/icons/hicolor/scalable/apps/"
mkdir -p "$APPDIR/usr/share/icons/hicolor/symbolic/apps"
cp "$HERE/../io.github._0xREAVEN.Plumeau-symbolic.svg" "$APPDIR/usr/share/icons/hicolor/symbolic/apps/"

# appimagetool turns the folder into one compressed, runnable file.
# The runtime is the small program at the start of the file that mounts
# the rest and starts AppRun.
fetch "https://github.com/AppImage/appimagetool/releases/download/1.9.1/appimagetool-$ARCH.AppImage" \
    ed4ce84f0d9caff66f50bcca6ff6f35aae54ce8135408b3fa33abfc3cb384eb0 /tmp/appimagetool
fetch "https://github.com/AppImage/type2-runtime/releases/download/20251108/runtime-$ARCH" \
    2fca8b443c92510f1483a883f60061ad09b46b978b2631c807cd873a47ec260d /tmp/runtime
chmod +x /tmp/appimagetool
mkdir -p "$OUT"
# Update information, written inside the AppImage: where to look for a
# newer one. Tools such as AppImageUpdate or Gear Lever read it, compare
# with the latest GitHub release, and download only the parts that
# changed, thanks to the .zsync file that appimagetool writes next to the
# AppImage. Both files must be attached to each release.
UPDATE="gh-releases-zsync|0xREAVEN|plumeau|latest|Plumeau-*$ARCH.AppImage.zsync"
(cd "$OUT" && /tmp/appimagetool --appimage-extract-and-run --no-appstream \
    --updateinformation "$UPDATE" \
    --runtime-file /tmp/runtime "$APPDIR" "Plumeau-$ARCH.AppImage")
[ -f "$OUT/Plumeau-$ARCH.AppImage.zsync" ] || { echo "no .zsync file" >&2; exit 1; }
echo "Built $OUT/Plumeau-$ARCH.AppImage"
