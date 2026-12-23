"""Command line interface: "plumeau scan" and "plumeau clean"."""

import argparse
import os
import subprocess
import sys
from itertools import groupby
from pathlib import Path

from plumeau import _, __version__, deb, plugins, rpm, selection
from plumeau.clean import clean, notes
from plumeau.model import Residue, to_json
from plumeau.selection import confidence_text, human_size, shown, shown_path


def main(argv: list[str] | None = None) -> int:
    """Run the command and return its exit code (0 on success)."""
    parser = argparse.ArgumentParser(
        prog="plumeau",
        description=_("Find and explain files left behind by uninstalled software."),
    )
    # The first thing to ask in a bug report: which version?
    parser.add_argument("--version", action="version", version=f"plumeau {__version__}")
    commands = parser.add_subparsers(dest="command", required=True)
    scan = commands.add_parser("scan", help=_("list leftovers, change nothing"))
    scan.add_argument("--json", action="store_true", help=_("print JSON for scripts"))
    remove = commands.add_parser(
        "clean",
        help=_("remove leftovers, after showing them and asking"),
        description=_(
            "Without PATH, remove the leftovers that are sure and hold nothing "
            "precious. Files of your home go to the trash; system files are "
            "backed up in /var/backups/plumeau, then deleted."
        ),
    )
    remove.add_argument(
        "paths", nargs="*", metavar="PATH", help=_("remove only these leftovers")
    )
    remove.add_argument(
        "--dry-run", action="store_true", help=_("show what would be done, do nothing")
    )
    remove.add_argument("--yes", action="store_true", help=_("do not ask to confirm"))
    for command in (scan, remove):
        command.add_argument(
            "--disable",
            action="append",
            default=[],
            metavar="PLUGIN",
            help=_("do not run this plugin (can be repeated)"),
        )
    args = parser.parse_args(argv)

    try:
        residues = plugins.scan(set(args.disable))
        # Files we may not look at without administrator rights: the list
        # is not complete, say so (after the result, on stderr, so that
        # the JSON on stdout stays as it is).
        unchecked = []
        if "deb" not in args.disable:
            unchecked += deb.unchecked()
        if "rpm" not in args.disable:
            unchecked += rpm.unchecked()
        hint = deb.unchecked_hint(unchecked)
    except (plugins.PluginError, subprocess.CalledProcessError, ValueError) as error:
        # Stop rather than show a partial result.
        print(_("plumeau: scan failed: {error}").format(error=error), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        # Ctrl+C during a long scan (a big or slow home folder): stop
        # quietly, print nothing, and return the usual code for Ctrl+C.
        print(_("plumeau: scan cancelled"), file=sys.stderr)
        return 130

    try:
        if args.command == "scan":
            print(to_json(residues) if args.json else table(residues))
            sys.stdout.flush()
            for line in hint:
                print(line, file=sys.stderr)
            return 0
        for line in hint:
            print(line, file=sys.stderr)
        code = clean_command(residues, args.paths, args.dry_run, args.yes)
        sys.stdout.flush()
        return code
    except KeyboardInterrupt:
        print(_("plumeau: cancelled"), file=sys.stderr)
        return 130
    except OSError as error:
        # The reader of our output went away, e.g. "plumeau scan | head":
        # not our error. Anything else is, e.g. "plumeau scan > report" on
        # a full disk. Send what is left to /dev/null, so that Python does
        # not fail again while flushing it on exit.
        if not isinstance(error, BrokenPipeError):
            print(f"plumeau: {error}", file=sys.stderr)
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        return 1


def clean_command(
    residues: list[Residue], paths: list[str], dry_run: bool, yes: bool
) -> int:
    """Show what will be removed, ask, remove, then say what happened."""
    if paths:
        # Only what the scan found can be removed, never any path.
        selected = []
        for path in paths:
            found = find(residues, path)
            if found is None:
                print(
                    _("plumeau: not a leftover: {path}").format(path=path),
                    file=sys.stderr,
                )
                return 1
            selected.append(found)
        # dict.fromkeys drops a leftover named twice, keeping the order,
        # e.g. once as "/home/ada/x" and once as "~/x".
        selected = list(dict.fromkeys(selected))
    else:
        # Safety rule 3: only what would be ticked in advance.
        selected = [r for r in residues if selection.preselected(r)]
    if not selected:
        if residues:
            # Do not let the user believe that the scan found nothing.
            print(
                _(
                    "Nothing is selected in advance. See the leftovers with "
                    '"plumeau scan", then name the ones to remove: '
                    "plumeau clean <path>"
                )
            )
        else:
            print(_("Nothing to remove."))
        return 0

    # Safety rule 5: a summary before any action.
    for r in selected:
        where = (
            _("backed up, then deleted (administrator password)")
            if r.needs_root
            else _("to the trash")
        )
        print(f"  {shown_path(r.path)}  ({human_size(r.size)}) -> {where}")
    # flush: when the output goes to a file or another program, Python keeps
    # it for later, but the summary must come before the password prompt.
    print(selection.summary(selected, len(residues)), flush=True)
    if dry_run:
        return 0
    if not yes and not confirmed():
        print(_("Nothing removed."))
        return 0

    errors, backup = clean(selected)
    for error in errors:
        print(_("plumeau: not removed: {error}").format(error=error), file=sys.stderr)
    for line in notes(selected, backup):
        print(line)
    if errors:
        return 1
    print(_("Done."))
    return 0


def find(residues: list[Residue], path: str) -> Residue | None:
    """Return the leftover that path names, or None.

    A path may be given as it is, or as plumeau shows it ("~/...").
    Path() drops a trailing "/" (added by the Tab key after a folder name)
    and doubled ones. The real name is looked for first: a file may be
    really named "a\\xffb", the way another file is shown because its
    name holds the byte 0xff. Typing that name must never pick the other.
    """
    path = str(Path(path))
    for r in residues:
        if str(r.path) == path:
            return r
    for r in residues:
        if shown_path(r.path) == path:
            return r
    return None


def confirmed() -> bool:
    """Ask before removing. No answer, e.g. no keyboard in a script, is no."""
    try:
        answer = input(_("Remove? [y/N] "))
    except (EOFError, KeyboardInterrupt):  # no keyboard, or Ctrl+C
        print()
        return False
    return answer.strip().lower() in ("y", "yes", "o", "oui")


def table(residues: list[Residue]) -> str:
    """Return the residues as readable text, grouped by origin."""
    if not residues:
        return _("No leftovers found.")
    # Sort by origin so that groupby() gets each group in one piece;
    # unknown origins (None) come last.
    residues = sorted(residues, key=lambda r: (r.origin is None, r.origin or ""))
    lines = []
    for origin, group in groupby(residues, key=lambda r: r.origin):
        # Safety rule 4: say when the origin is unknown, never guess.
        lines.append(shown(origin or _("Unknown origin")))
        for r in group:
            # Safety rule 2: path, size, origin and reason for each item.
            # Say which plugin found it, and warn when it is not one of ours.
            found_by = (
                r.backend
                if plugins.builtin(r.backend)
                else _("{name}, third-party plugin").format(name=r.backend)
            )
            confidence = confidence_text(r.confidence)
            details = f"{human_size(r.size)}, {confidence}, {r.modified}, {found_by}"
            lines.append(f"  {shown_path(r.path)}  ({details})")
            lines.append(f"    {shown(r.description)}")
            lines.append(f"    {shown(r.reason)}")
        lines.append("")
    total = human_size(sum(r.size for r in residues))
    lines.append(
        _("Leftovers: {count}, total size: {total}").format(
            count=len(residues), total=total
        )
    )
    return "\n".join(lines)
