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
from datetime import datetime
from itertools import count
from pathlib import Path
from urllib.parse import quote

from plumeau import _, deb, plugins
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
    data = Path(os.environ.get("XDG_DATA_HOME", ""))
    # The specification says to ignore a relative path. Followed, it would
    # make a trash in the current folder, that no file manager shows.
    if not data.is_absolute():
        data = Path.home() / ".local" / "share"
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
            # 0o600: a file that only the user reads. Without it, the file
            # would be created with every right, including "executable".
            descriptor = os.open(info_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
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
    # What could not be removed is still there: say nothing about it here.
    removed = [r for r in selected if not os.path.lexists(r.path)]
    lines = []
    if any(not r.needs_root for r in removed):
        # A file in the trash still takes its space on the disk: say so,
        # rather than let the user believe the space is already free.
        lines.append(
            _("Items moved to the trash still take disk space until you empty it.")
        )
    if backup is not None:
        lines += [
            _("Backup of the system files: {path}").format(path=backup),
            # The archive holds the paths without their leading "/"
            # (etc/vlc/vlcrc): extracting from "/" puts each file back where
            # it was. The options also put back the access lists, the
            # extended attributes and the SELinux labels.
            _("To put them back: {command}").format(
                command=f"sudo tar -xzf {backup} -C / "
                "--acls --xattrs --xattrs-include='*' --selinux"
            ),
        ]
        folders = deb.emptied_folders([r for r in removed if r.needs_root])
        if folders:
            names = ", ".join(shown_path(folder) for folder in folders)
            lines.append(
                _("Folders now empty, left in place: {folders}").format(folders=names)
            )
        hint = deb.reinstall_hint([r for r in removed if r.needs_root])
        if hint:
            lines.append(hint)
    return lines


def still_leftovers(home: list[Residue]) -> set[Path]:
    """Scan again, and return the paths of home that are still leftovers.

    The window may have stayed open for hours since its scan: an app
    installed again meanwhile uses its data. (For system files, the root
    helper does the same.) Only the plugins that found them run.
    """
    if not home:
        return set()
    found = plugins.scan(plugins.others({r.backend for r in home}))
    return {r.path for r in found} & {r.path for r in home}


def clean(selected: list[Residue]) -> tuple[list[str], Path | None]:
    """Remove the selected leftovers.

    Return the errors (empty when all went well) and the backup archive
    of the system files, if there were any.
    """
    errors = []
    home = [r for r in selected if not r.needs_root]
    try:
        leftovers = still_leftovers(home)
    except plugins.PluginError as error:
        errors.append(str(error))
        home = []
    for residue in home:
        if residue.path not in leftovers:
            reason = _("no longer a leftover, left in place")
            errors.append(f"{shown_path(residue.path)}: {reason}")
        else:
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
    # plumeau.system prints the path of the backup, then one line for each
    # file it refused to remove.
    archive, *refusals = output.splitlines()
    return errors + refusals, Path(archive)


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
    # The texts are in the user's language: pkexec passes LANG and the like.
    return from_json(output), ""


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
