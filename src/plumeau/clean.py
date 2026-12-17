"""Remove the leftovers the user selected. Only this module removes files.

Two cases (safety rules 6 and 7):

- Files of the user, e.g. in ~/.var/app, go to the trash, as with "Move to
  Trash" in the file manager: the user can get them back.
- System files, e.g. in /etc, need administrator rights. They are handed
  to "plumeau.system", run as root through pkexec, which asks for the
  password at that moment only, backs them up, then deletes them.

check_as_root() also asks root, but only to read: to look into folders
that the user's account cannot open.

Without the Debian package, root runs plumeau from where it is installed
(a pipx folder, an AppImage), which the user's account can change: a
program that had already taken over that account could then become root
at the next password. With the package, root runs /usr/libexec/plumeau-system.
"""

import errno
import os
import subprocess
import sys
from dataclasses import replace
from datetime import datetime
from itertools import count
from pathlib import Path
from urllib.parse import quote

from plumeau import _, deb
from plumeau.model import Residue, from_json
from plumeau.selection import shown_path

# The program that the Debian package installs to remove system files as
# root (see packaging/deb/plumeau-system).
HELPER = Path("/usr/libexec/plumeau-system")


def trash(path: Path) -> None:
    """Move a file or folder to the user's trash.

    Follows the freedesktop.org trash specification, the one GNOME and KDE
    use: the item goes to Trash/files, and a small Trash/info file
    remembers where it came from, so that "Restore" works.
    Raise OSError if it cannot be moved (it is then left untouched).
    """
    data = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share")
    files, info = data / "Trash" / "files", data / "Trash" / "info"
    # 0o700: only the user may read the trash, as the specification asks.
    (data / "Trash").mkdir(mode=0o700, parents=True, exist_ok=True)
    files.mkdir(exist_ok=True)
    info.mkdir(exist_ok=True)

    # Find a free name: "vlc", then "vlc.2", "vlc.3"... Creating the info
    # file with O_EXCL fails if it exists, so two programs trashing at the
    # same time cannot pick the same name.
    for number in count(1):
        name = path.name if number == 1 else f"{path.name}.{number}"
        info_file = info / f"{name}.trashinfo"
        # lexists: a broken symbolic link in the trash also takes the name.
        if os.path.lexists(files / name):
            continue
        try:
            descriptor = os.open(info_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL)
            break
        except FileExistsError:
            continue
    with os.fdopen(descriptor, "w") as stream:
        stream.write(
            "[Trash Info]\n"
            # fsencode: the bytes of the name, even those that are not
            # valid UTF-8, which quote() could not encode as text.
            f"Path={quote(os.fsencode(path))}\n"
            f"DeletionDate={datetime.now():%Y-%m-%dT%H:%M:%S}\n"
        )
    try:
        # A rename moves without copying. It fails if the trash is on
        # another disk: then we stop rather than delete for good.
        os.rename(path, files / name)
    except OSError:
        info_file.unlink()
        raise


def notes(selected: list[Residue], backup: Path | None) -> list[str]:
    """Return what to tell the user once the selection was removed.

    backup is the archive of the system files, or None if there was none.
    """
    lines = []
    if any(not r.needs_root for r in selected):
        # A file in the trash still takes its space on the disk: say so,
        # rather than let the user believe the space is already free.
        lines.append(
            _("Items moved to the trash still take disk space until you empty it.")
        )
    if backup is not None:
        lines += [
            _("Backup of the system files: {path}").format(path=backup),
            # tar saved the paths without their leading "/" (etc/vlc/vlcrc):
            # extracting from "/" puts each file back where it was.
            _("To put them back: sudo tar -xzf {path} -C /").format(path=backup),
        ]
        hint = deb.reinstall_hint([r for r in selected if r.needs_root])
        if hint:
            lines.append(hint)
    return lines


def clean(selected: list[Residue]) -> tuple[list[str], Path | None]:
    """Remove the selected leftovers.

    Return the errors (empty when all went well) and the backup archive
    of the system files, if there were any.
    """
    errors = []
    for residue in selected:
        if not residue.needs_root:
            try:
                trash(residue.path)
            except OSError as error:
                reason = error.strerror or str(error)
                if error.errno == errno.EXDEV:
                    # The trash is in the home folder, on one disk. Moving
                    # there from another disk would mean copying, then
                    # deleting: we would rather leave the item in place.
                    reason = _("it is on another disk than the trash, left in place")
                errors.append(f"{shown_path(residue.path)}: {reason}")

    system = [str(r.path) for r in selected if r.needs_root]
    if not system:
        return errors, None
    refused = _("Administrator password not given: system files kept.")
    output, problem = as_root(system, refused)
    if output is None:
        errors.append(problem)
        return errors, None
    # plumeau.system prints the path of the backup, and only that.
    return errors, Path(output.strip())


def check_as_root() -> tuple[list[Residue], str]:
    """Scan as root to see the system files the user's scan could not check.

    Asks for the administrator password, and changes nothing. Return the
    system leftovers, or an empty list and the reason when it failed or
    the user did not give the password.
    """
    refused = _("Administrator password not given: those files were not checked.")
    output, error = as_root(["--check"], refused)
    if output is None:
        return [], error
    # pkexec runs root without the user's language, so the texts of deb
    # come in English: write them again in the user's language.
    return [
        replace(r, description=deb.description(r.origin), reason=deb.reason(r.origin))
        if r.backend == "deb" and r.origin
        else r
        for r in from_json(output)
    ], ""


def as_root(args: list[str], refused: str) -> tuple[str | None, str]:
    """Run plumeau.system as root, through pkexec, with these arguments.

    pkexec asks for the administrator password first. Return what it
    printed, or None and the reason it failed (refused: the reason to give
    when the user did not give the password).
    """
    # -I (isolated): as root, Python ignores the PYTHON* variables, the
    # user's own site-packages and the current folder, so that only
    # plumeau's installed code runs.
    command = ["pkexec", sys.executable, "-I", "-m", "plumeau.system", *args]
    if HELPER.exists():
        # The safest way, whenever the Debian package is installed, even
        # if this plumeau comes from pipx or an AppImage: root then runs
        # only files that root alone can change.
        command = ["pkexec", str(HELPER), *args]
    elif os.environ.get("PLUMEAU_APPIMAGE"):
        # Inside our AppImage, sys.executable is in a folder that only the
        # user can open, not root: root starts the AppImage file instead.
        # Our AppRun sets this variable. APPIMAGE itself is not used: it
        # may come from another AppImage, e.g. a terminal, that started us.
        command = ["pkexec", os.environ["PLUMEAU_APPIMAGE"], "--system", *args]
    try:
        process = subprocess.Popen(
            command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
        )
    except FileNotFoundError:
        return None, _("pkexec is missing. On Debian: sudo apt install pkexec")
    with process:
        try:
            stdout, stderr = process.communicate()
        except KeyboardInterrupt:
            # Ctrl+C in the terminal reaches pkexec too: at the password
            # prompt it gives up; once the backup is made, the root
            # helper ignores it and finishes the deletions. Either way,
            # wait for the end and say what happened, rather than leave
            # the user without the path of the backup. (Python cannot
            # stop a program that runs as root anyway.)
            stdout, stderr = process.communicate()
    if process.returncode == 126:
        # pkexec's code for "the password dialog was closed".
        return None, refused
    if process.returncode != 0:
        return None, stderr.strip() or f"pkexec: exit code {process.returncode}"
    return stdout, ""
