from datetime import date
from pathlib import Path

from plumeau.model import Caution, Confidence, Residue
from plumeau.selection import preselected, summary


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
    assert not preselected(residue(backend="rpm"))


def test_summary_counts_the_selection_and_its_size() -> None:
    selected = [residue(size=48_213), residue(size=1_000)]
    assert summary(selected, 5) == "Selected: 2 of 5, 49.2 kB"


def test_summary_of_an_empty_selection() -> None:
    assert summary([], 3) == "Selected: 0 of 3, 0 B"
