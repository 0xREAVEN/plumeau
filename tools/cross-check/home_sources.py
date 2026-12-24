#!/usr/bin/env python3
"""Compare what the leftover survey measured with three hand-written lists.

    home_sources.py fetch     download the three lists into out/
    home_sources.py report    print the comparison as Markdown

The lists say, app by app, which files and folders an app keeps in the home
folder:

  - Arch wiki, page "XDG Base Directory": about 500 apps, each with its old
    ("legacy") path such as ~/.mozilla, sorted in three tables: Supported
    (the app now follows ~/.config), Partial and Hardcoded (it does not).
  - xdg-ninja (github.com/b3nj5m1n/xdg-ninja): one JSON file per program.
  - Debian wiki, page "DotFilesList": fewer entries, but says which files
    are confidential (passwords, history).

The survey launched each app for 90 seconds in a container. Some folders only
appear with real use, or were written by an older version of the app: the
lists help find those. The lists are written by hand, so they can be
incomplete or out of date: they point at what to check, they prove nothing.

The survey results are read from ../leftover-survey/out/ (see survey.py).
"""

import argparse
import json
import re
import subprocess
import tempfile
import urllib.request
from pathlib import Path
from typing import Any

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
SURVEY = HERE.parent / "leftover-survey" / "out"

ARCH_URL = "https://wiki.archlinux.org/index.php?title=XDG_Base_Directory&action=raw"
DEBIAN_URL = "https://wiki.debian.org/DotFilesList?action=raw"
NINJA_GIT = "https://github.com/b3nj5m1n/xdg-ninja"

# Where an app that follows the XDG specification writes. Anything else
# directly in the home folder is an "old style" path.
XDG = ("~/.config", "~/.local", "~/.cache", "~/.var")

# Inside ~/.var/app/<id>, Flatpak gives the app its own config, data and
# cache folders. Mapping them back shows where the app would write if it
# were installed as a system package.
FLATPAK_DIRS = {"config": "~/.config", "data": "~/.local/share", "cache": "~/.cache"}


# Names that mean different apps: "pass" (password store) is not Proton Pass,
# "bazaar" (version control) is not the Bazaar app store.
COMMON_WORDS = ("pass", "bazaar", "java")


def download(url: str) -> bytes:
    # Wikis refuse requests without a User-Agent.
    request = urllib.request.Request(url, headers={"User-Agent": "plumeau-survey"})
    with urllib.request.urlopen(request, timeout=60) as answer:
        data: bytes = answer.read()
    return data


def cmd_fetch(args: argparse.Namespace) -> None:
    OUT.mkdir(exist_ok=True)
    (OUT / "arch-xdg.wiki").write_bytes(download(ARCH_URL))
    (OUT / "debian-dotfiles.wiki").write_bytes(download(DEBIAN_URL))
    # xdg-ninja: keep only the programs/*.json files, merged into one file.
    with tempfile.TemporaryDirectory() as clone:
        subprocess.run(
            ["git", "clone", "-q", "--depth", "1", NINJA_GIT, clone], check=True
        )
        programs = [
            json.loads(f.read_text())
            for f in sorted(Path(clone, "programs").glob("*.json"))
        ]
    (OUT / "xdg-ninja.json").write_text(json.dumps(programs))
    print(f"saved in {OUT}")


def arch_rows() -> list[dict[str, Any]]:
    """One dict per row of the three tables of the Arch wiki page.

    The page is in MediaWiki markup: a table row starts with "|-", each cell
    with "|". The app name is in {{Pkg|name}}, {{AUR|name}} or [[Page]], the
    paths in {{ic|~/.path}}.
    """
    rows: list[dict[str, Any]] = []
    section = ""
    cells: list[str] | None = None
    for line in (OUT / "arch-xdg.wiki").read_text().splitlines():
        title = re.match(r"^=== (Supported|Partial|Hardcoded) ===", line)
        if title:
            section = title.group(1)
            continue
        if line.startswith("== "):
            section = ""
        if not section:
            continue
        if line.startswith(("|-", "|}")):
            if cells and len(cells) >= 2:
                rows.append(
                    {
                        "section": section,
                        "names": app_names(cells[0]),
                        "paths": home_paths(cells[1]),
                    }
                )
            cells = [] if line.startswith("|-") else None
        elif cells is not None and line.startswith("|"):
            cells.extend(part.strip() for part in line[1:].split("||"))
        elif cells:
            cells[-1] += "\n" + line
    return rows


def app_names(cell: str) -> list[str]:
    names = re.findall(r"\{\{(?:Pkg|AUR|Aur)\|([^}|]+)", cell)
    names += re.findall(r"\[\[([^\]|#]+)", cell)
    names += re.findall(r"\[https?://\S+ ([^\]]+)\]", cell)
    return [name.strip() for name in names]


def home_paths(cell: str) -> list[str]:
    paths = []
    for code in re.findall(r"\{\{ic\|(?:1=)?([^}]*)\}\}", cell):
        paths += [
            p.rstrip("/") for p in re.split(r",\s*|\s+", code) if p.startswith("~/")
        ]
    return paths


def ninja_paths() -> dict[str, list[str]]:
    """Path -> program names, from xdg-ninja."""
    paths: dict[str, list[str]] = {}
    for program in json.loads((OUT / "xdg-ninja.json").read_text()):
        for item in program["files"]:
            path = item["path"].replace("$HOME", "~").rstrip("/")
            if path.startswith("~/"):
                paths.setdefault(path, []).append(program["name"])
    return paths


def debian_paths() -> dict[str, dict[str, str]]:
    """Path -> program, type and whether it is confidential, from Debian."""
    paths = {}
    row = re.compile(r"\|\|`([^`]+)`\|\|([^|]*)\|\|([^|]*)\|\|([^|]*)\|\|")
    for line in (OUT / "debian-dotfiles.wiki").read_text().splitlines():
        match = row.match(line)
        if match:
            paths["~/" + match.group(1).rstrip("/")] = {
                "program": match.group(2).strip(),
                "type": match.group(3).strip(),
                "confidential": match.group(4).strip(),
            }
    return paths


def measured() -> dict[str, set[str]]:
    """'source:name' -> every path the survey saw, for each app measured."""
    found: dict[str, set[str]] = {}
    for folder, source in [
        ("results", "flatpak"),
        ("results-native", "arch"),
        ("results-deb", "deb"),
        ("results-rpm", "fedora"),
    ]:
        for file in sorted((SURVEY / folder).glob("*.json")):
            result = json.loads(file.read_text())
            name = result.get("id") or result["package"]
            paths: set[str] = set()
            for item in result.get("leftovers", []):
                for path in [item["path"], *item.get("contents", [])]:
                    if source == "flatpak":
                        mapped = outside_flatpak(path, name)
                        if mapped:
                            paths.add(mapped)
                    else:
                        paths.add(path)
            found[f"{source}:{name}"] = paths
    return found


def outside_flatpak(path: str, app_id: str) -> str | None:
    """~/.var/app/<id>/config/x -> ~/.config/x; Flatpak's own files -> None."""
    if path.startswith("~/.cache/flatpak"):
        return None
    prefix = f"~/.var/app/{app_id}/"
    if not path.startswith(prefix):
        return path
    head, _, rest = path[len(prefix) :].partition("/")
    if head in (".ld.so", "sandbox"):
        return None
    base = FLATPAK_DIRS.get(head, "~/" + head)
    return base + ("/" + rest if rest else "")


def top(paths: set[str] | list[str]) -> set[str]:
    """~/.mozilla/firefox/x -> ~/.mozilla."""
    return {"/".join(path.split("/")[:2]) for path in paths}


def key(name: str) -> str:
    return re.sub(r"-(bin|git|appimage|desktop)$", "", name.lower().strip())


def cmd_report(args: argparse.Namespace) -> None:
    rows = arch_rows()
    ninja = ninja_paths()
    debian = debian_paths()
    apps = measured()

    # Index the measured apps by lowercase name: package name, and for a
    # Flatpak the last part of its id (org.gimp.GIMP -> gimp). Words too
    # common to mean one app are skipped.
    by_name: dict[str, set[str]] = {}
    for app in apps:
        source, name = app.split(":", 1)
        if name.lower() not in COMMON_WORDS:
            by_name.setdefault(key(name), set()).add(app)
        last = name.split(".")[-1]
        if source == "flatpak" and last.lower() not in COMMON_WORDS:
            by_name.setdefault(key(last), set()).add(app)

    print("## Arch wiki apps that the survey measured as a system package\n")
    print("| App | Wiki table | Old path (wiki) | Seen by the survey | Measured as |")
    print("|---|---|---|---|---|")
    for row in rows:
        native = sorted(
            app
            for name in row["names"]
            for app in by_name.get(key(name), set())
            if not app.startswith("flatpak:")
        )
        if not native:
            continue
        seen = set().union(*(apps[app] for app in native))
        found = [
            p
            for p in row["paths"]
            if any(s == p or s.startswith(p + "/") for s in seen)
        ]
        print(
            f"| {row['names'][0]} | {row['section']} | {', '.join(row['paths']) or '-'} "
            f"| {', '.join(found) or 'no'} | {', '.join(native)} |"
        )

    arch = top([p for row in rows for p in row["paths"]])
    ours = {p for paths in apps.values() for p in top(paths) if not p.startswith(XDG)}
    known = arch | top(list(ninja)) | top(list(debian))
    print("\n## Coverage\n")
    print(f"- Old-style paths in the Arch wiki: {len(arch)}")
    print(
        f"- In xdg-ninja: {len(top(list(ninja)))}, in the Debian list: {len(top(list(debian)))}"
    )
    print(f"- All three together: {len(known)}")
    print(
        f"- Old-style paths the survey saw: {len(ours)}, of which {len(ours & known)} are listed"
    )
    print(f"- Listed but never seen by the survey: {len(known - ours)}")
    print("\nSeen by the survey, listed nowhere:\n")
    print(", ".join(f"`{p}`" for p in sorted(ours - known)))
    print("\nConfidential according to the Debian list:\n")
    print(
        ", ".join(
            f"`{p}`"
            for p, v in sorted(debian.items())
            if v["confidential"].startswith("yes")
        )
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    commands = parser.add_subparsers(required=True)
    commands.add_parser("fetch").set_defaults(run=cmd_fetch)
    commands.add_parser("report").set_defaults(run=cmd_report)
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
