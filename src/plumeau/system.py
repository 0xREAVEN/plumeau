"""Remove system leftovers as root: back them up, then delete them.

"plumeau clean" runs this module through pkexec, with the paths to remove:
pkexec asks for the administrator password, then runs it as root. As root,
it trusts nothing it is given: it scans again and removes only paths that
the scan still reports as system leftovers.

With "--check" instead of paths, it only lists the system leftovers it
finds as root, as JSON, and changes nothing: the window uses it to check
files in folders that only root may open.

Only plumeau's own plugins run here. Third-party plugins are skipped: their
code never gets administrator rights, and cannot add a path to delete.
"""

import os
import signal
import stat
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import BinaryIO

from plumeau import _, plugins
from plumeau.model import to_json
from plumeau.selection import shown_path

# Where Debian keeps its own backups (dpkg, passwd...). Plumeau never
# deletes its archives: the user decides when they are no longer needed.
BACKUPS = Path("/var/backups/plumeau")


def check_safe(path: Path) -> None:
    """Raise OSError unless path is a file or a link that only root can swap.

    Between the scan and the deletion, someone could replace a folder on
    the way, e.g. /etc/vlc, by a link to another place: root would then
    back up and delete a file of that other place. That is only possible
    if another user may write in one of the folders on the way. So every
    folder from / down to the file must belong to root (or to us, for
    the tests) and be writable by its owner only. A folder like /tmp,
    writable by all, is accepted only with its "sticky" bit, which
    forbids renaming what belongs to someone else.
    """
    # lstat looks at the link itself, never at what it points to. A link is
    # fine: tar saves the link, and unlink() deletes the link, not the file
    # that it points to.
    mode = path.lstat().st_mode
    if not stat.S_ISREG(mode) and not stat.S_ISLNK(mode):
        # shown_path: this text is printed after the deletions, and a name
        # that is not valid UTF-8 must not stop that print.
        raise OSError(_("not a file: {path}").format(path=shown_path(path)))
    for folder in path.parents:
        info = folder.lstat()
        shared = info.st_mode & (stat.S_IWGRP | stat.S_IWOTH)
        if (
            stat.S_ISLNK(info.st_mode)
            or info.st_uid not in (0, os.geteuid())
            or (shared and not info.st_mode & stat.S_ISVTX)
        ):
            raise OSError(
                _("its folder {folder} is a link, or others can change it").format(
                    folder=shown_path(folder)
                )
            )


def write_archive(paths: list[Path], file: BinaryIO) -> None:
    """Write a compressed tar archive of the paths to file.

    Python can write tar archives too, but leaves out what Linux stores
    beside the usual rights: access lists (rights given to one account),
    extended attributes and the SELinux labels of Fedora and Bazzite. A
    file put back without them may be closed to the service that reads it.
    So we use the tar command, which every Linux system has.
    """
    command = ["tar", "--create", "--gzip"]
    command += ["--acls", "--xattrs", "--xattrs-include=*", "--selinux"]
    # The names are relative to /, as tar archives want them: extracting
    # from / puts each file back. They are given on the standard input,
    # each ended by a zero byte, the only one that a name cannot hold.
    command += ["--directory=/", "--no-recursion", "--null", "--files-from=-"]
    names = b"".join(os.fsencode(p.relative_to("/")) + b"\0" for p in paths)
    # No check=True: its error would not say what tar complained about.
    result = subprocess.run(
        command, input=names, stdout=file, stderr=subprocess.PIPE, check=False
    )
    if result.returncode != 0:
        raise OSError(result.stderr.decode(errors="replace").strip())


def backup_and_remove(paths: list[Path], backups: Path) -> Path:
    """Put the paths in a new archive in backups, then delete them.

    Return the archive. If a check or the backup fails, nothing is deleted.
    """
    # A path given twice would be deleted once, then fail the second time.
    paths = list(dict.fromkeys(paths))
    for path in paths:
        check_safe(path)
    # 0o700: only root may open the folder, as /etc may hold secrets.
    backups.mkdir(mode=0o700, parents=True, exist_ok=True)
    # mkdir leaves a folder that already exists as it is: set its rights
    # again, in case someone opened it to everyone.
    backups.chmod(0o700)
    # %f: microseconds, so that two removals in the same second do not ask
    # for the same name.
    archive = backups / f"plumeau-{datetime.now():%Y%m%d-%H%M%S-%f}.tar.gz"
    # O_EXCL refuses to overwrite an archive that already exists; 0o600:
    # only root may read it, whatever the rights of the folder.
    descriptor = os.open(archive, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with open(descriptor, "wb") as file:
            write_archive(paths, file)
            # Have the backup really written to the disk before deleting:
            # a power cut just after could otherwise lose both.
            file.flush()
            os.fsync(file.fileno())
    except BaseException:
        # e.g. the disk is full, or Ctrl+C: do not leave half an archive,
        # which could pass for a backup.
        archive.unlink()
        raise
    # Ctrl+C in the terminal that started "plumeau clean" reaches us too.
    # Stopping halfway through the deletions would leave some files
    # deleted and the path of their backup never printed: now that the
    # backup is made, finish the job (it takes a moment).
    previous = signal.signal(signal.SIGINT, signal.SIG_IGN)
    try:
        # unlink() deletes a file or a link, never a folder and its content.
        for path in paths:
            try:
                path.unlink()
            except OSError as error:
                # Some files may be deleted already: say where they are saved.
                raise OSError(f"{error} (backup of all of them: {archive})") from error
    finally:
        signal.signal(signal.SIGINT, previous)
    return archive


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if os.geteuid() != 0:
        print("plumeau.system must run as root", file=sys.stderr)
        return 1
    try:
        residues = plugins.scan(plugins.third_party())
        if args == ["--check"]:
            # Read only: list the system leftovers, including those in
            # folders that only root can open (e.g. /etc/sudoers.d). The
            # window asks for this when the user's own scan could not
            # check some files. Nothing is changed.
            print(to_json([r for r in residues if r.needs_root]))
            return 0
        paths = [Path(p) for p in args]
        found = {r.path for r in residues if r.needs_root}
        # A file we must not touch stays, with the reason, and does not
        # keep the others from being removed.
        safe, refused = [], []
        for path in paths:
            try:
                if path not in found:
                    # e.g. its package was installed again since the scan
                    # of the user, or only a third-party plugin reports it.
                    raise OSError(
                        _(
                            "not found as a leftover by the scan made as "
                            "administrator, left in place"
                        )
                    )
                # e.g. Debian gives /etc/redis to the account redis.
                check_safe(path)
                safe.append(path)
            except OSError as error:
                refused.append(f"{shown_path(path)}: {error}")
        if not safe:
            # Nothing to remove is an error: no empty archive is made.
            print("\n".join(refused) or "plumeau.system: no path", file=sys.stderr)
            return 1
        # First line: the backup. Then one line per file left in place.
        print(backup_and_remove(safe, BACKUPS), *refused, sep="\n")
    except KeyboardInterrupt:
        # Ctrl+C before the first deletion (after it, it is ignored).
        print(_("Cancelled: system files kept."), file=sys.stderr)
        return 1
    except (plugins.PluginError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
