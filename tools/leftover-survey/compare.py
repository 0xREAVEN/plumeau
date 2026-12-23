#!/usr/bin/env python3
"""Does an app leave the same places on Debian, Fedora and Arch?

    compare.py [--table]     summary, or the list of apps that differ (Markdown)

Reads the results in out/ (see data/README.md) and data/apps-across-distros.json,
which says which packages are the same app. Findings: ACROSS-DISTROS.md.

out/results-*-again hold a second measure of the doubtful packages.
"""

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path, PurePosixPath
from typing import Any, NamedTuple

from survey import OUT, cell
from survey_native import DISTROS, is_shared

HERE = Path(__file__).parent
# plumeau's own list of places that belong to no single app (safety rule 8)
sys.path.insert(0, str(HERE.parent.parent / "tests"))
from test_app_definitions import SHARED

ORDER = ("debian", "fedora", "arch")
VERDICTS = {
    "same": "Same places",
    "nothing": "Nothing left",
    "version": "Different versions",
    "build": "Same version, different places",
    "crash": "Not known: it crashed on one side",
}

# Names with a random or machine-specific part: the same place at each run
VARIABLE = [
    (r"/event-sound-cache\.tdb\..*", "/event-sound-cache.tdb.*"),
    (r"/\.DCOPserver_.*", "/.DCOPserver_*"),
    # Debian's build adds unreadable characters after the name
    (r"/numptyphysics[^\w/.].*", "/numptyphysics*"),
]


class Side(NamedTuple):
    """One app on one distribution."""

    package: str
    version: str
    places: set[str]
    failed: bool  # the app stopped with an error: places may be missing


class App(NamedTuple):
    name: str
    sides: dict[str, Side]

    @property
    def places(self) -> set[str]:
        return set().union(*(side.places for side in self.sides.values()))

    @property
    def verdict(self) -> str:
        """Why the places differ, or "same" or "nothing".

        An app that crashed proves nothing about the places it lacks, so it
        is left out when it is the only one that differs.
        """
        if not self.places:
            return "nothing"
        if all(side.places == self.places for side in self.sides.values()):
            return "same"
        ran = [side for side in self.sides.values() if not side.failed]
        if len({frozenset(side.places) for side in ran}) < 2:
            return "crash"
        for one in ran:
            for other in ran:
                if one.version == other.version and one.places != other.places:
                    return "build"
        return "version"


def own_places(data: dict[str, Any]) -> set[str]:
    """What the app left, without the places shared with other apps."""
    places = set()
    for item in data["leftovers"]:
        path = item["path"]
        for pattern, name in VARIABLE:
            path = re.sub(pattern, name, path)
        if not is_shared(path) and PurePosixPath(path) not in SHARED:
            places.add(path)
    return places


def read_side(distro: str, package: str, version: str) -> Side:
    """Results of a package, first measure and second one (if any) together."""
    folder = DISTROS[distro].results
    runs = [
        json.loads(file.read_text())
        for file in (
            OUT / folder / f"{package}.json",
            OUT / f"{folder}-again" / f"{package}.json",
        )
        if file.exists()
    ]
    # A place seen once is a real one: Okular does not write its settings
    # at every start.
    places = set().union(*(own_places(run) for run in runs))
    # The first batches did not record how the app ended
    ends = [run["exit_code"] for run in runs if "exit_code" in run]
    return Side(package, version, places, bool(ends) and all(ends))


def read_apps() -> list[App]:
    table = json.loads((HERE / "data" / "apps-across-distros.json").read_text())
    return [
        App(name, {distro: read_side(distro, *found) for distro, found in by.items()})
        for name, by in table.items()
    ]


def print_summary(apps: list[App]) -> None:
    """How many apps give each verdict, for each group of distributions."""
    counts: dict[str, Counter[str]] = {}
    for app in apps:
        group = " + ".join(d for d in ORDER if d in app.sides)
        counts.setdefault(group, Counter())[app.verdict] += 1
    print(f"| On | Apps | {' | '.join(VERDICTS.values())} |")
    print("|---|" + "---|" * (len(VERDICTS) + 1))
    for group in sorted(counts, key=lambda g: (-g.count("+"), g)):
        numbers = " | ".join(str(counts[group][verdict]) for verdict in VERDICTS)
        print(f"| {group} | {counts[group].total()} | {numbers} |")


def print_table(apps: list[App]) -> None:
    """The apps that differ: what is left everywhere, and what is not."""
    for verdict in ("build", "version", "crash"):
        chosen = [app for app in apps if app.verdict == verdict]
        print(f"\n## {VERDICTS[verdict]} ({len(chosen)} apps)\n")
        print("| App | Debian | Fedora | Arch | Left everywhere | Left on some only |")
        print("|---|---|---|---|---|---|")
        for app in chosen:
            versions = [
                f"{side.version}{' (stopped)' if side.failed else ''}"
                if (side := app.sides.get(distro))
                else "-"
                for distro in ORDER
            ]
            everywhere, some = [], []
            for place in sorted(app.places):
                on = [
                    d for d in ORDER if d in app.sides and place in app.sides[d].places
                ]
                if len(on) == len(app.sides):
                    everywhere.append(f"`{place}`")
                else:
                    some.append(f"`{place}` ({', '.join(on)})")
            cells = [app.name, *versions, cell(everywhere), cell(some)]
            print(f"| {' | '.join(cells)} |")


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    parser.add_argument(
        "--table", action="store_true", help="list the apps that differ"
    )
    apps = read_apps()
    (print_table if parser.parse_args().table else print_summary)(apps)


if __name__ == "__main__":
    main()
