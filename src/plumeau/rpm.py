"""Rpm backend: find configuration files left behind by removed packages.

Fedora and Bazzite both use rpm, but they remove packages differently.
What each one leaves was measured, not guessed (see docs/rpm.md):

- Fedora (dnf, rpm): removing a package deletes its configuration files,
  except the ones the user changed. rpm keeps those under the name
  <file>.rpmsave. An update may also leave <file>.rpmnew, the new default
  that rpm did not dare to put in place of the user's version. Once the
  package is gone, rpm no longer knows which package they came from.

- Bazzite, Silverblue, CoreOS (rpm-ostree): the system is an image. A
  package added on top ("rpm-ostree install") and later removed leaves,
  after the reboot, the configuration files the user changed in /etc,
  under their own name. The previous image, kept for rollback, still
  knows which package owned them.
"""

import json
import os
import shutil
import stat
import subprocess
from datetime import date
from pathlib import Path

from plumeau import _
from plumeau.model import Caution, Confidence, Residue

# Where configuration files live, and where an image-based system keeps
# the default version of /etc that comes with the current image.
ETC = Path("/etc")
USR_ETC = Path("/usr/etc")
# This file exists only on a system booted from an image (rpm-ostree).
OSTREE_BOOTED = Path("/run/ostree-booted")
# Where the images are unpacked: <DEPLOY>/<osname>/deploy/<checksum>.<serial>
DEPLOY = Path("/ostree/deploy")

# One line per file of every package: "<name>\t<flags>\t<path>".
# "=NAME" repeats the package name on each line; in the flags, "c" marks
# a configuration file. The path comes last, so a tab inside it is kept.
FORMAT = "[%{=NAME}\t%{FILEFLAGS:fflags}\t%{FILENAMES}\n]"

# The names rpm gives to the copies it leaves next to a configuration file.
SUFFIXES = (".rpmsave", ".rpmnew")


def files(root: Path | None = None) -> list[tuple[str, str, Path]]:
    """Return (package, flags, path) for each file that rpm knows.

    With root, read the rpm database of the system unpacked there (an
    older image) instead of the running one.
    """
    command = ["rpm", "--query", "--all", f"--queryformat={FORMAT}"]
    if root is not None:
        command[1:1] = ["--root", str(root)]
    # check=True: if rpm fails we stop with an error, rather than believe
    # that no package owns anything and report files that are in use.
    # surrogateescape: a file name may hold bytes that are not valid UTF-8,
    # keep them as they are (see deb.py).
    result = subprocess.run(
        command, capture_output=True, text=True, errors="surrogateescape", check=True
    )
    found = []
    # Not splitlines(): it also cuts at rarer characters, which a file name
    # may hold, e.g. U+2028.
    for line in result.stdout.split("\n"):
        if line:
            name, flags, path = line.split("\t", 2)
            found.append((name, flags, Path(path)))
    return found


def older_images() -> list[Path]:
    """Return the folders of the images older than the running one.

    rpm-ostree lists the images in boot order: the one staged for the next
    boot (if any), the running one ("booted"), then the older ones kept
    for rollback. Only the older ones tell what was removed: a staged one
    holds packages that are not installed yet.
    """
    result = subprocess.run(
        ["rpm-ostree", "status", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    images = json.loads(result.stdout)["deployments"]
    booted = [image["booted"] for image in images].index(True)
    return [
        DEPLOY / image["osname"] / "deploy" / f"{image['checksum']}.{image['serial']}"
        for image in images[booted + 1 :]
    ]


def removed_with_image(
    current: list[tuple[str, str, Path]],
) -> dict[Path, str]:
    """Return the configuration files of packages that only an older image has.

    Each path comes with its package. The file may be gone: on Bazzite,
    only the ones the user changed stay. Empty on a system without images.
    """
    if not OSTREE_BOOTED.exists():
        return {}
    installed = {name for name, _flags, _path in current}
    taken = {path for _name, _flags, path in current}
    found: dict[Path, str] = {}
    for image in older_images():
        for name, flags, path in files(image):
            if (
                "c" in flags
                and name not in installed
                and path not in taken
                and path.is_relative_to(ETC)
                # If the current image ships its own version of this file,
                # it belongs to the image, not to the removed package.
                and not os.path.lexists(USR_ETC / path.relative_to(ETC))
            ):
                found.setdefault(path, name)  # once, even if two images own it
    return found


def residue(path: Path, origin: str | None) -> Residue | None:
    """Describe a leftover configuration file, None if it is not a plain file."""
    try:
        info = path.lstat()
    except OSError:
        return None  # already deleted, or unreadable without root
    # Only regular files: a symbolic link may point anywhere, and we never
    # follow links.
    if not stat.S_ISREG(info.st_mode):
        return None
    if origin is not None:
        description = _("Configuration file of the package {name}").format(name=origin)
        reason = _("Package {name} was removed but its configuration was kept")
        reason = reason.format(name=origin)
        # The previous image confirms which package owned it.
        confidence = Confidence.CERTAIN
    else:
        original = path.with_suffix("")
        if path.suffix == ".rpmsave":
            description = _("Changed copy of {path}, kept by rpm").format(path=original)
        else:
            description = _("Unused new version of {path}, left by rpm").format(
                path=original
            )
        reason = _(
            "No installed package owns {path} any more, "
            "and rpm does not record which package it came from"
        ).format(path=original)
        # The origin is unknown (safety rule 4): never pre-selected.
        confidence = Confidence.UNCERTAIN
    return Residue(
        path=path,
        size=info.st_size,
        origin=origin,
        description=description,
        reason=reason,
        confidence=confidence,
        caution=Caution.NORMAL,
        backend="rpm",
        modified=date.fromtimestamp(info.st_mtime),
        # rpm installs configuration files as root in /etc: only root may
        # delete them.
        needs_root=True,
    )


def scan() -> list[Residue]:
    """Return the configuration files that removed packages left behind."""
    # Without rpm (e.g. on Debian), nothing to report (safety rule 4).
    if shutil.which("rpm") is None:
        return []
    current = files()
    # rpm can be installed on Debian too, with no package in its database:
    # then every file would look abandoned.
    if not current:
        return []
    # Never report a file that an installed package owns.
    taken = {path for _name, _flags, path in current}

    # Bazzite: configuration files of packages that the older image had
    # and the running one no longer has.
    removed = removed_with_image(current)
    residues = [r for path, name in removed.items() if (r := residue(path, name))]

    # Fedora: copies made by rpm whose file no installed package owns.
    # os.walk skips the folders we may not read, and never follows links.
    for folder, _subfolders, names in os.walk(ETC):
        for filename in sorted(names):
            path = Path(folder) / filename
            if path.suffix not in SUFFIXES or path in taken or path in removed:
                continue
            if path.with_suffix("") in taken:
                continue  # its package is still installed: not a leftover
            found = residue(path, None)
            if found is not None:
                residues.append(found)
    return residues


def unchecked() -> list[Path]:
    """Return the files of removed packages that we may not look at.

    Same as deb.unchecked(), for Bazzite: the older image names the file,
    but it is in a folder that only root can open.
    """
    if shutil.which("rpm") is None or not OSTREE_BOOTED.exists():
        return []
    hidden = []
    for path in removed_with_image(files()):
        try:
            path.lstat()
        except PermissionError:
            hidden.append(path)
        except OSError:
            pass  # already deleted
    return hidden
