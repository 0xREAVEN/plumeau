"""Deb backend: find configuration files left behind by removed packages.

"apt remove" uninstalls a package but keeps its configuration files
(dpkg calls them conffiles), in case it is installed again. dpkg then
records the package in the state "config-files", shown as "rc" by
"dpkg -l". Those files are leftovers until the package is purged.
"""

import shutil
import stat
import subprocess
from datetime import date
from pathlib import Path

from plumeau import _
from plumeau.model import Caution, Confidence, Residue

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
            if words[-1] in ("obsolete", "remove-on-upgrade"):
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


def scan() -> list[Residue]:
    """Return the configuration files that removed packages left behind."""
    found = packages()
    # Without dpkg (e.g. on Bazzite), nothing to report (safety rule 4).
    if found is None:
        return []
    # A conffile can move from one package to another. Never report a file
    # that a package still installed claims as its own.
    taken = {
        path for _, status, paths in found if status != "config-files" for path in paths
    }
    residues = []
    for name, status, paths in found:
        if status != "config-files":
            continue
        for path in paths:
            if path in taken:
                continue
            # Also avoids reporting twice a file listed by two removed
            # packages, e.g. the same library for two architectures.
            taken.add(path)
            try:
                info = path.lstat()
            except OSError:
                continue  # already deleted, or unreadable without root
            # Only regular files: a symbolic link may point anywhere, and
            # we never follow links.
            if not stat.S_ISREG(info.st_mode):
                continue
            residues.append(
                Residue(
                    path=path,
                    size=info.st_size,
                    origin=name,
                    description=_("Configuration file of the package {name}").format(
                        name=name
                    ),
                    reason=_(
                        "Package {name} was removed but its configuration was kept"
                    ).format(name=name),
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
