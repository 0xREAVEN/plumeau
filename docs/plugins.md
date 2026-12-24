# Writing a plugin

plumeau finds leftovers through plugins, one per package manager. The
`deb`, `flatpak` and `rpm` plugins come with plumeau. Anyone can write
another one, for example for pacman, and publish it as a separate package.

A plugin is one function, declared in one line.

## Example: a package `plumeau-pacman`

```
plumeau-pacman/
├── pyproject.toml
└── src/plumeau_pacman.py
```

`src/plumeau_pacman.py`:

```python
from datetime import date
from pathlib import Path

from plumeau.model import Caution, Confidence, Residue


def scan() -> list[Residue]:
    """Return the leftovers found. Never change anything."""
    residues = []
    # When pacman removes a package, it keeps a changed configuration
    # file under the name <file>.pacsave.
    for path in sorted(Path("/etc").rglob("*.pacsave")):
        info = path.lstat()
        residues.append(
            Residue(
                path=path,
                size=info.st_size,
                origin=None,  # pacman no longer knows the package: never guess
                description="Configuration file saved by pacman",
                reason="pacman kept this changed file when it removed a package",
                confidence=Confidence.LIKELY,
                caution=Caution.NORMAL,
                backend="pacman",  # the name of your plugin
                modified=date.fromtimestamp(info.st_mtime),
                needs_root=True,
            )
        )
    return residues
```

`pyproject.toml`:

```toml
[project]
name = "plumeau-pacman"
version = "0.1.0"
dependencies = ["plumeau"]

# The one line that makes it a plugin: "<plugin name> = <module>:<function>"
[project.entry-points."plumeau.backends"]
pacman = "plumeau_pacman:scan"
```

Install it next to plumeau (`pipx inject plumeau ./plumeau-pacman`), and
`plumeau scan` runs it.

## Rules

- `scan()` takes no argument and returns a list of `Residue` (see
  `src/plumeau/model.py` for what each field means). Use `Path.home()` for
  the home folder.
- Set `backend` to your plugin's name in every residue, and give each
  `path` as an absolute `Path`: plumeau stops with an error otherwise.
- Only find: never delete, move or change a file. plumeau does the removal
  itself, with confirmation, trash and backup.
- If you cannot tell for sure, return nothing rather than guess. If a
  command you rely on fails, let the exception go: plumeau stops with an
  error instead of showing an incomplete list.
- If you look in the home folder, check that it belongs to the user who
  runs plumeau (`os.getuid()`). Through `sudo` or `su`, root may get the
  home of a user whose own installed software it cannot list, and would
  take it all for leftovers. The Flatpak plugin returns nothing then.
- Choose a name no other plugin uses. plumeau refuses to run two plugins
  with the same name.

## What plumeau does with your plugin

- It says which plugin found each item, and marks third-party ones.
- It never pre-selects what a third-party plugin finds, whatever
  confidence it announces.
- Users can skip it with `plumeau scan --disable pacman`.
- It never gives it administrator rights. Before deleting system files,
  plumeau scans again as root with its own plugins only, so for now a
  third-party plugin can report files that need root, but plumeau will not
  remove them: they stay in place, and the user is told why.

A plugin is code that runs with the rights of whoever starts plumeau: the
user, or root when plumeau itself is started with `sudo`. These rules guard
against mistakes, not against a hostile plugin: install only plugins you
trust, as with any software.
