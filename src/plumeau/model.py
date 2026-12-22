"""The residue: the unit that backends produce and interfaces display."""

import json
from dataclasses import asdict, dataclass
from datetime import date
from enum import StrEnum
from pathlib import Path

# Bump this number whenever the JSON output changes in an incompatible way,
# so that scripts reading it can tell which format they get.
FORMAT_VERSION = 1


class Confidence(StrEnum):
    """How sure we are that the item is really a leftover."""

    CERTAIN = "certain"  # the package manager itself confirms it
    LIKELY = "likely"  # several matching clues, no direct confirmation
    UNCERTAIN = "uncertain"  # unknown origin or a single clue


class Caution(StrEnum):
    """How valuable the data may be to the user."""

    NORMAL = "normal"
    HIGH = "high"  # e.g. browser profiles, game saves, databases


@dataclass(frozen=True)
class Residue:
    """A file or directory left behind by uninstalled software."""

    path: Path
    size: int  # in bytes, whole content for a directory
    origin: str | None  # software it came from, None when unknown
    description: str  # what the item is for
    reason: str  # why it is considered a leftover
    confidence: Confidence
    caution: Caution
    backend: str  # which backend found it, e.g. "deb"
    modified: date  # date of last modification
    needs_root: bool  # deleting it requires administrator rights


def to_json(residues: list[Residue]) -> str:
    """Return the scan result as the stable JSON document."""
    document = {
        "format_version": FORMAT_VERSION,
        "residues": [asdict(residue) for residue in residues],
    }
    # Path and date are not JSON types: str() turns them into
    # "/etc/vlc" and "2026-03-12".
    text = json.dumps(document, indent=2, ensure_ascii=False, default=str)
    # A file name may hold bytes that are not valid UTF-8. Python keeps
    # each one as a "surrogate" character (U+DC80 to U+DCFF), which cannot
    # be written as UTF-8: printing it would fail, or write invalid JSON.
    # backslashreplace writes it as the JSON escape "\udcff" instead, so
    # the output is always valid, and json.loads() then os.fsencode() give
    # back the exact bytes of the name.
    return text.encode("utf-8", "backslashreplace").decode("utf-8")


def from_json(text: str) -> list[Residue]:
    """Read back the residues of a document written by to_json().

    The window uses it for what the root helper found (see system.py).
    """
    residues = []
    for item in json.loads(text)["residues"]:
        item |= {
            "path": Path(item["path"]),
            "confidence": Confidence(item["confidence"]),
            "caution": Caution(item["caution"]),
            "modified": date.fromisoformat(item["modified"]),
        }
        residues.append(Residue(**item))
    return residues
