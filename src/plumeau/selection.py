"""What to pre-select, and how to sum up a selection.

This module knows nothing about GTK, so that every interface (the window
and "plumeau clean") follows the same rules, and so that the
tests can check them without a screen.
"""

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


def human_size(size: float) -> str:
    """Return a size in bytes as text, e.g. 48213 -> "48.2 kB"."""
    for unit in ["B", "kB", "MB"]:
        if size < 1000:
            return f"{size} B" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1000
    return f"{size:.1f} GB"
