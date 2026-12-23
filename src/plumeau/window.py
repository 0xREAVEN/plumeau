"""The GTK 4 window: scan, review each leftover, check what to remove.

The window removes nothing itself: the Remove button shows a summary,
asks, then calls plumeau.clean, the same code as "plumeau clean".

GTK widgets are built by plain functions rather than subclasses, which
keeps the code short and lets mypy check it without GTK's type stubs.
"""

import functools
import sys
import threading
from collections.abc import Sequence
from itertools import groupby
from pathlib import Path
from typing import Any

import gi

# Say which versions we want before importing them: GTK 3 and 4 can be
# installed side by side.
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, Gdk, Gio, GLib, Gtk

from plumeau import _, deb, plugins, rpm
from plumeau.clean import check_as_root, clean, notes
from plumeau.model import Caution, Confidence, Residue
from plumeau.selection import human_size, preselected, shown, shown_path, summary

# Unique name of the application on the desktop. A part may not start with
# a digit, hence the "_" before 0xREAVEN (the Flathub convention).
APP_ID = "io.github._0xREAVEN.Plumeau"


# A few styles that libadwaita does not have: small rounded "tags".
# @success_color and @warning_color are libadwaita's own colors, so the tags
# follow the light or dark theme and the accent the user chose.
CSS = """
.tag {
  border-radius: 999px;
  padding: 2px 8px;
  font-size: 0.8em;
  font-weight: bold;
  background: alpha(currentColor, 0.1);
}
.tag.success { color: @success_color; background: alpha(@success_color, 0.15); }
.tag.warning { color: @warning_color; background: alpha(@warning_color, 0.15); }
"""


def screen_readers_reachable() -> bool:
    """Tell whether the accessibility bus, where screen readers listen, works.

    Without it (no desktop session bus, e.g. through "ssh -X", or no
    at-spi2-core installed), GTK 4.18 crashes when asked to announce a
    sentence: checked in a debian:13 container. Then plumeau announces
    nothing, as there is no screen reader to hear it anyway.
    """
    try:
        bus = Gio.bus_get_sync(Gio.BusType.SESSION)
        # The question GTK itself asks to find the accessibility bus.
        bus.call_sync(
            "org.a11y.Bus",
            "/org/a11y/bus",
            "org.a11y.Bus",
            "GetAddress",
            None,
            GLib.VariantType("(s)"),
            Gio.DBusCallFlags.NONE,
            2000,  # milliseconds
            None,
        )
    except GLib.Error:
        return False
    return True


def tag(text: str, style: str | None = None) -> Any:
    """Return a small rounded label, e.g. "certain" in green."""
    label = Gtk.Label(label=text, valign=Gtk.Align.CENTER)
    label.add_css_class("tag")
    if style is not None:
        label.add_css_class(style)
    return label


def confidence_tag(confidence: Confidence) -> Any:
    """Return the confidence as a tag: green when certain, orange when likely."""
    style = {
        Confidence.CERTAIN: "success",
        Confidence.LIKELY: "warning",
        Confidence.UNCERTAIN: None,
    }[confidence]
    return tag(confidence_text(confidence), style)


def confidence_text(confidence: Confidence) -> str:
    return {
        Confidence.CERTAIN: _("certain"),
        Confidence.LIKELY: _("likely"),
        Confidence.UNCERTAIN: _("uncertain"),
    }[confidence]


def confidence_help() -> Any:
    """Return a line that unfolds to explain each confidence tag.

    A tooltip would be shorter, but touch screens never show them.
    """
    explanations = {
        Confidence.CERTAIN: _(
            "Your system confirms that the software was uninstalled. It cannot "
            "know whether you still want its files: check before removing. "
            "Only this level can be ticked in advance."
        ),
        Confidence.LIKELY: _(
            "Several clues agree, but nothing confirms it. Never ticked in advance."
        ),
        Confidence.UNCERTAIN: _(
            "Unknown origin, or a single clue. Never ticked in advance: "
            "when in doubt, keep it."
        ),
    }
    help_row = Adw.ExpanderRow(
        title=_("What do “certain”, “likely” and “uncertain” mean?")
    )
    for confidence, explanation in explanations.items():
        row = Adw.ActionRow(title=explanation, title_lines=0)  # 0: every line
        row.add_prefix(confidence_tag(confidence))
        help_row.add_row(row)
    group = Adw.PreferencesGroup()
    group.add(help_row)
    return group


def valid_utf8(text: str) -> str:
    """Return an error message in a form that GTK accepts.

    It may quote a file name holding bytes that are not valid UTF-8. GTK
    only takes valid UTF-8: write those bytes as "\\udcff", or the window
    would stay on "Scanning…" without a word.
    """
    return text.encode("utf-8", "backslashreplace").decode("utf-8")


def spoken(residue: Residue) -> str:
    """Return what a screen reader says about a line, after its title.

    A screen reader (Orca, for blind users) reads the title of a line with
    its check box, but not the rest: two lines titled "Configuration of
    vlc" would sound the same. Safety rule 2 applies to them too, so this
    text holds everything the line shows: path, reason, size, tags.
    """
    parts = [shown_path(residue.path), shown(residue.reason), human_size(residue.size)]
    parts.append(confidence_text(residue.confidence))
    if residue.caution == Caution.HIGH:
        parts.append(_("May hold data you care about"))
    if residue.needs_root:
        parts.append(_("Removing it will need administrator rights"))
    if not plugins.builtin(residue.backend):
        parts.append(_("{name}, third-party plugin").format(name=residue.backend))
    return ". ".join(parts)


class Window:
    """The main window and what it shows.

    A plain class that holds the widgets: GTK does the drawing, this class
    decides what to draw.
    """

    def __init__(self, app: Any) -> None:
        # Each checked item, with the check box that selects it.
        self.checks: list[tuple[Residue, Any]] = []
        self.screen_readers = screen_readers_reachable()
        # What the last scan found, and what it could not check.
        self.residues: list[Residue] = []
        self.hint: Sequence[str] = ()
        # Number of the current scan. Cancel adds one: the scan that was
        # running then finds out, when it ends, that its result is no
        # longer wanted.
        self.scan_number = 0

        self.window = Adw.ApplicationWindow(
            application=app, title="Plumeau", default_width=860, default_height=720
        )

        header = Adw.HeaderBar(
            title_widget=Adw.WindowTitle(
                title="Plumeau", subtitle=_("Leftovers of uninstalled software")
            )
        )
        self.rescan_button = Gtk.Button(
            icon_name="view-refresh-symbolic", tooltip_text=_("Scan again")
        )
        self.rescan_button.set_action_name("win.scan")
        header.pack_start(self.rescan_button)

        # A Stack shows one page at a time: start, scanning, results...
        self.stack = Gtk.Stack(
            transition_type=Gtk.StackTransitionType.CROSSFADE, vexpand=True
        )
        self.stack.add_named(self.start_page(), "start")
        self.stack.add_named(self.scanning_page(), "scanning")
        removing = Adw.StatusPage(title=_("Removing…"))
        removing.set_paintable(Adw.SpinnerPaintable(widget=removing))
        self.stack.add_named(removing, "removing")
        self.error_page = Adw.StatusPage(
            icon_name="dialog-error-symbolic", title=_("Scan failed")
        )
        retry = Gtk.Button(label=_("Try again"), halign=Gtk.Align.CENTER)
        retry.add_css_class("pill")
        retry.set_action_name("win.scan")
        self.error_page.set_child(retry)
        self.stack.add_named(self.error_page, "error")
        self.empty_page = Adw.StatusPage(
            icon_name="object-select-symbolic", title=_("No leftovers found")
        )
        self.stack.add_named(self.empty_page, "empty")

        # Bottom bar: what is selected, and the Remove button.
        self.summary_label = Gtk.Label(xalign=0)
        self.remove_button = Gtk.Button(label=_("Remove…"))
        self.remove_button.add_css_class("destructive-action")
        self.remove_button.add_css_class("pill")
        self.remove_button.connect("clicked", lambda _button: self.confirm())
        self.action_bar = Gtk.ActionBar(revealed=False)
        self.action_bar.pack_start(self.summary_label)
        self.action_bar.pack_end(self.remove_button)

        toolbar = Adw.ToolbarView()
        toolbar.add_top_bar(header)
        toolbar.set_content(self.stack)
        toolbar.add_bottom_bar(self.action_bar)
        # Toasts: the short messages that appear at the bottom, e.g. "Done".
        self.toasts = Adw.ToastOverlay(child=toolbar)
        self.window.set_content(self.toasts)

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
        # The large animated circle of GNOME apps (libadwaita 1.6 or later).
        page = Adw.StatusPage(
            title=_("Scanning…"), description=_("Nothing is changed.")
        )
        page.set_paintable(Adw.SpinnerPaintable(widget=page))
        # Measuring a big home folder, or one on a slow or network disk,
        # can take minutes: let the user give up.
        cancel = Gtk.Button(label=_("Cancel"), halign=Gtk.Align.CENTER)
        cancel.add_css_class("pill")
        cancel.connect("clicked", lambda _button: self.cancel_scan())
        page.set_child(cancel)
        return page

    def show_page(self, name: str, sentence: str) -> None:
        """Show one page of the stack, and say so to screen readers.

        A blind user does not see the page change; the button that had the
        keyboard focus may even be gone. GTK passes the sentence to the
        screen reader, which reads it out.
        """
        self.stack.set_visible_child_name(name)
        if self.screen_readers:
            self.window.announce(sentence, Gtk.AccessibleAnnouncementPriority.MEDIUM)

    def scan(self) -> None:
        """Start a scan in the background so that the window stays responsive."""
        self.scan_action.set_enabled(False)
        self.action_bar.set_revealed(False)
        self.show_page("scanning", _("Scanning…"))
        self.scan_number += 1
        threading.Thread(
            target=self.scan_in_background, args=(self.scan_number,), daemon=True
        ).start()

    def scan_in_background(self, number: int) -> None:
        # This runs outside GTK's thread: widgets may only be touched from
        # GTK's thread, so we hand the result over with GLib.idle_add.
        # Any failure is shown as an error, so that a partial list never
        # passes for a complete one.
        try:
            residues = plugins.scan(set())
            # What could not be checked without administrator rights.
            hint = deb.unchecked_hint(deb.unchecked() + rpm.unchecked())
        except Exception as error:  # noqa: BLE001
            GLib.idle_add(self.scan_ended, number, self.show_error, error)
            return
        show = functools.partial(self.show_results, hint=hint)
        GLib.idle_add(self.scan_ended, number, show, residues)

    def scan_ended(self, number: int, show: Any, result: Any) -> bool:
        """Show the result of a scan, unless it was cancelled meanwhile."""
        if number == self.scan_number:
            show(result)
        return GLib.SOURCE_REMOVE  # type: ignore[no-any-return]

    def cancel_scan(self) -> None:
        """Go back to the start page and forget the running scan.

        Python cannot stop a thread from outside: the scan goes on reading
        in the background until it ends, then its result is dropped. It
        only reads, so stopping it late changes nothing on the disk.
        """
        self.scan_number += 1
        self.checks = []
        self.show_page("start", _("Find leftovers"))
        self.rescan_button.set_visible(False)
        self.scan_action.set_enabled(True)

    def show_error(self, error: Exception) -> bool:
        text = valid_utf8(str(error))
        self.error_page.set_description(GLib.markup_escape_text(text))
        self.show_page("error", f"{_('Scan failed')}. {text}")
        self.scan_finished()
        return GLib.SOURCE_REMOVE  # type: ignore[no-any-return]

    def show_results(self, residues: list[Residue], hint: Sequence[str] = ()) -> bool:
        """Show the leftovers, and what could not be checked (hint)."""
        self.checks = []
        self.residues, self.hint = residues, hint
        old = self.stack.get_child_by_name("results")
        if old is not None:
            self.stack.remove(old)
        if not residues:
            # "No leftovers" is only sure if every file could be checked.
            lines = [_("Nothing was left behind by uninstalled software."), *hint]
            # The description is read as markup: escape "&" and "<".
            self.empty_page.set_description(GLib.markup_escape_text(lines[0]))
            self.empty_page.set_child(self.unchecked_box(hint) if hint else None)
            self.action_bar.set_revealed(False)  # nothing to select
            self.show_page("empty", ". ".join([_("No leftovers found"), *hint]))
            self.scan_finished()
            return GLib.SOURCE_REMOVE  # type: ignore[no-any-return]

        page = Adw.PreferencesPage()
        page.add(self.overview(residues, hint))
        page.add(confidence_help())
        # Same order as "plumeau scan": by origin, unknown origins last.
        residues = sorted(residues, key=lambda r: (r.origin is None, r.origin or ""))
        for origin, group in groupby(residues, key=lambda r: r.origin):
            # Safety rule 4: say when the origin is unknown, never guess.
            items = list(group)
            # The title of a group is read as markup: escape "&" and "<".
            box = Adw.PreferencesGroup(
                title=GLib.markup_escape_text(shown(origin or _("Unknown origin"))),
                header_suffix=self.size_label(items),
            )
            for residue in items:
                box.add(self.row(residue))
            page.add(box)

        self.stack.add_named(page, "results")
        self.update_summary()
        found = _("Leftovers found: {count}").format(count=len(residues))
        self.show_page("results", f"{found}. {self.summary_label.get_label()}")
        self.action_bar.set_revealed(True)
        self.scan_finished()
        return GLib.SOURCE_REMOVE  # type: ignore[no-any-return]

    def overview(self, residues: list[Residue], hint: Sequence[str]) -> Any:
        """Return the top of the results: how much space the leftovers take.

        Below it, what could not be checked, with the command to check it:
        selectable, so that it can be copied.
        """
        total = Gtk.Label(label=human_size(sum(r.size for r in residues)))
        total.add_css_class("title-1")
        count = Gtk.Label(
            label=_("Leftovers found: {count}").format(count=len(residues))
        )
        count.add_css_class("dim-label")
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
        box.append(total)
        box.append(count)
        if hint:
            box.append(self.unchecked_box(hint))
        group = Adw.PreferencesGroup()
        group.add(box)
        return group

    def unchecked_box(self, hint: Sequence[str]) -> Any:
        """Say what could not be checked, with a button to check it as root."""
        label = Gtk.Label(
            label="\n".join(hint), wrap=True, justify=Gtk.Justification.CENTER
        )
        label.add_css_class("warning")
        button = Gtk.Button(
            label=_("Check with the administrator password…"),
            halign=Gtk.Align.CENTER,
        )
        button.add_css_class("pill")
        button.connect("clicked", lambda _button: self.confirm_check())
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12, margin_top=12)
        box.append(label)
        box.append(button)
        return box

    def confirm_check(self) -> None:
        """Say why the password is needed before asking for it."""
        dialog = Adw.AlertDialog(
            heading=_("Check the system files?"),
            body=_(
                "Some configuration files of removed packages are in folders "
                "that only the administrator can open, so plumeau could not "
                "tell whether they are leftovers. To look into those folders, "
                "it needs the administrator password. Nothing is changed. "
                "If you skip this, the other results stay as they are."
            ),
        )
        dialog.add_response("skip", _("Skip"))
        dialog.add_response("check", _("Check"))
        dialog.set_response_appearance("check", Adw.ResponseAppearance.SUGGESTED)
        dialog.set_close_response("skip")

        def answered(_dialog: Any, response: str) -> None:
            if response == "check":
                self.check_as_root()

        dialog.connect("response", answered)
        dialog.present(self.window)

    def check_as_root(self) -> None:
        """Scan as root in the background, then add what it found."""
        self.scan_action.set_enabled(False)
        self.action_bar.set_revealed(False)
        self.show_page("scanning", _("Scanning…"))
        self.scan_number += 1
        number = self.scan_number

        def work() -> None:
            try:
                result = check_as_root()
            except Exception as error:  # noqa: BLE001
                result = ([], str(error))
            GLib.idle_add(self.scan_ended, number, self.checked, result)

        threading.Thread(target=work, daemon=True).start()

    def checked(self, result: tuple[list[Residue], str]) -> bool:
        """Add what root found. If it failed, go on without it."""
        found, problem = result
        if problem:
            # e.g. the password was not given: keep the results as they were.
            self.toasts.add_toast(
                Adw.Toast(title=GLib.markup_escape_text(valid_utf8(problem)))
            )
            return self.show_results(self.residues, self.hint)
        known = {r.path for r in self.residues}
        return self.show_results(
            self.residues + [r for r in found if r.path not in known]
        )

    def size_label(self, residues: list[Residue]) -> Any:
        """Return the total size of a group, shown at the right of its title."""
        label = Gtk.Label(label=human_size(sum(r.size for r in residues)))
        label.add_css_class("dim-label")
        label.add_css_class("numeric")
        return label

    def row(self, residue: Residue) -> Any:
        """Return the line of one leftover, with its check box."""
        # Safety rule 2: path, size, origin (the group) and reason, all shown.
        row = Adw.ActionRow(
            title=shown(residue.description),
            subtitle=f"{shown_path(residue.path)}\n{shown(residue.reason)}",
            use_markup=False,  # paths are shown as they are, never as markup
            subtitle_lines=0,  # 0: show every line
        )

        # Right side: warning and lock icons, tags (confidence, plugin),
        # then size above date.
        if residue.caution == Caution.HIGH:
            row.add_suffix(
                Gtk.Image(
                    icon_name="dialog-warning-symbolic",
                    tooltip_text=_("May hold data you care about"),
                    css_classes=["warning"],
                )
            )
        if residue.needs_root:
            row.add_suffix(
                Gtk.Image(
                    icon_name="system-lock-screen-symbolic",
                    tooltip_text=_("Removing it will need administrator rights"),
                )
            )
        row.add_suffix(confidence_tag(residue.confidence))
        if plugins.builtin(residue.backend):
            row.add_suffix(tag(residue.backend))
        else:
            third_party = _("{name}, third-party plugin").format(name=residue.backend)
            row.add_suffix(tag(third_party, "warning"))
        size = Gtk.Label(label=human_size(residue.size), xalign=1)
        size.add_css_class("numeric")
        modified = Gtk.Label(label=residue.modified.isoformat(), xalign=1)
        modified.add_css_class("caption")
        modified.add_css_class("dim-label")
        size_and_date = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            valign=Gtk.Align.CENTER,
            width_request=80,
        )
        size_and_date.append(size)
        size_and_date.append(modified)
        row.add_suffix(size_and_date)

        check = Gtk.CheckButton(active=preselected(residue), valign=Gtk.Align.CENTER)
        row.add_prefix(check)
        row.set_activatable_widget(check)  # clicking the line ticks the box
        # libadwaita names the box after the line's title, and points its
        # description to the subtitle label, which screen readers receive
        # empty (checked with AT-SPI). Replace that link with our text.
        check.reset_relation(Gtk.AccessibleRelation.DESCRIBED_BY)
        check.update_property([Gtk.AccessibleProperty.DESCRIPTION], [spoken(residue)])
        check.connect("toggled", lambda _button: self.update_summary())

        self.checks.append((residue, check))
        return row

    def selected(self) -> list[Residue]:
        return [residue for residue, check in self.checks if check.get_active()]

    def update_summary(self) -> None:
        selected = self.selected()
        self.summary_label.set_label(summary(selected, len(self.checks)))
        self.remove_button.set_sensitive(bool(selected))

    def confirm(self) -> None:
        """Safety rule 5: say what, how much and where, then ask."""
        selected = self.selected()
        home = [r for r in selected if not r.needs_root]
        system = [r for r in selected if r.needs_root]
        lines = [summary(selected, len(self.checks))]
        if home:
            lines.append(_("To the trash: {count}").format(count=len(home)))
        if system:
            lines.append(
                _(
                    "Backed up in /var/backups/plumeau, then deleted: {count}. "
                    "Your administrator password will be asked."
                ).format(count=len(system))
            )
        dialog = Adw.AlertDialog(
            heading=_("Remove the selected leftovers?"), body="\n".join(lines)
        )
        dialog.add_response("cancel", _("Cancel"))
        dialog.add_response("remove", _("Remove"))
        dialog.set_response_appearance("remove", Adw.ResponseAppearance.DESTRUCTIVE)
        dialog.set_close_response("cancel")

        def answered(_dialog: Any, response: str) -> None:
            if response == "remove":
                self.remove(selected)

        dialog.connect("response", answered)
        dialog.present(self.window)

    def remove(self, selected: list[Residue]) -> None:
        """Remove in the background, then scan again to show what is left."""
        self.scan_action.set_enabled(False)
        self.action_bar.set_revealed(False)
        self.show_page("removing", _("Removing…"))

        def work() -> None:
            # Any failure is shown, so that the window never stays on
            # "Removing…" for ever.
            try:
                errors, backup = clean(selected)
            except Exception as error:  # noqa: BLE001
                errors, backup = [str(error)], None
            GLib.idle_add(self.removed, selected, errors, backup)

        threading.Thread(target=work, daemon=True).start()

    def removed(
        self, selected: list[Residue], errors: list[str], backup: Path | None
    ) -> bool:
        # The backup, how to restore it, how to reinstall: worth keeping on
        # screen until the user closes it, unlike a toast.
        lines = errors + notes(selected, backup)
        if lines:
            heading = _("Some leftovers were not removed") if errors else _("Done.")
            dialog = Adw.AlertDialog(
                heading=heading, body=valid_utf8("\n\n".join(lines))
            )
            dialog.add_response("close", _("Close"))
            dialog.present(self.window)
        else:
            self.toasts.add_toast(Adw.Toast(title=_("Done.")))
        self.scan()
        return GLib.SOURCE_REMOVE  # type: ignore[no-any-return]

    def scan_finished(self) -> None:
        self.scan_action.set_enabled(True)
        self.rescan_button.set_visible(True)


def run(argv: list[str]) -> int:
    """Start the application and return its exit code when it ends."""
    # Without a screen (e.g. over SSH), GTK would print pages of warnings.
    if Gdk.Display.get_default() is None:
        print(
            _(
                "plumeau-gtk needs a graphical session. In a terminal, use: plumeau scan"
            ),
            file=sys.stderr,
        )
        return 1
    app = Adw.Application(application_id=APP_ID)

    def activate(app: Any) -> None:
        # A second launch brings the open window forward instead of
        # opening another one.
        window = app.get_active_window()
        if window is None:
            window = Window(app).window
        window.present()

    def startup(app: Any) -> None:
        # Load our few styles once GTK is ready to draw.
        style = Gtk.CssProvider()
        style.load_from_string(CSS)
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(), style, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

    app.connect("startup", startup)
    app.connect("activate", activate)
    app.set_accels_for_action("win.scan", ["<Control>r", "F5"])
    quit_action = Gio.SimpleAction(name="quit")
    quit_action.connect("activate", lambda *_args: app.quit())
    app.add_action(quit_action)
    app.set_accels_for_action("app.quit", ["<Control>q"])
    return app.run(argv)  # type: ignore[no-any-return]
