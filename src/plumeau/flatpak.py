"""Flatpak backend: find data left behind by uninstalled Flatpak apps.

Each Flatpak app keeps its user data in ~/.var/app/<app ID>. Uninstalling
the app does not remove that folder (unless asked with --delete-data), so
a folder there whose app is no longer installed is a leftover.
"""

import os
import re
import shutil
import subprocess
from datetime import date
from pathlib import Path

from plumeau import _
from plumeau.model import Caution, Confidence, Residue

# What Flatpak accepts as an app ID: at least three parts separated by
# periods, e.g. "org.videolan.VLC". A folder with another kind of name was
# not created by Flatpak.
APP_ID = re.compile(r"[A-Za-z_][\w-]*(\.[A-Za-z_][\w-]*){2,}", re.ASCII)

# Files that exist only inside a container (Docker, Podman, Distrobox,
# Toolbox). There, the home folder is often the real one, but "flatpak
# list" only knows the apps of the container: every app of the real system
# would look uninstalled.
CONTAINER_MARKS = [Path("/run/.containerenv"), Path("/.dockerenv")]


def installed_apps() -> set[str] | None:
    """Return the IDs of the installed Flatpak apps, None if we cannot know.

    We cannot know without Flatpak, nor inside a container.
    """
    if shutil.which("flatpak") is None or any(m.exists() for m in CONTAINER_MARKS):
        return None
    # check=True: if the command fails we stop with an error, rather than
    # believe that no app is installed and report all data as leftovers.
    result = subprocess.run(
        ["flatpak", "list", "--app", "--columns=application"],
        capture_output=True,
        text=True,
        errors="replace",  # an odd byte must not crash: the check below stops
        check=True,
    )
    # The column "application" is never translated and holds only app IDs.
    # Anything else, e.g. a header or a message from a future Flatpak,
    # means we misread the list: stop rather than report installed apps
    # as uninstalled (safety rule 4).
    apps = set(result.stdout.split())
    for app in apps:
        if not APP_ID.fullmatch(app):
            raise ValueError(
                _("unexpected output of flatpak list: {line}").format(line=app)
            )
    return apps


def scan() -> list[Residue]:
    """Return the data folders of uninstalled Flatpak apps in the user's home."""
    app_data = Path.home() / ".var" / "app"
    # Through "sudo" or "su", plumeau may run as root with HOME still set
    # to the home folder of the user. "flatpak list" would then only know
    # root's apps and the system ones: the apps that user installed for
    # themselves would look uninstalled. So only look at a folder that
    # belongs to whoever runs plumeau.
    if not app_data.is_dir() or app_data.stat().st_uid != os.getuid():
        return []
    installed = installed_apps()
    # Without Flatpak, nothing confirms that an app was uninstalled:
    # report nothing rather than guess (safety rule 4).
    if installed is None:
        return []
    residues = []
    for folder in sorted(app_data.iterdir()):
        # Skip installed apps, stray files, symbolic links, and folders
        # that Flatpak cannot have created (safety rule 4: never guess).
        if (
            folder.name in installed
            or not folder.is_dir(follow_symlinks=False)
            or not APP_ID.fullmatch(folder.name)
        ):
            continue
        size, modified = _measure(folder)
        residues.append(
            Residue(
                path=folder,
                size=size,
                origin=folder.name,
                description=_("Data of the Flatpak app {app}").format(app=folder.name),
                reason=_("Flatpak app {app} is no longer installed").format(
                    app=folder.name
                ),
                confidence=Confidence.CERTAIN,
                caution=Caution.NORMAL,
                backend="flatpak",
                modified=modified,
                needs_root=False,
            )
        )
    return residues


def _measure(folder: Path) -> tuple[int, date]:
    """Return the total size of the files in folder and their latest change."""
    size = 0
    latest = folder.lstat().st_mtime
    # walk() does not follow symbolic links, so we never count files that
    # live outside the folder. By default it skips a subfolder it cannot
    # read, without a word: the size shown before removing would then be
    # too small (safety rule 5). Stop with the error instead.
    for directory, _subfolders, files in folder.walk(on_error=_stop):
        for name in files:
            info = (directory / name).lstat()
            size += info.st_size
            latest = max(latest, info.st_mtime)
    return size, date.fromtimestamp(latest)


def _stop(error: OSError) -> None:
    """Make walk() stop on an error, instead of skipping a folder."""
    raise error
