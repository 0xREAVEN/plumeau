import os
from collections.abc import Iterator
from datetime import date
from pathlib import Path
from typing import Any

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
    from gi.repository import Adw, Gio

    # NON_UNIQUE: do not look for another running plumeau, which would
    # need the session bus. register() starts the application without
    # entering its main loop.
    app = Adw.Application(
        application_id=window.APP_ID, flags=Gio.ApplicationFlags.NON_UNIQUE
    )
    app.register(None)
    return window.Window(app)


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


def test_error_quoting_a_name_that_is_not_utf8_is_shown(win: window.Window) -> None:
    # GTK only takes valid UTF-8: without care, the window would stay on
    # "Scanning…" without showing the error.
    win.show_error(ValueError("unexpected output of dpkg-query: caf\udcff"))

    assert win.stack.get_visible_child_name() == "error"
    assert win.error_page.get_description().endswith("caf\\udcff")


def test_names_are_shown_as_they_are_not_as_markup(win: window.Window) -> None:
    # "&" and "<" have a meaning in GTK markup: unescaped, the title of
    # the group would be empty.
    odd = residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)
    odd = Residue(**{**vars(odd), "origin": "R&D <tools>"})

    win.show_results([odd])

    page = win.stack.get_child_by_name("results")
    titles = [w.get_title() for w in inside(page) if hasattr(w, "get_title")]
    assert "R&D <tools>" in titles


def inside(widget: Any) -> Iterator[Any]:
    """Yield the widget and every widget it holds."""
    yield widget
    child = widget.get_first_child()
    while child is not None:
        yield from inside(child)
        child = child.get_next_sibling()


def test_cancelled_scan_drops_its_result(win: window.Window) -> None:
    # A big or slow home folder: the user cancels, then the old scan ends.
    win.scan_number = 1
    win.cancel_scan()
    assert win.stack.get_visible_child_name() == "start"

    win.scan_ended(
        1, win.show_results, [residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)]
    )

    assert win.stack.get_visible_child_name() == "start"
    assert win.checks == []


def test_scan_that_was_not_cancelled_is_shown(win: window.Window) -> None:
    win.scan_number = 1

    win.scan_ended(
        1, win.show_results, [residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)]
    )

    assert win.stack.get_visible_child_name() == "results"


def test_odd_file_names_are_shown_escaped(win: window.Window) -> None:
    # Safety rule 2: a line break in a name must not show a second path.
    odd = residue("/etc/a\n/etc/passwd", Confidence.CERTAIN, Caution.NORMAL)

    win.show_results([odd])

    page = win.stack.get_child_by_name("results")
    subtitles = [w.get_subtitle() for w in inside(page) if hasattr(w, "get_subtitle")]
    assert "/etc/a\\n/etc/passwd\nvlc was removed" in subtitles
