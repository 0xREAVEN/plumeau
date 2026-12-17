import json
import os
from dataclasses import replace
from datetime import date
from pathlib import Path

from plumeau.model import Caution, Confidence, Residue, from_json, to_json

VLC_CONFIG = Residue(
    path=Path("/etc/vlc"),
    size=48213,
    origin="vlc",
    description="VLC configuration",
    reason="package vlc removed, configuration kept",
    confidence=Confidence.CERTAIN,
    caution=Caution.NORMAL,
    backend="deb",
    modified=date(2026, 3, 12),
    needs_root=True,
)


def test_json_document_has_the_documented_shape() -> None:
    assert json.loads(to_json([VLC_CONFIG])) == {
        "format_version": 1,
        "residues": [
            {
                "path": "/etc/vlc",
                "size": 48213,
                "origin": "vlc",
                "description": "VLC configuration",
                "reason": "package vlc removed, configuration kept",
                "confidence": "certain",
                "caution": "normal",
                "backend": "deb",
                "modified": "2026-03-12",
                "needs_root": True,
            }
        ],
    }


def test_unknown_origin_is_written_as_null() -> None:
    residue = replace(VLC_CONFIG, origin=None)
    assert json.loads(to_json([residue]))["residues"][0]["origin"] is None


def test_empty_scan_still_gives_the_format_version() -> None:
    assert json.loads(to_json([])) == {"format_version": 1, "residues": []}


def test_accented_text_is_not_escaped() -> None:
    residue = replace(VLC_CONFIG, description="Fichier de préférences")
    assert "préférences" in to_json([residue])


def test_file_name_that_is_not_utf8_gives_valid_json_and_the_same_bytes() -> None:
    # The byte 0xff is not valid UTF-8. The JSON must still be valid UTF-8,
    # and reading it back must give the exact name of the file.
    odd = Path(os.fsdecode(b"/etc/caf\xff.conf"))
    text = to_json([replace(VLC_CONFIG, path=odd)])

    text.encode("utf-8")  # raises if a character cannot be written
    path = json.loads(text)["residues"][0]["path"]
    assert os.fsencode(path) == b"/etc/caf\xff.conf"


def test_line_break_in_a_file_name_stays_inside_its_string() -> None:
    odd = Path("/etc/a\n/etc/passwd")
    text = to_json([replace(VLC_CONFIG, path=odd)])

    assert json.loads(text)["residues"][0]["path"] == "/etc/a\n/etc/passwd"


def test_json_is_read_back_as_the_same_residues() -> None:
    # The window reads what the root helper found this way. A name that
    # is not valid UTF-8 must come back as the same bytes.
    odd = replace(VLC_CONFIG, path=Path(os.fsdecode(b"/etc/caf\xff")), origin=None)
    home = replace(VLC_CONFIG, caution=Caution.HIGH, confidence=Confidence.LIKELY)

    assert from_json(to_json([odd, home])) == [odd, home]
