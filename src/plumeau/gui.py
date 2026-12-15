"""The "plumeau-gtk" command: start the window, or explain what is missing.

GTK is not a Python package that pip can install easily: it comes from the
system (python3-gi on Debian). So we only try to load it here, and if it is
missing we say which packages to install instead of showing a traceback.
"""

import sys

from plumeau import _


def main() -> int:
    """Open the window and return the exit code once it is closed."""
    try:
        # Imported here, not at the top: the rest of plumeau must keep
        # working on machines without GTK (servers, the CI).
        from plumeau import window
    except (ImportError, ValueError) as error:
        # ImportError: no PyGObject. ValueError: PyGObject is there, but
        # not GTK 4 or libadwaita (raised by gi.require_version).
        print(
            _("plumeau-gtk needs GTK 4, libadwaita and PyGObject: {error}").format(
                error=error
            ),
            file=sys.stderr,
        )
        print(
            _("On Debian: sudo apt install python3-gi gir1.2-gtk-4.0 gir1.2-adw-1"),
            file=sys.stderr,
        )
        return 1
    return window.run(sys.argv)
