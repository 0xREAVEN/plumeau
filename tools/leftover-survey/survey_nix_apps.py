#!/usr/bin/env python3
"""List the apps of Nix and Guix that have a menu entry, for survey_nix.py.

    survey_nix_apps.py nix NIXPKGS      a folder holding nixpkgs
    survey_nix_apps.py guix

Writes data/nix-apps.json or data/guix-apps.json: package name -> its folders
in the store. Nothing is installed, only the lists of files are read:

- Nix: the cache publishes the list of the files of each package.
- Guix: it does not, so the archive of each package that uses a graphical
  library is downloaded and only the file names in it are kept (about 10 GB).
  Archives over 60 MB are not read: the package is listed anyway, and
  survey_nix.py says so if it has no menu entry.

Needs nix or guix, curl, zstd and lzip.
"""

import argparse
import json
import re
import struct
import subprocess
import tempfile
from collections.abc import Iterator
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import IO, Any

DATA = Path(__file__).resolve().parent / "data"
NIX_CACHE = "https://cache.nixos.org"
GUIX_CACHE = "https://bordeaux.guix.gnu.org"
TOO_BIG = 60_000_000  # bytes, compressed

# Folders of packages searched besides the top level of nixpkgs. The Python,
# Perl, Haskell... libraries are left out: their apps are at the top level.
NIX_SETS = ["", "kdePackages", "libsForQt5", "pantheon", "lxqt", "lomiri", "mate"] + [
    "xfce",
    "cinnamon",
    "enlightenment",
    "gnome",
    "jetbrains",
    "openraPackages",
    "windowmaker",
    "winePackages",
    "androidStudioPackages",
]

NIX_EXPRESSION = """
{ nixpkgs, set, start, count }:
let
  pkgs = import nixpkgs { config.allowUnfree = true; config.allowAliases = false; };
  from = if set == "" then pkgs else pkgs.${set} or { };
  try = v: let r = builtins.tryEval v; in if r.success then r.value else null;
  one = name:
    let p = from.${name}; in
    if try (p.type or "" == "derivation") != true then null
    else try (let
      r = {
        name = if set == "" then name else "${set}.${name}";
        paths = map (o: p.${o}.outPath) (p.meta.outputsToInstall or [ "out" ]);
      };
    in builtins.deepSeq r r);
  names = pkgs.lib.sublist (pkgs.lib.toInt start) (pkgs.lib.toInt count)
    (builtins.attrNames from);
in builtins.filter (x: x != null) (map one names)
"""

GUIX_SCRIPT = r"""
(use-modules (guix) (gnu packages) (guix packages) (guix derivations)
             (srfi srfi-1) (ice-9 match) (ice-9 format))
(define libraries
  '("gtk+" "gtk" "gtkmm" "gtksourceview" "libadwaita" "libhandy" "qtbase"
    "qtdeclarative" "qtsvg" "sdl" "sdl2" "sdl3" "sdl-union" "sdl2-compat"
    "libx11" "libxt" "libxcursor" "libxi" "libxrandr" "libxaw" "motif"
    "openmotif" "xorgproto" "fltk" "wxwidgets" "glfw" "freeglut" "glut"
    "allegro" "sfml" "tk" "efl" "gnustep-gui" "python-pyqt" "python-pyqt-5"
    "python-pyqt-6" "python-pyside-2" "python-pyside-6" "python-pygobject"
    "python-pygame" "python-wxpython" "python-kivy" "kxmlgui" "kcoreaddons"
    "ki18n" "wayland" "libxkbcommon" "mesa" "electron" "openjdk" "icedtea"
    "love" "ogre" "irrlicht" "godot" "webkitgtk" "webkitgtk-with-libsoup2"
    "vte" "gjs" "guile-g-golf" "cairo" "desktop-file-utils" "dconf" "clutter"
    "alsa-lib" "ncurses"))
(define not-apps
  '("python-" "python2-" "r-" "ghc-" "perl-" "rust-" "emacs-" "xf86-"
    "texlive" "sbcl-" "cl-" "ecl-" "ocaml-" "go-" "julia-" "font-" "guile-"
    "ruby-" "node-" "java-" "lua-" "lua5" "libx" "vst-" "gst-" "akku" "vim-"
    "clojure-" "erlang-" "xcb-"))
(define (wanted? p)
  (and (not (any (lambda (s) (string-prefix? s (package-name p))) not-apps))
       (not (hidden-package? p))
       (not (package-superseded p))
       (any (match-lambda
              ((_ (? package? i) . _) (member (package-name i) libraries))
              (_ #f))
            (package-direct-inputs p))))
(define (folder store p out)
  (derivation->output-path
   (package-derivation store p "x86_64-linux" #:graft? #f) out))
(with-store store
  (for-each
   (lambda (p)
     (false-if-exception
      (format #t "~a\t~a\t~a\t~{~a~^ ~}~%" (package-name p) (package-version p)
              (folder store p "out")
              ;; installed with it in the user's profile
              (filter-map
               (match-lambda
                 ((_ (? package? i)) (false-if-exception (folder store i "out")))
                 ((_ (? package? i) o) (false-if-exception (folder store i o)))
                 (_ #f))
               (package-transitive-propagated-inputs p)))))
   (fold-packages
    (lambda (p found) (if (false-if-exception (wanted? p)) (cons p found) found))
    '())))
"""


def store_hash(path: str) -> str:
    """/nix/store/HASH-name -> HASH, the name of the package in a cache."""
    return Path(path).name.split("-")[0]


def fetch_all(urls: dict[str, str], folder: Path) -> None:
    """Download url -> file name with few connections (HTTP/2)."""
    config = "".join(f'url="{u}"\noutput="{folder / n}"\n' for u, n in urls.items())
    subprocess.run(
        ["curl", "-Z", "--parallel-max", "40", "-sf", "--compressed", "--retry", "3"]
        + ["-K", "-"],
        input=config.encode(),
        check=False,  # a package that is not in the cache is a 404
    )


def write(store: str, apps: dict[str, list[str]]) -> None:
    file = DATA / f"{store}-apps.json"
    file.write_text(json.dumps(dict(sorted(apps.items())), indent=0) + "\n")
    print(f"{len(apps)} apps in {file}")


# ----------------------------------------------------------------- Nix ----


def decoded(data: bytes) -> bytes:
    """Some lists are packed with zstd, which not every curl unpacks."""
    if data[:4] != b"\x28\xb5\x2f\xfd":
        return data
    zstd = ["zstd", "-dcq"]
    return subprocess.run(zstd, input=data, check=True, capture_output=True).stdout


def listed(node: dict[str, Any], *folders: str) -> dict[str, Any] | None:
    """One folder of a list of files, or None. A link is taken for a folder."""
    for name in folders:
        if node["type"] == "symlink":
            return node
        if name not in node.get("entries", {}):
            return None
        node = node["entries"][name]
    return node


def has_menu_entry(node: dict[str, Any]) -> bool:
    found = listed(node, "share", "applications")
    if found is None:
        return False
    return found["type"] == "symlink" or any(
        name.endswith(".desktop") or (e["type"] == "directory" and e["entries"])
        for name, e in found.get("entries", {}).items()
    )


def cmd_nix(args: argparse.Namespace) -> None:
    def evaluate(job: tuple[str, int]) -> list[dict[str, Any]]:
        name, start = job
        run = subprocess.run(
            ["nix-instantiate", "--eval", "--strict", "--json", "-E", NIX_EXPRESSION]
            + ["--arg", "nixpkgs", str(args.nixpkgs.resolve())]
            + ["--argstr", "set", name, "--argstr", "start", str(start)]
            + ["--argstr", "count", "1500"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
        )
        found: list[dict[str, Any]] = json.loads(run.stdout)
        return found

    # in slices: all of nixpkgs at once needs more than 12 GB of memory
    jobs = [("", start) for start in range(0, 45_000, 1500)]
    jobs += [(name, 0) for name in NIX_SETS if name]
    packages: dict[tuple[str, ...], str] = {}
    with ThreadPoolExecutor(4) as pool:
        for part in pool.map(evaluate, jobs):
            for package in part:
                # several names can be the same package: keep the shortest
                key = tuple(sorted(package["paths"]))
                names = [package["name"], packages.get(key, package["name"])]
                packages[key] = min(names, key=lambda n: ("." in n, len(n), n))
    print(f"{len(packages)} packages")

    apps = {}
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(temporary)
        hashes = {store_hash(path) for paths in packages for path in paths}
        fetch_all({f"{NIX_CACHE}/{h}.ls": h for h in sorted(hashes)}, folder)
        for paths, name in packages.items():
            files = [folder / store_hash(path) for path in paths]
            if all(file.exists() for file in files) and any(
                has_menu_entry(json.loads(decoded(file.read_bytes()))["root"])
                for file in files
            ):
                apps[name] = list(paths)
    write("nix", apps)


# ---------------------------------------------------------------- Guix ----


def archive_names(archive: IO[bytes]) -> Iterator[str]:
    """The paths in a Nix archive (nar), skipping what the files contain."""

    def word() -> bytes:
        size = struct.unpack("<Q", archive.read(8))[0]
        left = padded = size + (8 - size % 8) % 8
        kept = b""
        while left:
            block = archive.read(min(left, 1 << 20))
            if not block:
                raise EOFError
            left -= len(block)
            if padded < 100_000:  # longer: the contents of a file
                kept += block
        return kept[:size]

    def node(path: str) -> Iterator[str]:
        word(), word()  # "(" "type"
        kind = word()
        if kind == b"directory":
            while word() == b"entry":
                word(), word()  # "(" "name"
                name = f"{path}/{word().decode(errors='replace')}"
                yield name
                word()  # "node"
                yield from node(name)
                word()  # ")"
        elif kind == b"symlink":
            word(), word(), word()  # "target", the target, ")"
        else:
            while (field := word()) != b")":
                word()  # the contents, or nothing after "executable"
                if field not in (b"executable", b"contents"):
                    raise ValueError(f"not a Nix archive: {field!r}")

    if word() != b"nix-archive-1":
        raise ValueError("not a Nix archive")
    yield from node("")


def may_have_menu_entry(narinfo: str) -> bool:
    found = re.findall(
        r"^URL: (\S+)\nCompression: (\S+)\nFileSize: (\d+)", narinfo, re.MULTILINE
    )
    if not found:
        return False
    url, compression, size = min(found, key=lambda f: int(f[2]))
    if int(size) > TOO_BIG:
        return True
    unpack = {"lzip": ["lzip", "-dc"], "zstd": ["zstd", "-dcq"], "none": ["cat"]}
    with (
        subprocess.Popen(
            ["curl", "-sf", "--retry", "3", f"{GUIX_CACHE}/{url}"],
            stdout=subprocess.PIPE,
        ) as download,
        subprocess.Popen(
            unpack[compression], stdin=download.stdout, stdout=subprocess.PIPE
        ) as archive,
    ):
        assert archive.stdout
        names = list(archive_names(archive.stdout))
    return any(
        n.startswith("/share/applications/") and n.endswith(".desktop") for n in names
    )


def cmd_guix(_args: argparse.Namespace) -> None:
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(temporary)
        script = folder / "list.scm"
        script.write_text(GUIX_SCRIPT)
        run = subprocess.run(
            ["guix", "repl", str(script)],
            check=True,
            stdout=subprocess.PIPE,
            text=True,
        )
        rows = [line.split("\t") for line in run.stdout.splitlines()]
        print(f"{len(rows)} packages use a graphical library")
        hashes = {store_hash(row[2]) for row in rows}
        fetch_all({f"{GUIX_CACHE}/{h}.narinfo": h for h in sorted(hashes)}, folder)

        def check(row: list[str]) -> bool:
            file = folder / store_hash(row[2])
            return file.exists() and may_have_menu_entry(file.read_text())

        apps: dict[str, list[str]] = {}
        with ThreadPoolExecutor(8) as pool:
            for row, wanted in zip(rows, pool.map(check, rows), strict=True):
                name, version, path, exposed = row
                if wanted:
                    key = f"{name}@{version}" if name in apps else name
                    apps[key] = list(dict.fromkeys([path, *exposed.split()]))
    write("guix", apps)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    nix = sub.add_parser("nix")
    nix.add_argument("nixpkgs", type=Path)
    sub.add_parser("guix")
    args = parser.parse_args()
    globals()[f"cmd_{args.command}"](args)


if __name__ == "__main__":
    main()
