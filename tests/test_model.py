import json
from dataclasses import replace
from datetime import date
from pathlib import Path

from plumeau.model import Caution, Confidence, Residue, to_json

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
