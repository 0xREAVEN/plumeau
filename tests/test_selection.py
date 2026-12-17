import os
from datetime import date
from pathlib import Path

import pytest

from plumeau.model import Caution, Confidence, Residue
from plumeau.selection import human_size, preselected, shown_path, summary


def residue(
    confidence: Confidence = Confidence.CERTAIN,
    caution: Caution = Caution.NORMAL,
    backend: str = "deb",
    size: int = 100,
) -> Residue:
    return Residue(
        path=Path("/etc/vlc"),
        size=size,
        origin="vlc",
        description="Configuration of vlc",
        reason="vlc was removed",
        confidence=confidence,
        caution=caution,
        backend=backend,
        modified=date(2026, 3, 12),
        needs_root=True,
    )


# Safety rule 3: only certain, normal items of our own plugins start checked.


def test_certain_normal_item_of_a_builtin_plugin_is_preselected() -> None:
    assert preselected(residue())
    assert preselected(residue(backend="flatpak"))


def test_item_we_are_not_sure_about_is_not_preselected() -> None:
    assert not preselected(residue(confidence=Confidence.LIKELY))
    assert not preselected(residue(confidence=Confidence.UNCERTAIN))


def test_precious_item_is_not_preselected() -> None:
    assert not preselected(residue(caution=Caution.HIGH))


def test_item_of_a_third_party_plugin_is_never_preselected() -> None:
    assert not preselected(residue(backend="pacman"))


def test_summary_counts_the_selection_and_its_size() -> None:
    selected = [residue(size=48_213), residue(size=1_000)]
    assert summary(selected, 5) == "Selected: 2 of 5, 49.2 kB"


def test_summary_of_an_empty_selection() -> None:
    assert summary([], 3) == "Selected: 0 of 3, 0 B"


@pytest.mark.parametrize(
    ("size", "text"),
    [
        (0, "0 B"),
        (999, "999 B"),
        (48213, "48.2 kB"),
        (999_960, "1.0 MB"),  # not "1000.0 kB"
        (999_960_000, "1.0 GB"),
        (3_100_000_000, "3.1 GB"),
    ],
)
def test_human_size(size: int, text: str) -> None:
    assert human_size(size) == text


@pytest.mark.parametrize(
    ("name", "shown"),
    [
        (b"/etc/vlc/vlcrc", "/etc/vlc/vlcrc"),
        (b"/etc/my app.conf", "/etc/my app.conf"),  # a space is fine
        ("/etc/préférences".encode(), "/etc/préférences"),  # so are accents
        # Safety rule 2: a line break must not make one path look like two.
        (b"/etc/a\n/etc/passwd", "/etc/a\\n/etc/passwd"),
        (b"/etc/a\tb", "/etc/a\\tb"),
        (b"/etc/a\x1b[2Jb", "/etc/a\\x1b[2Jb"),  # a code that clears the terminal
        # Writes the rest right to left: "/etc/a<U+202E>fnoc.exe" looks
        # like "/etc/aexe.conf".
        ("/etc/a\u202efnoc.exe".encode(), "/etc/a\\u202efnoc.exe"),
        (b"/etc/caf\xff.conf", "/etc/caf\\xff.conf"),  # not valid UTF-8
        # A real backslash is doubled, so it cannot pass for an escape code.
        (b"/etc/a\\nb", "/etc/a\\\\nb"),
    ],
)
def test_paths_are_shown_so_that_they_cannot_mislead(name: bytes, shown: str) -> None:
    assert shown_path(Path(os.fsdecode(name))) == shown


def test_home_folder_is_shown_as_a_tilde(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Shorter, and a list pasted in a bug report hides the user name.
    monkeypatch.setenv("HOME", str(tmp_path / "alexis"))

    assert shown_path(tmp_path / "alexis" / ".var" / "app") == "~/.var/app"
    assert shown_path(tmp_path / "alexis") == "~"
    # Only the home folder itself, not a folder whose name starts the same.
    assert shown_path(tmp_path / "alexis2") == f"{tmp_path}/alexis2"
