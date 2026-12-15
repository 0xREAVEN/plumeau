"""The GTK 4 window: scan, review each leftover, check what to remove.

Removing comes with "plumeau clean" (roadmap phase 1, not written yet).
Until then this window only shows: the Remove button stays disabled and a
banner says so. Nothing here changes a file.

GTK widgets are built by plain functions rather than subclasses, which
keeps the code short and lets mypy check it without GTK's type stubs.
"""

import subprocess
import threading
from itertools import groupby
from typing import Any

import gi

# Say which versions we want before importing them: GTK 3 and 4 can be
# installed side by side.
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gio, GLib, Gtk

from plumeau import _, plugins
from plumeau.cli import human_size
from plumeau.model import Caution, Confidence, Residue
from plumeau.selection import preselected, summary

# Unique name of the application on the desktop. A part may not start with
# a digit, hence the "_" before 0xREAVEN (the Flathub convention).
APP_ID = "io.github._0xREAVEN.Plumeau"


def confidence_text(confidence: Confidence) -> str:
    """Return the confidence in the language of the session."""
    return {
        Confidence.CERTAIN: _("certain"),
        Confidence.LIKELY: _("likely"),
        Confidence.UNCERTAIN: _("uncertain"),
    }[confidence]


class Window:
    """The main window and what it shows.

    A plain class that holds the widgets: GTK does the drawing, this class
    decides what to draw.
    """

    def __init__(self, app: Any) -> None:
        # Each checked item, with the check box that selects it.
        self.checks: list[tuple[Residue, Any]] = []

        self.window = Adw.ApplicationWindow(
            application=app, title="Plumeau", default_width=760, default_height=680
        )

        header = Adw.HeaderBar()
        self.rescan_button = Gtk.Button(
            icon_name="view-refresh-symbolic", tooltip_text=_("Scan again")
        )
        self.rescan_button.set_action_name("win.scan")
        header.pack_start(self.rescan_button)

        # Say plainly that this version removes nothing.
        banner = Adw.Banner(
            title=_("Preview: this version lists leftovers but removes nothing."),
            revealed=True,
        )

        # A Stack shows one page at a time: start, scanning, results...
        self.stack = Gtk.Stack(
            transition_type=Gtk.StackTransitionType.CROSSFADE, vexpand=True
        )
        self.stack.add_named(self.start_page(), "start")
        self.stack.add_named(self.scanning_page(), "scanning")
        self.error_page = Adw.StatusPage(
            icon_name="dialog-error-symbolic", title=_("Scan failed")
        )
        retry = Gtk.Button(label=_("Try again"), halign=Gtk.Align.CENTER)
        retry.add_css_class("pill")
        retry.set_action_name("win.scan")
        self.error_page.set_child(retry)
        self.stack.add_named(self.error_page, "error")
        self.stack.add_named(
            Adw.StatusPage(
                icon_name="emblem-ok-symbolic",
                title=_("No leftovers found"),
                description=_("Nothing was left behind by uninstalled software."),
            ),
            "empty",
        )

        # Bottom bar: what is selected, and the (future) Remove button.
        self.summary_label = Gtk.Label(xalign=0)
        remove = Gtk.Button(label=_("Remove…"), sensitive=False)
        remove.add_css_class("destructive-action")
        self.action_bar = Gtk.ActionBar(revealed=False)
        self.action_bar.pack_start(self.summary_label)
        self.action_bar.pack_end(remove)

        content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        content.append(banner)
        content.append(self.stack)

        toolbar = Adw.ToolbarView()
        toolbar.add_top_bar(header)
        toolbar.set_content(content)
        toolbar.add_bottom_bar(self.action_bar)
        self.window.set_content(toolbar)

        # "win.scan" is the action behind the Scan buttons and Ctrl+R.
        self.scan_action = Gio.SimpleAction(name="scan")
        self.scan_action.connect("activate", lambda *_args: self.scan())
        self.window.add_action(self.scan_action)
        self.rescan_button.set_visible(False)  # until a first scan is done

    def start_page(self) -> Any:
        page = Adw.StatusPage(
            icon_name="edit-clear-all-symbolic",
            title=_("Find leftovers"),
            description=_(
                "Look for files left behind by software you uninstalled. "
                "Scanning changes nothing and needs no password."
            ),
        )
        button = Gtk.Button(label=_("Scan"), halign=Gtk.Align.CENTER)
        button.add_css_class("pill")
        button.add_css_class("suggested-action")
        button.set_action_name("win.scan")
        page.set_child(button)
        return page

    def scanning_page(self) -> Any:
        page = Adw.StatusPage(title=_("Scanning…"))
        spinner = Gtk.Spinner(spinning=True, width_request=32, height_request=32)
        page.set_child(spinner)
        return page

    def scan(self) -> None:
        """Start a scan in the background so that the window stays responsive."""
        self.scan_action.set_enabled(False)
        self.action_bar.set_revealed(False)
        self.stack.set_visible_child_name("scanning")
        threading.Thread(target=self.scan_in_background, daemon=True).start()

    def scan_in_background(self) -> None:
        # This runs outside GTK's thread: widgets may only be touched from
        # GTK's thread, so we hand the result over with GLib.idle_add.
        # Any failure is shown as an error, so that a partial list never
        # passes for a complete one.
        try:
            residues = plugins.scan(set())
        except Exception as error:  # noqa: BLE001
            GLib.idle_add(self.show_error, error)
            return
        GLib.idle_add(self.show_results, residues)

    def show_error(self, error: Exception) -> bool:
        message = str(error)
        if isinstance(error.__cause__, subprocess.CalledProcessError):
            # What the failed command said, e.g. "dpkg: database locked".
            message += "\n" + error.__cause__.stderr.strip()
        self.error_page.set_description(GLib.markup_escape_text(message))
        self.stack.set_visible_child_name("error")
        self.scan_finished()
        return GLib.SOURCE_REMOVE  # type: ignore[no-any-return]

    def show_results(self, residues: list[Residue]) -> bool:
        self.checks = []
        old = self.stack.get_child_by_name("results")
        if old is not None:
            self.stack.remove(old)
        if not residues:
            self.stack.set_visible_child_name("empty")
            self.scan_finished()
            return GLib.SOURCE_REMOVE  # type: ignore[no-any-return]

        page = Adw.PreferencesPage()
        # Same order as "plumeau scan": by origin, unknown origins last.
        residues = sorted(residues, key=lambda r: (r.origin is None, r.origin or ""))
        for origin, group in groupby(residues, key=lambda r: r.origin):
            # Safety rule 4: say when the origin is unknown, never guess.
            box = Adw.PreferencesGroup(title=origin or _("Unknown origin"))
            for residue in group:
                box.add(self.row(residue))
            page.add(box)

        self.stack.add_named(page, "results")
        self.stack.set_visible_child_name("results")
        self.update_summary()
        self.action_bar.set_revealed(True)
        self.scan_finished()
        return GLib.SOURCE_REMOVE  # type: ignore[no-any-return]

    def row(self, residue: Residue) -> Any:
        """Return the line of one leftover, with its check box."""
        found_by = (
            residue.backend
            if plugins.builtin(residue.backend)
            else _("{name}, third-party plugin").format(name=residue.backend)
        )
        details = " · ".join(
            [
                human_size(residue.size),
                confidence_text(residue.confidence),
                residue.modified.isoformat(),
                found_by,
            ]
        )
        # Safety rule 2: path, size, origin (the group) and reason, all shown.
        row = Adw.ActionRow(
            title=str(residue.path),
            subtitle=f"{residue.description}\n{residue.reason}\n{details}",
            use_markup=False,  # paths are shown as they are, never as markup
            subtitle_lines=0,  # 0: show every line
        )

        check = Gtk.CheckButton(active=preselected(residue), valign=Gtk.Align.CENTER)
        check.connect("toggled", lambda _button: self.update_summary())
        row.add_prefix(check)
        row.set_activatable_widget(check)  # clicking the line ticks the box

        if residue.caution == Caution.HIGH:
            row.add_suffix(
                Gtk.Image(
                    icon_name="dialog-warning-symbolic",
                    tooltip_text=_("May hold data you care about"),
                )
            )
        if residue.needs_root:
            row.add_suffix(
                Gtk.Image(
                    icon_name="system-lock-screen-symbolic",
                    tooltip_text=_("Removing it will need administrator rights"),
                )
            )
        self.checks.append((residue, check))
        return row

    def update_summary(self) -> None:
        selected = [residue for residue, check in self.checks if check.get_active()]
        self.summary_label.set_label(summary(selected, len(self.checks)))

    def scan_finished(self) -> None:
        self.scan_action.set_enabled(True)
        self.rescan_button.set_visible(True)


def run(argv: list[str]) -> int:
    """Start the application and return its exit code when it ends."""
    app = Adw.Application(application_id=APP_ID)

    def activate(app: Any) -> None:
        # A second launch brings the open window forward instead of
        # opening another one.
        window = app.get_active_window()
        if window is None:
            window = Window(app).window
        window.present()

    app.connect("activate", activate)
    app.set_accels_for_action("win.scan", ["<Control>r", "F5"])
    quit_action = Gio.SimpleAction(name="quit")
    quit_action.connect("activate", lambda *_args: app.quit())
    app.add_action(quit_action)
    app.set_accels_for_action("app.quit", ["<Control>q"])
    return app.run(argv)  # type: ignore[no-any-return]
