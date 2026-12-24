import os
import subprocess
import sys
import threading
from collections.abc import Iterator
from dataclasses import replace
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

from plumeau import plugins, selection, window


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


def test_remove_button_asks_before_removing(
    win: window.Window, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Safety rules 5 and 9: the button only opens the summary to confirm.
    # Nothing is removed unless the user answers "Remove", and then only
    # what is ticked.
    removed: list[list[Residue]] = []
    monkeypatch.setattr(win, "remove", removed.append)
    ticked = residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)
    precious = residue("/etc/b", Confidence.CERTAIN, Caution.HIGH)
    win.show_results([ticked, precious])

    win.remove_button.emit("clicked")

    dialog = win.window.get_visible_dialog()
    assert dialog.get_heading() == "Remove the selected leftovers?"
    assert "Selected: 1 of 2, 1.0 kB" in dialog.get_body()
    assert "Backed up in /var/backups/plumeau, then deleted: 1" in dialog.get_body()
    assert removed == []
    # Closing the dialog, e.g. with Escape, is the same as "Cancel".
    assert dialog.get_close_response() == "cancel"
    dialog.emit("response", "cancel")
    assert removed == []

    dialog.emit("response", "remove")

    assert removed == [[ticked]]


def test_removal_gets_the_selection_and_nothing_else(
    win: window.Window, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The removal runs in the background: wait for it with an Event, a
    # flag that one thread raises and another waits for.
    handed: list[list[Residue]] = []
    done = threading.Event()

    def fake_clean(selected: list[Residue]) -> tuple[list[str], None]:
        handed.append(selected)
        done.set()
        return [], None

    monkeypatch.setattr(window, "clean", fake_clean)
    # Nothing to show afterwards: this test stops at the removal.
    monkeypatch.setattr(win, "removed", lambda *_args: False)
    ticked = residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)
    precious = residue("/etc/b", Confidence.CERTAIN, Caution.HIGH)
    win.show_results([ticked, precious])

    win.remove(win.selected())

    assert done.wait(timeout=10)
    assert handed == [[ticked]]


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

    # Read what the labels show: libadwaita 1.7 and 1.8 (Fedora 43) do not
    # store the title the same way, but both must display it as it is.
    from gi.repository import Gtk

    page = win.stack.get_child_by_name("results")
    shown = [w.get_text() for w in inside(page) if isinstance(w, Gtk.Label)]
    assert "R&D <tools>" in shown


def test_every_confidence_level_is_explained(win: window.Window) -> None:
    from gi.repository import Adw

    win.show_results([residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)])

    page = win.stack.get_child_by_name("results")
    [help_row] = [w for w in inside(page) if isinstance(w, Adw.ExpanderRow)]
    rows = [w for w in inside(help_row) if type(w) is Adw.ActionRow]
    tags = [w.get_label() for r in rows for w in inside(r) if w.has_css_class("tag")]
    assert tags == [selection.confidence_text(c) for c in Confidence]
    assert all(row.get_title() for row in rows)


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


# Accessibility: a blind user hears the window through a screen reader
# (Orca), and many users move with the keyboard only.


def test_screen_readers_hear_what_the_line_shows(win: window.Window) -> None:
    # Two lines with the same title: the path tells them apart (rule 2).
    first = residue("/etc/vlc/vlcrc", Confidence.CERTAIN, Caution.NORMAL)
    second = residue("/etc/vlc/db", Confidence.CERTAIN, Caution.HIGH)

    win.show_results([first, second])

    assert window.spoken(second) == (
        "/etc/vlc/db. vlc was removed. 1.0 kB. certain. "
        "May hold data you care about. "
        "Removing it will need administrator rights"
    )
    from gi.repository import Gtk

    for _residue, check in win.checks:
        assert Gtk.test_accessible_has_property(
            check, Gtk.AccessibleProperty.DESCRIPTION
        )
        # libadwaita's link to the subtitle would hide our description.
        assert not Gtk.test_accessible_has_relation(
            check, Gtk.AccessibleRelation.DESCRIBED_BY
        )


def test_screen_readers_hear_a_third_party_plugin() -> None:
    odd = residue("/opt/x", Confidence.LIKELY, Caution.NORMAL)
    odd = Residue(**{**vars(odd), "backend": "acme", "needs_root": False})

    assert window.spoken(odd).endswith("likely. acme, third-party plugin")


def test_page_changes_are_announced(win: window.Window) -> None:
    # The page changes and the focused button may vanish: say what happened.
    win.screen_readers = True
    heard: list[str] = []
    win.window.announce = lambda sentence, _priority: heard.append(sentence)

    win.show_results([residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)])
    win.show_results([])
    win.show_error(plugins.PluginError("deb: database locked"))

    assert heard == [
        "Leftovers found: 1. Selected: 1 of 1, 1.0 kB",
        "No leftovers found",
        "Scan failed. deb: database locked",
    ]


def test_keyboard_reaches_every_box_and_the_remove_button(
    win: window.Window,
) -> None:
    from gi.repository import Gtk

    win.show_results(
        [
            residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL),
            residue("/etc/b", Confidence.CERTAIN, Caution.NORMAL),
        ]
    )
    win.window.present()
    # No main loop runs in the tests: let GTK draw the window first, so
    # that its widgets can take the focus.
    from gi.repository import GLib

    def let_gtk_work() -> None:
        while GLib.MainContext.default().iteration(False):
            pass

    for _step in range(100):
        let_gtk_work()
        if win.checks[-1][1].get_mapped():
            break

    # Press Tab a few times and note where the focus lands.
    reached = []
    for _press in range(12):
        win.window.child_focus(Gtk.DirectionType.TAB_FORWARD)
        let_gtk_work()
        reached.append(win.window.get_focus())

    for _residue, check in win.checks:
        assert check in reached
    assert win.remove_button in reached
    assert win.rescan_button in reached


def labels(widget: Any) -> list[str]:
    """Return the text of every label and button under widget."""
    found = []
    child = widget.get_first_child()
    while child is not None:
        if hasattr(child, "get_label") and child.get_label():
            found.append(child.get_label())
        found += labels(child)
        child = child.get_next_sibling()
    return found


HINT = ["Could not be checked: 1. To check them: sudo plumeau scan", "  /etc/x"]


def test_unchecked_files_offer_a_check_as_root(win: window.Window) -> None:
    # With nothing found, "No leftovers" is not the whole story: say what
    # could not be checked, and offer the button that asks the password.
    win.show_results([], HINT)
    assert win.stack.get_visible_child_name() == "empty"
    shown = labels(win.empty_page)
    assert "\n".join(HINT) in shown
    assert "Check with the administrator password…" in shown
    # The hint holds a command to type as root: it can be copied.
    [hint] = [w for w in inside(win.empty_page) if w.has_css_class("warning")]
    assert hint.get_selectable()

    # With results too, at the top of the list.
    win.show_results([residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)], HINT)
    shown = labels(win.stack.get_child_by_name("results"))
    assert "Check with the administrator password…" in shown

    # Without anything unchecked, no button.
    win.show_results([], [])
    assert "Check with the administrator password…" not in labels(win.empty_page)


def test_check_button_explains_before_asking_the_password(
    win: window.Window, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The password is never asked without saying why first, and the user
    # may say no: nothing is checked then.
    asked: list[bool] = []
    monkeypatch.setattr(win, "check_as_root", lambda: asked.append(True))
    win.show_results([], HINT)
    [button] = [w for w in inside(win.empty_page) if w.has_css_class("pill")]

    button.emit("clicked")

    dialog = win.window.get_visible_dialog()
    assert dialog.get_heading() == "Check the system files?"
    assert "Nothing is changed." in dialog.get_body()
    assert asked == []
    # Closing the dialog, e.g. with Escape, is the same as "Skip".
    assert dialog.get_close_response() == "skip"
    dialog.emit("response", "skip")
    assert asked == []

    dialog.emit("response", "check")

    assert asked == [True]


def test_what_root_finds_is_added_to_the_results(win: window.Window) -> None:
    mine = residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)
    hidden = residue("/etc/sudoers.d/tool", Confidence.CERTAIN, Caution.NORMAL)
    win.show_results([mine], HINT)

    win.checked(([mine, hidden], ""))

    assert [r for r, _check in win.checks] == [mine, hidden]
    assert win.hint == ()


def test_refused_password_keeps_the_results_as_they_were(win: window.Window) -> None:
    mine = residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)
    win.show_results([mine], HINT)

    win.checked(([], "Administrator password not given: not checked."))

    assert [r for r, _check in win.checks] == [mine]
    assert win.hint == HINT
    assert win.stack.get_visible_child_name() == "results"


def test_nothing_is_announced_without_the_accessibility_bus(
    win: window.Window,
) -> None:
    # Without it (e.g. "ssh -X"), GTK 4.18 crashes on announce().
    win.screen_readers = False
    heard: list[str] = []
    win.window.announce = lambda sentence, _priority: heard.append(sentence)

    win.show_results([])

    assert heard == []


def test_texts_quoting_an_odd_name_are_shown_escaped(win: window.Window) -> None:
    # GTK refuses text that is not valid UTF-8: the window would stay on
    # "Scanning…".
    odd = os.fsdecode(b"copy of a\xff")
    item = residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)
    item = replace(item, description=odd, reason=odd, origin=odd)

    win.show_results([item])

    shown = labels(win.stack.get_child_by_name("results"))
    assert "copy of a\\xff" in shown
    assert "/etc/a\ncopy of a\\xff" in shown


def test_without_a_screen_the_window_says_so() -> None:
    # In a program of its own: GTK looks for the screen only once.
    environment = {
        name: value
        for name, value in os.environ.items()
        if name not in ("DISPLAY", "WAYLAND_DISPLAY")
    }
    code = "import sys; from plumeau.gui import main; sys.exit(main())"

    result = subprocess.run(
        [sys.executable, "-c", code],
        env=environment,
        capture_output=True,
        text=True,
        check=False,
        timeout=30,
    )

    assert result.returncode == 1
    assert "needs a graphical session" in result.stderr


def test_removal_error_quoting_an_odd_name_is_shown(
    win: window.Window, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(win, "scan", lambda: None)
    item = residue("/etc/a", Confidence.CERTAIN, Caution.NORMAL)

    win.removed([item], [os.fsdecode(b"cannot read a\xff")], None)

    dialog = win.window.get_visible_dialog()
    assert "cannot read a\\udcff" in dialog.get_body()
