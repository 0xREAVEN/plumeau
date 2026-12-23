"""Flatpak backend: find data left behind by uninstalled Flatpak apps.

Each Flatpak app keeps its user data in ~/.var/app/<app ID>. Uninstalling
the app does not remove that folder (unless asked with --delete-data), so
a folder there whose app is not installed is probably a leftover.

Only probably: Flatpak tells which apps are installed, not which ones were
uninstalled. After installing the system again and keeping /home, the
folders are there before their apps are back. So this data is reported as
"likely", and never selected in advance.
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

# Flatpak creates these folders in ~/.var/app/<app ID> each time it starts
# the app, before anything else.
CREATED_AT_START = ("cache", "config", "data")

# Files that exist only inside a container (Docker, Podman, Distrobox,
# Toolbox). There, the home folder is often the real one, but "flatpak
# list" only knows the apps of the container: every app of the real system
# would look uninstalled.
CONTAINER_MARKS = [Path("/run/.containerenv"), Path("/.dockerenv")]


def installed_apps() -> set[str] | None:
    """Return the IDs of the installed Flatpak apps, None if we cannot know.

    The former IDs of renamed apps are included: their data is still in use.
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
    return apps | former_ids()


def former_ids() -> set[str]:
    """Return the IDs that the installed Flatpak apps had before a rename.

    When an app is renamed, "flatpak update" installs it under its new ID
    and removes the old one. Its data stays in the folder named after the
    old ID until the app is next started: Flatpak then moves it. Until
    then, that folder looks like a leftover, but the app still needs it.

    No flatpak command shows the old IDs. Flatpak keeps them in a small
    binary file named "deploy", next to the files of each app.
    """
    # Prints the folder of each system-wide installation, one per line.
    result = subprocess.run(
        ["flatpak", "--installations"],
        capture_output=True,
        text=True,
        errors="surrogateescape",  # keep an odd byte in a path as it is
        check=True,
    )
    installations = [Path(line) for line in result.stdout.splitlines()]
    # The user's own installation is not in that list. Flatpak finds it
    # through these same variables.
    data_home = os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share"
    user_dir = os.environ.get("FLATPAK_USER_DIR") or Path(data_home) / "flatpak"
    installations.append(Path(user_dir))

    ids = set()
    for installation in installations:
        # app/<app ID>/<architecture>/<branch>/active/deploy
        for deploy in installation.glob("app/*/*/*/active/deploy"):
            # In this file each text ends with a zero byte, so splitting on
            # it gives every text whole. We keep all that look like an app
            # ID: at worst, a real leftover is not reported.
            for text in deploy.read_bytes().split(b"\0"):
                name = text.decode(errors="replace")
                if APP_ID.fullmatch(name):
                    ids.add(name)
    return ids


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
            or not _was_started(folder)
        ):
            continue
        size, modified, complete = _measure(folder)
        reason = _("Flatpak app {app} is not installed on this system").format(
            app=folder.name
        )
        if not complete:
            # Safety rule 5: never show too small a size without saying so.
            reason += " " + _(
                "(some of its folders cannot be read: it takes more space than shown)"
            )
        residues.append(
            Residue(
                path=folder,
                size=size,
                origin=folder.name,
                description=_("Data of the Flatpak app {app}").format(app=folder.name),
                reason=reason,
                # Not CERTAIN: the app may only be missing for now, see the
                # top of this file.
                confidence=Confidence.LIKELY,
                caution=Caution.NORMAL,
                backend="flatpak",
                modified=modified,
                needs_root=False,
            )
        )
    return residues


def _was_started(folder: Path) -> bool:
    """Tell whether the app that this folder is named after ever ran.

    Other programs create such folders for apps that were never installed.
    At the first login, KDE Plasma prepares one for each web browser it
    knows, and Bazzite gives every new user one for virt-manager. Calling
    them leftovers would be a guess (safety rule 4).
    """
    return all((folder / name).is_dir() for name in CREATED_AT_START)


def _measure(folder: Path) -> tuple[int, date, bool]:
    """Return the total size of the files in folder and their latest change.

    The last value is False if some subfolders could not be read: the
    real size is then larger.
    """
    refused: list[OSError] = []

    def on_error(error: OSError) -> None:
        # Without this function, walk() skips a subfolder it cannot read
        # without a word. One closed folder must not stop the whole scan,
        # but any other error, e.g. a failing disk, does.
        if not isinstance(error, PermissionError):
            raise error
        refused.append(error)

    size = 0
    latest = folder.lstat().st_mtime
    # walk() does not follow symbolic links, so we never count files that
    # live outside the folder.
    for directory, _subfolders, files in folder.walk(on_error=on_error):
        for name in files:
            info = (directory / name).lstat()
            size += info.st_size
            latest = max(latest, info.st_mtime)
    return size, date.fromtimestamp(latest), not refused
