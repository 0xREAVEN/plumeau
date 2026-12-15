import os
from datetime import date
from pathlib import Path

import pytest

from plumeau.model import Caution, Confidence, Residue

# The window needs GTK 4, libadwaita and a screen. The CI installs them and
# runs the tests under Xvfb, a screen in memory. Elsewhere, without GTK,
# these tests are skipped; in the CI a missing GTK is an error.
if "CI" not in os.environ:
    pytest.importorskip("gi")

from plumeau import plugins, window


def residue(path: str, confidence: Confidence, caution: Caution) -> Residue:
    return Residue(
        path=Path(path),
        size=1000,
        origin="vlc",
        description="Configuration of vlc",
        reason="vlc was removed",
        confidence=confidence,
        caution=caution,
        backend="deb",
        modified=date(2026, 3, 12),
        needs_root=True,
    )


@pytest.fixture
def win() -> window.Window:
    # Imported here, after plumeau.window has chosen GTK 4 and Adw 1.
    from gi.repository import Adw

    Adw.init()
    return window.Window(Adw.Application(application_id=window.APP_ID))


def test_results_follow_the_preselection_rule(win: window.Window) -> None:
    sure = residue("/etc/vlc/vlcrc", Confidence.CERTAIN, Caution.NORMAL)
    precious = residue("/etc/vlc/db", Confidence.CERTAIN, Caution.HIGH)

    win.show_results([sure, precious])

    # Safety rule 3: the window ticks the same items as "plumeau clean".
    assert [(r.path, c.get_active()) for r, c in win.checks] == [
        (sure.path, True),
        (precious.path, False),
    ]
    assert win.summary_label.get_label() == "Selected: 1 of 2, 1.0 kB"
    assert win.remove_button.get_sensitive()


def test_remove_button_needs_a_selection(win: window.Window) -> None:
    win.show_results([residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)])

    win.checks[0][1].set_active(False)

    assert win.summary_label.get_label() == "Selected: 0 of 1, 0 B"
    assert not win.remove_button.get_sensitive()


def test_no_leftovers_and_errors_have_their_own_page(win: window.Window) -> None:
    win.show_results([])
    assert win.stack.get_visible_child_name() == "empty"

    win.show_error(plugins.PluginError("deb: database locked"))
    assert win.stack.get_visible_child_name() == "error"
    assert win.error_page.get_description() == "deb: database locked"
