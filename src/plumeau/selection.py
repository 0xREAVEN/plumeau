"""What to pre-select, and how to sum up a selection.

This module knows nothing about GTK, so that every interface (the window
and "plumeau clean") follows the same rules, and so that the
tests can check them without a screen.
"""

from pathlib import Path

from plumeau import _, plugins
from plumeau.model import Caution, Confidence, Residue


def preselected(residue: Residue) -> bool:
    """Tell whether the item starts checked.

    Safety rule 3: only items we are sure about (confidence certain) and
    that hold nothing precious (caution normal) are checked in advance.
    Items found by a third-party plugin never are: the user must check
    them knowingly.
    """
    return (
        residue.confidence == Confidence.CERTAIN
        and residue.caution == Caution.NORMAL
        and plugins.builtin(residue.backend)
    )


def summary(selected: list[Residue], total: int) -> str:
    """Return one line about the selection, e.g. "Selected: 2 of 5, 48.2 kB"."""
    size = human_size(sum(r.size for r in selected))
    return _("Selected: {count} of {total}, {size}").format(
        count=len(selected), total=total, size=size
    )


def confidence_text(confidence: Confidence) -> str:
    """Return the level in the language of the user. The JSON stays in English."""
    return {
        Confidence.CERTAIN: _("certain"),
        Confidence.LIKELY: _("likely"),
        Confidence.UNCERTAIN: _("uncertain"),
    }[confidence]


def human_size(size: float) -> str:
    """Return a size in bytes as text, e.g. 48213 -> "48.2 kB"."""
    for unit in ["B", "kB", "MB"]:
        # Compare the size as it will be written: 999.96 kB would be
        # written "1000.0 kB", so it is "1.0 MB".
        if round(size, 1) < 1000:
            return f"{size} B" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1000
    return f"{size:.1f} GB"


def shown_path(path: Path) -> str:
    """Return a path as it is shown to the user, e.g. "~/.var/app/org.vlc".

    The home folder becomes "~": shorter, and a list pasted in a bug
    report no longer gives away the user name.

    A file name may hold any byte but "/" and the null byte, including a
    line break or invisible characters. Shown as they are, those could make
    one path look like two, or like another (safety rule 2: the user must
    see the real path). So they are written as escape codes, the way Python
    writes them: a line break becomes \\n, a byte that is not valid UTF-8
    becomes \\xff, and a backslash is doubled so that it is never mistaken
    for the start of a code.
    """
    text = str(path)
    home = str(Path.home())
    if text == home or text.startswith(home + "/"):
        text = "~" + text[len(home) :]
    return shown(text)


def shown(text: str) -> str:
    """Return a text that may hold a file name, in a form safe to show.

    See shown_path(). The description and the reason of a leftover come
    from a plugin and may quote a path: a byte that is not valid UTF-8
    would stop the display with an error, a line break would look like
    another leftover.
    """
    return "".join(_escape(char) for char in text)


def _escape(char: str) -> str:
    """Return one character of a path in a form that cannot mislead."""
    # Python reads a byte that is not valid UTF-8 as one of these 128
    # "surrogate" characters (U+DC80 to U+DCFF), to keep the byte intact.
    if "\udc80" <= char <= "\udcff":
        return f"\\x{ord(char) - 0xDC00:02x}"
    if char == "\\":
        return "\\\\"
    # isprintable() is False for line breaks, tabs, terminal codes and
    # invisible characters such as the one that writes text right to left.
    if not char.isprintable():
        return char.encode("unicode_escape").decode("ascii")
    return char
