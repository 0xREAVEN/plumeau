"""Remove system leftovers as root: back them up, then delete them.

"plumeau clean" runs this module through pkexec, with the paths to remove:
pkexec asks for the administrator password, then runs it as root. As root,
it trusts nothing it is given: it scans again and removes only paths that
the scan still reports as system leftovers.

Only plumeau's own plugins run here. Third-party plugins are skipped: their
code never gets administrator rights, and cannot add a path to delete.
"""

import os
import shutil
import sys
import tarfile
from datetime import datetime
from pathlib import Path

from plumeau import plugins

# Where Debian keeps its own backups (dpkg, passwd...). Plumeau never
# deletes its archives: the user decides when they are no longer needed.
BACKUPS = Path("/var/backups/plumeau")


def backup_and_remove(paths: list[Path], backups: Path) -> Path:
    """Put the paths in a new archive in backups, then delete them.

    Return the archive. If the backup fails, nothing is deleted.
    """
    # 0o700: only root may open the folder, as /etc may hold secrets.
    backups.mkdir(mode=0o700, parents=True, exist_ok=True)
    archive = backups / f"plumeau-{datetime.now():%Y%m%d-%H%M%S}.tar.gz"
    # O_EXCL refuses to overwrite an archive that already exists; 0o600:
    # only root may read it, whatever the rights of the folder.
    descriptor = os.open(archive, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with open(descriptor, "wb") as file, tarfile.open(fileobj=file, mode="w:gz") as tar:
        for path in paths:
            tar.add(path)
    for path in paths:
        if path.is_dir() and not path.is_symlink():
            shutil.rmtree(path)
        else:
            path.unlink()
    return archive


def main(argv: list[str] | None = None) -> int:
    paths = [Path(p) for p in (sys.argv[1:] if argv is None else argv)]
    if os.geteuid() != 0:
        print("plumeau.system must run as root", file=sys.stderr)
        return 1
    try:
        residues = plugins.scan(plugins.third_party())
        found = {r.path for r in residues if r.needs_root}
        unknown = [str(p) for p in paths if p not in found]
        if unknown:
            print(f"not a system leftover: {unknown[0]}", file=sys.stderr)
            return 1
        print(backup_and_remove(paths, BACKUPS))
    except (plugins.PluginError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
