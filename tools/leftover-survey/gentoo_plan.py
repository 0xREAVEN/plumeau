#!/usr/bin/env python3
"""Which built packages does each Gentoo app need? Runs in a Gentoo container.

    gentoo_plan.py plan PACKAGES_INDEX [SOURCES] < apps.txt > plan.json
    gentoo_plan.py sources PACKAGES_INDEX > SOURCES
                                         the packages with no build, in the
                                         format of the index

One app per line; several packages on a line are planned together.

emerge itself cannot answer for all the apps: Gentoo's package host offers
several builds of the same package, made with different options (USE flags),
and emerge only accepts those that match the options of the machine. This
script picks, for each dependency, a build that satisfies the packages that
need it, whatever the options of this machine.

It then checks its own answer: every shared library that a chosen program
needs must be in a chosen or already installed package ("missing_libraries"
in the output is expected to be empty).
"""

import functools
import json
import os
import sys
from collections import defaultdict
from collections.abc import Iterator
from typing import Any

# Portage (Gentoo's package manager) is only there inside the container
import portage
from portage.dep import Atom, check_required_use, match_from_list, use_reduce
from portage.versions import _pkg_str, vercmp

INSTALLED = "/var/db/pkg"
# What must be there when the package runs...
RUN_KEYS = ("RDEPEND", "PDEPEND", "IDEPEND")
# ... and what it takes to compile it
BUILD_KEYS = ("DEPEND", "BDEPEND")


class Build:
    """One built package, from the host's index or already installed."""

    def __init__(self, data: dict[str, str]) -> None:
        slot = data.get("SLOT", "0")
        self.cpv = _pkg_str(data["CPV"], slot=slot)
        self.name: str = self.cpv.cp  # "category/package"
        self.version: str = self.cpv.version
        # Two versions in different slots can be installed side by side
        self.slot, _, self.subslot = slot.partition("/")
        self.key = (self.name, self.slot)
        self.use = frozenset(data.get("USE", "").split())
        self.known_use = {flag.lstrip("+-") for flag in data.get("IUSE", "").split()}
        self.path = data.get("PATH", "")  # empty for a package to compile
        keys = RUN_KEYS if self.path else (*BUILD_KEYS, *RUN_KEYS)
        self.depend = " ".join(data.get(key, "") for key in keys)
        self.size = int(data.get("SIZE") or 0)
        self.time = int(data.get("BUILD_TIME") or 0)
        self.needs = libraries(data.get("REQUIRES", ""))
        self.provides = libraries(data.get("PROVIDES", ""))


def libraries(text: str) -> set[str]:
    """The 64-bit ones of "x86_32: liba.so.1 x86_64: liba.so.1 libb.so.2"."""
    found: set[str] = set()
    abi = ""
    for word in text.split():
        if word.endswith(":"):
            abi = word
        elif abi == "x86_64:":
            found.add(word)
    return found


def compare(a: Build, b: Build) -> int:
    """Best build first: newest version, then the closest to a usual desktop."""

    def rank(build: Build) -> tuple[bool, bool, bool, int, int]:
        return (
            "selinux" not in build.use,  # a hardened server
            "elogind" not in build.use,  # a system without systemd
            "abi_x86_32" not in build.use,  # 32-bit copies of the libraries
            len(build.use),
            build.time,
        )

    newer: int = vercmp(b.version, a.version) or 0
    return newer or (rank(b) > rank(a)) - (rank(b) < rank(a))


def read_index(path: str) -> dict[str, list[Build]]:
    """The builds of each package, the best first."""
    builds: dict[str, list[Build]] = defaultdict(list)
    with open(path, encoding="utf-8") as file:
        entries = file.read().split("\n\n")[1:]  # the first one is the header
    if os.path.exists(f"{path}.built"):  # compiled by survey_gentoo.py
        with open(f"{path}.built", encoding="utf-8") as file:
            entries += file.read().split("\n\n")
    for entry in entries:
        data = dict(line.split(": ", 1) for line in entry.split("\n") if ": " in line)
        if "CPV" in data:
            build = Build(data)
            builds[build.name].append(build)
    for several in builds.values():
        several.sort(key=functools.cmp_to_key(compare))
    return builds


def read_installed() -> dict[tuple[str, str], Build]:
    found = {}
    for category in os.listdir(INSTALLED):
        for package in os.listdir(f"{INSTALLED}/{category}"):
            data = {"CPV": f"{category}/{package}", "PATH": "installed"}
            for key in ("SLOT", "USE", "IUSE", "REQUIRES", "PROVIDES", *RUN_KEYS):
                try:
                    with open(f"{INSTALLED}/{category}/{package}/{key}") as file:
                        data[key] = " ".join(file.read().split())
                except FileNotFoundError:
                    pass  # an empty value has no file
            build = Build(data)
            found[build.key] = build
    return found


def satisfies(build: Build, atom: Any, any_version: bool = False) -> bool:
    """Is this build what the dependency asks for (slot, version, options)?"""
    if atom.slot and atom.slot != build.slot:
        return False
    if any_version:
        return True
    if atom.sub_slot and atom.slot_operator != "=" and atom.sub_slot != build.subslot:
        return False
    if not match_from_list(atom.without_use if atom.use else atom, [build.cpv]):
        return False
    if atom.use:
        # "missing_enabled": flags to count as on when the package has no such flag
        for flag in atom.use.enabled:
            default = flag not in build.known_use and flag in atom.use.missing_enabled
            if flag not in build.use and not default:
                return False
        for flag in atom.use.disabled:
            default = flag not in build.known_use and flag in atom.use.missing_enabled
            if flag in build.use or default:
                return False
    return True


@functools.cache
def dependencies(text: str, use: frozenset[str]) -> list[Any]:
    """Nested lists of dependencies; ["||", a, b] means "a or b"."""
    parsed: list[Any] = use_reduce(
        text, uselist=use, opconvert=True, token_class=Atom, eapi="8"
    )
    return parsed


class Plan:
    """What to install for one app, dependencies first."""

    def __init__(
        self,
        builds: dict[str, list[Build]],
        installed: dict[tuple[str, str], Build],
    ) -> None:
        self.builds = builds
        self.installed = installed
        self.chosen: dict[tuple[str, str], Build] = {}
        self.asked: dict[tuple[str, str], list[Any]] = defaultdict(list)
        self.order: list[Build] = []
        self.problems: list[str] = []

    def result(self) -> list[Build]:
        # a build can have been replaced by another one on the way
        return [build for build in self.order if self.chosen[build.key] is build]

    def present(self, atom: Any) -> list[Build]:
        there = {**self.installed, **self.chosen}
        return [build for build in there.values() if build.name == atom.cp]

    def is_present(self, atom: Any) -> bool:
        return any(satisfies(build, atom) for build in self.present(atom))

    def is_available(self, atom: Any) -> bool:
        return self.is_present(atom) or any(
            satisfies(build, atom) for build in self.builds.get(atom.cp, ())
        )

    def require(self, atom: Any) -> None:
        if atom.blocker:  # "must not be installed"
            return
        present = self.present(atom)
        for build in present:
            if satisfies(build, atom):
                self.asked[build.key].append(atom)
                return
        candidates = [b for b in self.builds.get(atom.cp, ()) if satisfies(b, atom)]
        if not candidates:
            if present:
                self.problems.append(f"kept another version for {atom}")
                return
            candidates = [
                b for b in self.builds.get(atom.cp, ()) if satisfies(b, atom, True)
            ]
            if not candidates:
                self.problems.append(f"no build for {atom}")
                return
            self.problems.append(f"another version or options for {atom}")
        # also what the packages before this one asked, when a build has it all
        best = [
            b for b in candidates if all(satisfies(b, a) for a in self.asked[b.key])
        ]
        if not best:
            self.problems.append(f"conflict on {atom}")
        self.choose((best or candidates)[0], atom)

    def choose(self, build: Build, atom: Any) -> None:
        self.chosen[build.key] = build
        self.asked[build.key].append(atom)
        self.follow(dependencies(build.depend, build.use), build)
        self.order.append(build)

    def follow(self, depends: list[Any], parent: Build) -> None:
        if depends and depends[0] == "||":
            self.follow_one(
                [d if isinstance(d, list) else [d] for d in depends[1:]], parent
            )
            return
        for depend in depends:
            if isinstance(depend, list):
                self.follow(depend, parent)
            else:
                self.require(for_parent(depend, parent))

    def follow_one(self, choices: list[list[Any]], parent: Build) -> None:
        """One choice is enough: what is there already, else what exists."""
        for test in (self.is_present, self.is_available):
            for choice in choices:
                if all(atom.blocker or test(atom) for atom in flatten(choice, parent)):
                    self.follow(choice, parent)
                    return
        if choices:
            self.follow(choices[0], parent)

    def missing_libraries(self) -> list[str]:
        there = {**self.installed, **self.chosen}
        provided = set().union(*(build.provides for build in there.values()))
        return sorted(
            f"{build.cpv}: {library}"
            for build in self.result()
            for library in build.needs - provided
        )


def for_parent(atom: Any, parent: Build) -> Any:
    """Some options depend on those of the parent: [ssl?] is [ssl] if it has ssl."""
    if atom.use and atom.use.conditional:
        return atom.evaluate_conditionals(parent.use)
    return atom


def flatten(depends: list[Any], parent: Build) -> Iterator[Any]:
    for depend in depends:
        if isinstance(depend, list):
            yield from flatten(depend, parent)
        elif depend != "||":
            yield for_parent(depend, parent)


def print_sources(index: str) -> None:
    """The newest version of every package that has no build, with its options."""
    built = read_index(index)
    tree = portage.db[portage.root]["porttree"].dbapi
    settings = portage.config(clone=portage.settings)
    keys = ("SLOT", "IUSE", *RUN_KEYS, *BUILD_KEYS)
    for name in tree.cp_all():
        versions = {}
        for cpv in tree.cp_list(name):
            keywords = tree.aux_get(cpv, ["KEYWORDS"])[0].split()
            if {"amd64", "~amd64"} & set(keywords):
                versions[cpv] = "amd64" in keywords
        if name in built or not versions:
            continue
        stable = [cpv for cpv, is_stable in versions.items() if is_stable]
        cpv = (stable or list(versions))[-1]
        settings.setcpv(cpv, mydb=tree)
        use = choose_use(settings, *tree.aux_get(cpv, ["IUSE", "REQUIRED_USE"]))
        restrict = use_reduce(
            tree.aux_get(cpv, ["RESTRICT"])[0], uselist=use or [], flat=True
        )
        if use is None or "fetch" in restrict:
            continue  # impossible options, or files to download by hand
        size = sum(tree.getfetchsizes(cpv, useflags=use).values())
        print(f"\nCPV: {cpv}\nUSE: {' '.join(use)}\nSIZE: {size}")
        for key, value in zip(keys, tree.aux_get(cpv, keys), strict=True):
            print(f"{key}: {value}")


def choose_use(settings: Any, iuse: str, required: str) -> list[str] | None:
    """Gentoo's default options, or an older Python if the package needs one."""
    use: list[str] = settings["PORTAGE_USE"].split()
    others = [flag for flag in use if not flag.startswith("python_")]
    choices = [use]
    for version in ("3_13", "3_12"):
        older = [
            f"python_single_target_python{version}",
            f"python_targets_python{version}",
        ]
        choices.append(others + [flag for flag in older if flag in iuse])
    for choice in choices:
        if not required or check_required_use(required, choice, lambda flag: True):
            return choice
    return None


def main() -> None:
    mode, index = sys.argv[1:3]
    if mode == "sources":
        print_sources(index)
        return
    builds = read_index(index)
    if sys.argv[3:]:
        for name, sources in read_index(sys.argv[3]).items():
            builds.setdefault(name, []).extend(sources)
    installed = read_installed()
    plans = {}
    for name in sys.stdin.read().splitlines():
        plan = Plan(builds, installed)
        for atom in name.split():
            plan.require(Atom(atom))
        packages = plan.result()
        there = plan.present(Atom(name.split()[0]))
        plans[name] = {
            # the app itself; it can already be in the image, for other apps' needs
            "app": f"={there[-1].cpv}" if there else None,
            "paths": [build.path for build in packages if build.path],
            # those that do not replace a package of the image: to remove at the end
            "added": [f"={b.cpv}" for b in packages if b.key not in installed],
            "size": sum(build.size for build in packages),
            # what to compile, dependencies first, with which options
            "compile": [[f"={b.cpv}", *sorted(b.use)] for b in packages if not b.path],
            "problems": plan.problems,
            "missing_libraries": plan.missing_libraries(),
        }
    json.dump(plans, sys.stdout, indent=1)


if __name__ == "__main__":
    main()
