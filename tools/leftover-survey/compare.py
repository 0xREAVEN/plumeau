#!/usr/bin/env python3
"""Does an app leave the same places whatever the package format?

    compare.py            summary: verdicts, pairs of formats, age of versions
    compare.py --table    the apps that differ (Markdown)
    compare.py --places   every app with its places, as JSON

Reads the results in out/ (see data/README.md) and data/apps-across-formats.json,
which says which packages are the same app. Findings: ACROSS-FORMATS.md.

Apps with a window were left running for 90 seconds; command-line tools were
started alone and with --help. The two are never compared with each other.
"""

import argparse
import json
import re
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path, PurePosixPath
from typing import Any, NamedTuple

from survey import OUT, cell
from survey_native import is_shared

HERE = Path(__file__).parent
# plumeau's own list of places that belong to no single app (safety rule 8)
sys.path.insert(0, str(HERE.parent.parent / "tests"))
from test_app_definitions import SHARED

# Where the results of each format are. The folders of a format are read
# together: a second measure (`-again`) completes the first.
FOLDERS = {
    "window": {
        "debian": ["results-deb", "results-deb-again"],
        "fedora": ["results-rpm", "results-rpm-again"],
        "arch": ["results-native-again"],
        "aur": ["results-aur"],
        "opensuse": ["results-opensuse"],
        "alpine": ["results-apk"],
        "void": ["results-xbps"],
        "gentoo": ["results-gentoo"],
        "nix": ["results-nix"],
        "guix": ["results-guix"],
        "solus": ["results-solus"],
        "slackware": ["results-slackware"],
        "aerynos": ["results-aerynos"],
        "appimage": ["results-appimage"],
        "flatpak": ["results"],
    },
    "command": {
        "debian": ["results-deb-commands"],
        "fedora": ["results-rpm-commands"],
        "arch": ["results-native-commands"],
        "aur": ["results-aur-commands"],
        "homebrew": ["results-brew"],
        "cargo": ["results-cargo"],
        "go": ["results-go"],
        "npm": ["results-npm"],
        "pipx": ["results-pipx"],
    },
}
VERDICTS = {
    "same": "Same places",
    "nothing": "Nothing left",
    "version": "Different versions",
    "build": "Same version, different places",
    "unknown": "Not known",
}

# Names with a random or machine-specific part: the same place at each run
VARIABLE = [
    (r"/event-sound-cache\.tdb\..*", "/event-sound-cache.tdb.*"),
    (r"/\.DCOPserver_.*", "/.DCOPserver_*"),
    # Debian's build adds unreadable characters after the name
    (r"/numptyphysics[^\w/.].*", "/numptyphysics*"),
]

# Inside the sandbox of a Flatpak, and the same place outside it. The survey
# did not look inside .local/state.
SANDBOX = {
    "config": "~/.config",
    "data": "~/.local/share",
    "cache": "~/.cache",
}
# How many names the survey kept for one folder: a full list may be cut
LISTED = 15


class Side(NamedTuple):
    """One app in one format."""

    packages: list[str]
    version: str
    places: set[str]
    known: bool  # the app ran: a place that is not there was not written


class App(NamedTuple):
    name: str
    sides: dict[str, Side]

    @property
    def known(self) -> dict[str, Side]:
        """The formats where the app ran. Flatpak is compared on its own."""
        return {
            name: side
            for name, side in self.sides.items()
            if side.known and name != "flatpak"
        }

    @property
    def places(self) -> set[str]:
        return set().union(*(side.places for side in self.known.values()))

    @property
    def verdict(self) -> str:
        """Why the places differ, or "same" or "nothing"."""
        sides = list(self.known.values())
        if len(sides) < 2:
            return "unknown"
        if not self.places:
            return "nothing"
        if all(side.places == self.places for side in sides):
            return "same"
        for one, other in combinations(sides, 2):
            if one.version == other.version and one.places != other.places:
                return "build"
        return "version"


def own(paths: set[str]) -> set[str]:
    """The places of the app itself, without those shared with other apps."""
    places = set()
    for path in paths:
        for pattern, name in VARIABLE:
            path = re.sub(pattern, name, path)
        whole = PurePosixPath(path)
        if not is_shared(path) and SHARED.isdisjoint([whole, *whole.parents]):
            places.add(path)
    return places


def from_sandbox(item: dict[str, Any]) -> set[str]:
    """What a Flatpak wrote in ~/.var/app/<id>, as if it had no sandbox."""
    places = set()
    for path in item["contents"]:
        inside = path.removeprefix(item["path"] + "/")
        for folder, outside in SANDBOX.items():
            name = inside.removeprefix(folder + "/")
            if name != inside and "/" not in name and name != "tmp":
                places.add(f"{outside}/{name}")
        # A hidden folder of the home. The others are the sandbox's own
        ignored = (*SANDBOX, ".cache", ".config", ".ld.so", ".local", "sandbox")
        if "/" not in inside and inside not in ignored:
            places.add(f"~/{inside}")
    return places


def ran(data: dict[str, Any]) -> bool:
    """Whether the app started, at least once, without an error."""
    if isinstance(data.get("commands"), list):
        tries = [
            command[way]
            for command in data["commands"]
            for way in ("alone", "help")
            if command.get(way)
        ]
    else:
        tries = data.get("runs", [data])
    # None: still running when it was stopped. The first batches did not
    # record how the app ended: they count only if it left something.
    return any(
        run["exit_code"] in (0, None) if "exit_code" in run else own(paths_of(data))
        for run in tries
    )


def paths_of(data: dict[str, Any]) -> set[str]:
    paths = set()
    for item in data["leftovers"]:
        if item["path"].startswith("~/.var/app/"):
            paths |= from_sandbox(item)
        else:
            paths.add(item["path"])
    return paths


def read_side(folders: list[str], packages: list[str], version: str) -> Side:
    """All the measures of the packages that make an app in one format."""
    places: set[str] = set()
    known = False
    for package in packages:
        for folder in folders:
            file = OUT / folder / f"{package.replace('/', '__')}.json"
            if not file.exists():
                continue
            data = json.loads(file.read_text())
            # A place seen once is a real one: Okular does not write its
            # settings at every start.
            places |= own(paths_of(data))
            cut = any(
                item["path"].startswith("~/.var/app/")
                and len(item["contents"]) >= LISTED
                for item in data["leftovers"]
            )
            known = known or (ran(data) and not cut)
    return Side(packages, version, places, known)


def read_apps(kind: str) -> list[App]:
    table = json.loads((HERE / "data" / "apps-across-formats.json").read_text())
    return [
        App(
            name,
            {
                form: read_side(FOLDERS[kind][form], packages, version)
                for form, (version, *packages) in by.items()
            },
        )
        for name, by in table[kind].items()
    ]


def percent(part: int, whole: int) -> str:
    return f"{100 * part / whole:.0f} %" if whole else "-"


def print_summary(apps: list[App], forms: list[str]) -> None:
    counts = Counter(app.verdict for app in apps)
    print(f"\n{len(apps)} apps in at least two formats\n")
    for verdict, title in VERDICTS.items():
        print(f"- {title}: {counts[verdict]}")

    # Two sides of an app that both ran, one of them leaving something:
    # do they leave exactly the same places?
    pairs: Counter[tuple[str, str]] = Counter()
    equal: Counter[tuple[str, str]] = Counter()
    ages: Counter[str] = Counter()
    ages_equal: Counter[str] = Counter()
    for app in apps:
        for one, other in combinations((f for f in forms if f in app.known), 2):
            a, b = app.sides[one], app.sides[other]
            if not a.places | b.places:
                continue
            same = a.places == b.places
            age = "same version" if a.version == b.version else "other version"
            if not a.version or not b.version:
                age = "version not known"
            pairs[one, other] += 1
            equal[one, other] += same
            ages[age] += 1
            ages_equal[age] += same
    print("\n| Two packages of an app | Pairs | Same places |\n|---|---|---|")
    for age in sorted(ages):
        print(f"| {age} | {ages[age]} | {percent(ages_equal[age], ages[age])} |")

    forms = [form for form in forms if form != "flatpak"]
    print(f"\n| | {' | '.join(forms)} |\n|---|{'---|' * len(forms)}")
    for one in forms:
        cells = []
        for other in forms:
            pair = (one, other) if (one, other) in pairs else (other, one)
            number = pairs[pair]
            cells.append(f"{percent(equal[pair], number)} ({number})" if number else "")
        print(f"| **{one}** | {' | '.join(cells)} |")


def print_odd(apps: list[App], forms: list[str]) -> None:
    """How often each format is the exception.

    Counted for the apps that at least three formats have at the same version,
    when most of them leave the same places.
    """
    seen: Counter[str] = Counter()
    odd: Counter[str] = Counter()
    for app in apps:
        versions: dict[str, list[str]] = {}
        for form, side in app.known.items():
            if side.version:
                versions.setdefault(side.version, []).append(form)
        for on in versions.values():
            sets = Counter(frozenset(app.sides[form].places) for form in on)
            usual, number = sets.most_common(1)[0]
            if len(on) < 3 or number <= len(on) / 2 or set(sets) == {frozenset()}:
                continue
            seen.update(on)
            odd.update(form for form in on if app.sides[form].places != usual)
    print("\n| Format | Apps | It alone differs |\n|---|---|---|")
    for form in forms:
        if seen[form]:
            print(f"| {form} | {seen[form]} | {percent(odd[form], seen[form])} |")


def print_flatpak(apps: list[App]) -> None:
    """The names used inside the sandbox, next to those of the other formats."""
    counts: Counter[str] = Counter()
    for app in apps:
        side = app.sides.get("flatpak")
        if side is None or not side.known or not app.known:
            continue
        outside = [
            {place for place in other.places if "/.local/state/" not in place}
            for other in app.known.values()
        ]
        if side.places in outside:
            title = "Same names" if side.places else "Nothing on either side"
        elif not side.places:
            title = "Nothing kept in the sandbox"
        elif side.places & set().union(*outside):
            title = "Some names in common"
        else:
            title = "Other names, or something in the sandbox only"
        counts[title] += 1
    print("\n| Flatpak, next to the other formats | Apps |\n|---|---|")
    for title, number in counts.most_common():
        print(f"| {title} | {number} |")


def print_table(apps: list[App]) -> None:
    """The apps that differ: what is left everywhere, and what is not."""
    for verdict in ("build", "version"):
        chosen = [app for app in apps if app.verdict == verdict]
        print(f"\n### {VERDICTS[verdict]} ({len(chosen)} apps)\n")
        print("| App | Versions | Left everywhere | Left by some only |")
        print("|---|---|---|---|")
        for app in chosen:
            versions: dict[str, list[str]] = {}
            for form, side in app.known.items():
                versions.setdefault(side.version or "?", []).append(form)
            everywhere, some = [], []
            for place in sorted(app.places):
                on = [f for f, side in app.known.items() if place in side.places]
                if len(on) == len(app.known):
                    everywhere.append(f"`{place}`")
                else:
                    some.append(f"`{place}` ({', '.join(on)})")
            shown = [f"{v} ({', '.join(on)})" for v, on in versions.items()]
            print(f"| {app.name} | {cell(shown)} | {cell(everywhere)} | {cell(some)} |")


def print_places(apps: dict[str, list[App]]) -> None:
    """For each app, where each place was seen: a start for its definition."""
    found = {
        kind: {
            app.name: {
                place: [f for f, side in app.sides.items() if place in side.places]
                for place in sorted(
                    set().union(*(s.places for s in app.sides.values()))
                )
            }
            for app in some
        }
        for kind, some in apps.items()
    }
    json.dump(found, sys.stdout, indent=0, ensure_ascii=False)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    what = parser.add_mutually_exclusive_group()
    what.add_argument("--table", action="store_true", help="the apps that differ")
    what.add_argument("--places", action="store_true", help="all the places, as JSON")
    args = parser.parse_args()
    apps = {kind: read_apps(kind) for kind in FOLDERS}
    if args.places:
        print_places(apps)
        return
    for kind, title in (("window", "Apps with a window"), ("command", "Commands")):
        print(f"\n## {title}")
        if args.table:
            print_table(apps[kind])
        else:
            print_summary(apps[kind], list(FOLDERS[kind]))
            print_odd(apps[kind], list(FOLDERS[kind]))
    if not args.table:
        print_flatpak(apps["window"])


if __name__ == "__main__":
    main()
