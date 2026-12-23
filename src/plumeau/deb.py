"""Deb backend: find configuration files left behind by removed packages.

"apt remove" uninstalls a package but keeps its configuration files
(dpkg calls them conffiles), in case it is installed again. dpkg then
records the package in the state "config-files", shown as "rc" by
"dpkg -l". Those files are leftovers until the package is purged.
"""

import os
import shlex
import shutil
import stat
import subprocess
import sys
from datetime import date
from pathlib import Path

from plumeau import _
from plumeau.model import Caution, Confidence, Residue
from plumeau.selection import shown_path

# One line per package, "<name> <status>", followed by one line per
# conffile, " <path> <checksum> [flags]" (the leading space tells them apart).
# These fields are never translated: the output is the same in every
# language, and has been since dpkg 1.17 (2014).
FORMAT = "${Package} ${db:Status-Status}\n${Conffiles}\n"

# Every state dpkg knows (man dpkg-query). Any other word means the output
# is not what we expect, e.g. from a future dpkg: stop rather than guess.
STATUSES = {
    "not-installed",
    "config-files",
    "half-installed",
    "unpacked",
    "half-configured",
    "triggers-awaited",
    "triggers-pending",
    "installed",
}

# Some packages do not let dpkg handle their configuration files, but a
# small tool named ucf, e.g. grub-pc for /etc/default/grub. ucf keeps this
# list of the files it handles, one "<package> <path>" per line.
UCF_REGISTRY = Path("/var/lib/ucf/registry")


def packages() -> list[tuple[str, str, list[Path]]] | None:
    """Return (name, status, conffiles) for each known package, None without dpkg."""
    if shutil.which("dpkg-query") is None:
        return None
    # check=True: if the command fails we stop with an error, rather than
    # report an empty or partial list as if it were the truth.
    result = subprocess.run(
        ["dpkg-query", "--show", f"--showformat={FORMAT}"],
        capture_output=True,
        text=True,
        # A path may hold bytes that are not valid UTF-8: keep them as
        # they are (as os.fsdecode does) instead of failing, so that the
        # Path still names the real file.
        errors="surrogateescape",
        check=True,
    )
    found: list[tuple[str, str, list[Path]]] = []
    for line in result.stdout.split("\n"):
        if line.startswith(" ") and found:
            # The path may hold spaces: remove the optional flag and the
            # checksum from the end, and keep everything before them.
            words = line[1:].split(" ")
            # dpkg may write both flags, "obsolete" then "remove-on-upgrade".
            while words[-1] in ("obsolete", "remove-on-upgrade"):
                words.pop()
            if len(words) < 2 or not words[0].startswith("/"):
                raise ValueError(
                    _("unexpected output of dpkg-query: {line}").format(line=line)
                )
            found[-1][2].append(Path(" ".join(words[:-1])))
        elif line:
            words = line.split(" ")
            if len(words) != 2 or words[1] not in STATUSES:
                raise ValueError(
                    _("unexpected output of dpkg-query: {line}").format(line=line)
                )
            found.append((words[0], words[1], []))
    return found


def shipped(paths: set[Path]) -> set[Path]:
    """Return those of paths that a package not removed ships as its own file.

    A package can take over a conffile of a removed package and ship it as
    a plain file, not a conffile: dpkg still lists it among the conffiles
    of the removed package, but the file now belongs to the other one, and
    deleting it would break it. (Checked with a real dpkg 1.22.)
    """
    # ${db-fsys:Files} lists every file of a package, one per line, each
    # after a space, like ${Conffiles}. One call for all packages.
    result = subprocess.run(
        ["dpkg-query", "--show", "--showformat=${db:Status-Status}\n${db-fsys:Files}"],
        capture_output=True,
        text=True,
        errors="surrogateescape",
        check=True,
    )
    # Compare text, not Path objects: the list may hold 300 000 files,
    # and making a Path of each one would take a while.
    names = {str(path) for path in paths}
    owned = set()
    status = ""
    for line in result.stdout.split("\n"):
        if line.startswith(" "):
            # A removed package still lists its own conffiles: skip it.
            if status != "config-files" and line[1:] in names:
                owned.add(Path(line[1:]))
        elif line:
            if line not in STATUSES:
                raise ValueError(
                    _("unexpected output of dpkg-query: {line}").format(line=line)
                )
            status = line
    return owned


def handled_by_ucf(installed: set[str]) -> set[Path]:
    """Return the files that ucf handles for the installed packages.

    dpkg does not know them. When a removed package had a conffile of the
    same name, e.g. grub-cloud-amd64 with /etc/default/grub, dpkg only
    remembers the removed one: the file would look like a leftover, but
    the installed package (grub-pc) uses it. (Checked on Debian 13.)
    """
    if not UCF_REGISTRY.exists():
        return set()  # ucf is not installed, or never used
    handled = set()
    text = UCF_REGISTRY.read_text(errors="surrogateescape")
    for line in text.split("\n"):
        if line:
            # maxsplit=1: the path may hold spaces.
            words = line.split(maxsplit=1)
            if len(words) != 2 or not words[1].startswith("/"):
                raise ValueError(
                    _("unexpected line in {file}: {line}").format(
                        file=UCF_REGISTRY, line=line
                    )
                )
            # The name may come with its architecture: "grub-pc:amd64".
            if words[0].split(":")[0] in installed:
                handled.add(Path(words[1]))
    return handled


def left_behind(
    found: list[tuple[str, str, list[Path]]],
) -> tuple[dict[Path, tuple[str, os.stat_result]], list[Path]]:
    """Look at the conffiles of the removed packages.

    Return the ones still there, each with its package and its details,
    and the ones we may not look at: without administrator rights, a
    folder such as /etc/sudoers.d cannot be opened, so we cannot tell
    whether the file is still in it.
    """
    # A conffile can move from one package to another. Never report a file
    # that a package still installed claims as its own.
    taken = {
        path for _, status, paths in found if status != "config-files" for path in paths
    }
    taken |= handled_by_ucf(
        {
            name
            for name, status, _paths in found
            if status not in ("config-files", "not-installed")
        }
    )
    there: dict[Path, tuple[str, os.stat_result]] = {}
    hidden: list[Path] = []
    for name, status, paths in found:
        if status != "config-files":
            continue
        for path in paths:
            # A file listed by two removed packages, e.g. the same library
            # for two architectures, is reported once.
            if path in taken or path in there or path in hidden:
                continue
            try:
                info = path.lstat()
            except PermissionError:
                hidden.append(path)
                continue
            except OSError:
                continue  # already deleted
            # Only regular files: a symbolic link may point anywhere, and
            # we never follow links.
            if stat.S_ISREG(info.st_mode):
                there[path] = (name, info)
    return there, hidden


def scan() -> list[Residue]:
    """Return the configuration files that removed packages left behind."""
    found = packages()
    # Without dpkg (e.g. on Bazzite), nothing to report (safety rule 4).
    if found is None:
        return []
    candidates, _hidden = left_behind(found)
    if not candidates:
        return []
    # Asked only when there is something to report: the list of all the
    # files of all the packages is long.
    others = shipped(set(candidates))
    residues = []
    for path, (name, info) in candidates.items():
        if path not in others:
            residues.append(
                Residue(
                    path=path,
                    size=info.st_size,
                    origin=name,
                    description=description(name),
                    reason=reason(name),
                    confidence=Confidence.CERTAIN,
                    caution=Caution.NORMAL,
                    backend="deb",
                    modified=date.fromtimestamp(info.st_mtime),
                    # dpkg installs conffiles as root in system folders
                    # such as /etc: only root may delete them.
                    needs_root=True,
                )
            )
    return residues


def description(name: str) -> str:
    return _("Configuration file of the package {name}").format(name=name)


def reason(name: str) -> str:
    return _("Package {name} was removed but its configuration was kept").format(
        name=name
    )


def unchecked() -> list[Path]:
    """Return the conffiles of removed packages that we may not look at.

    The scan cannot report them, nor say they are gone: say so to the
    user rather than let a partial list pass for a complete one.
    """
    found = packages()
    if found is None:
        return []
    _there, hidden = left_behind(found)
    if not hidden:
        return []
    others = shipped(set(hidden))
    return [path for path in hidden if path not in others]


def unchecked_hint(paths: list[Path]) -> list[str]:
    """Return what to tell the user about the files we could not check.

    The command to run as root is the one of this plumeau, with its full
    path: the AppImage file, or the "plumeau" next to the program that is
    running (plumeau or plumeau-gtk). sudo would not find it alone in
    ~/.local/bin, where pipx puts it.
    """
    if not paths:
        return []
    beside = Path(sys.argv[0]).absolute().parent / "plumeau"
    program = os.environ.get("PLUMEAU_APPIMAGE") or (
        str(beside) if beside.is_file() else shutil.which("plumeau")
    )
    command = f"sudo {shlex.quote(program or 'plumeau')} scan"
    lines = [
        _(
            "Configuration files of removed packages that could not be checked "
            "without administrator rights: {count}. To check them: {command}"
        ).format(count=len(paths), command=command)
    ]
    return lines + [f"  {shown_path(path)}" for path in paths]


def reinstall_hint(removed: list[Residue]) -> str | None:
    """Return how to install again the packages whose conffiles were removed.

    dpkg takes a missing conffile for a choice of the administrator: when
    the package is installed again, it does not put the file back, and the
    package may then fail without its configuration. The option
    --force-confmiss tells dpkg to put back the missing files.
    """
    # dict.fromkeys drops duplicates and keeps the order.
    names = " ".join(
        dict.fromkeys(r.origin for r in removed if r.backend == "deb" and r.origin)
    )
    if not names:
        return None
    return _(
        "To install {packages} again and get back the configuration files, use: "
        "sudo apt install -o Dpkg::Options::=--force-confmiss {packages}"
    ).format(packages=names)
