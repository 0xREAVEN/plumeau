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

apt-get update -qq
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
    ca-certificates curl file patchelf python3 python3-gi python3-pip \
    python3-setuptools gir1.2-gtk-4.0 gir1.2-adw-1 librsvg2-common \
    adwaita-icon-theme libglib2.0-bin librsvg2-bin >/dev/null

mkdir -p "$APPDIR/usr/bin" "$APPDIR/usr/lib" "$APPDIR/usr/share" \
    "$APPDIR/usr/lib/gio/modules" "$APPDIR/usr/lib/gdk-pixbuf"

# Python, its standard library and PyGObject. Parts nobody needs here
# (tests, Tk, pip's own installer) are left out to save space.
cp /usr/bin/python3.13 "$APPDIR/usr/bin/python3"
cp -a /usr/lib/python3.13 "$APPDIR/usr/lib/"
rm -rf "$APPDIR"/usr/lib/python3.13/{test,idlelib,tkinter,ensurepip,turtledemo}
rm -f "$APPDIR/usr/lib/python3.13/sitecustomize.py"  # Debian's, a link to /etc
cp "$HERE/sitecustomize.py" "$APPDIR/usr/lib/python3.13/"
mkdir -p "$APPDIR/usr/lib/python3/dist-packages"
cp -a /usr/lib/python3/dist-packages/gi "$APPDIR/usr/lib/python3/dist-packages/"

# Plumeau itself, with its metadata (version, plugin entry points).
pip install --quiet --no-deps --no-build-isolation --no-compile \
    --target "$APPDIR/usr/lib/python3/dist-packages" .

# Type libraries: how PyGObject finds the functions of GTK and friends.
cp -a "$LIB/girepository-1.0" "$APPDIR/usr/lib/"

# Image loaders (SVG icons), and their list with a placeholder path that
# AppRun replaces at start-up.
cp -a "$LIB/gdk-pixbuf-2.0/2.10.0/loaders" "$APPDIR/usr/lib/gdk-pixbuf/"
GDK_PIXBUF_MODULEDIR="$APPDIR/usr/lib/gdk-pixbuf/loaders" \
    "$LIB/gdk-pixbuf-2.0/gdk-pixbuf-query-loaders" \
    | sed "s|$APPDIR|@APPDIR@|g" >"$APPDIR/usr/lib/gdk-pixbuf/loaders.cache"

# Settings schemas of GTK, and the icons it draws.
mkdir -p "$APPDIR/usr/share/glib-2.0/schemas"
cp /usr/share/glib-2.0/schemas/*.xml "$APPDIR/usr/share/glib-2.0/schemas/"
glib-compile-schemas "$APPDIR/usr/share/glib-2.0/schemas"
mkdir -p "$APPDIR/usr/share/icons"
cp -a /usr/share/icons/Adwaita /usr/share/icons/hicolor "$APPDIR/usr/share/icons/"

# Every shared library these need, except the excluded ones.
curl -fsSL -o /tmp/excludelist \
    https://raw.githubusercontent.com/AppImageCommunity/pkg2appimage/master/excludelist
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
    excluded "$name" || cp -L "$lib" "$APPDIR/usr/lib/$name"
done
# The roots themselves (loaded by PyGObject with dlopen, not by ldd).
for lib in "${roots[@]:1}"; do
    [ -e "$lib" ] && cp -L "$lib" "$APPDIR/usr/lib/"
done

# Desktop entry, icon, and the start script.
cp "$HERE/AppRun" "$APPDIR/AppRun"
cp "$HERE/io.github._0xREAVEN.Plumeau.desktop" "$APPDIR/"
cp "$HERE/io.github._0xREAVEN.Plumeau.svg" "$APPDIR/"
# The icon file managers show for the AppImage itself must be a PNG.
rsvg-convert -w 256 -h 256 -o "$APPDIR/.DirIcon" "$HERE/io.github._0xREAVEN.Plumeau.svg"
mkdir -p "$APPDIR/usr/share/applications" "$APPDIR/usr/share/icons/hicolor/scalable/apps"
cp "$HERE/io.github._0xREAVEN.Plumeau.desktop" "$APPDIR/usr/share/applications/"
cp "$HERE/io.github._0xREAVEN.Plumeau.svg" "$APPDIR/usr/share/icons/hicolor/scalable/apps/"

# appimagetool turns the folder into one compressed, runnable file.
# The runtime is the small program at the start of the file that mounts
# the rest and starts AppRun.
curl -fsSL -o /tmp/appimagetool \
    "https://github.com/AppImage/appimagetool/releases/download/continuous/appimagetool-$ARCH.AppImage"
curl -fsSL -o /tmp/runtime \
    "https://github.com/AppImage/type2-runtime/releases/download/continuous/runtime-$ARCH"
chmod +x /tmp/appimagetool
mkdir -p "$OUT"
/tmp/appimagetool --appimage-extract-and-run --no-appstream \
    --runtime-file /tmp/runtime "$APPDIR" "$OUT/Plumeau-$ARCH.AppImage"
echo "Built $OUT/Plumeau-$ARCH.AppImage"
