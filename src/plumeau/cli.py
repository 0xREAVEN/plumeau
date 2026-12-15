"""Command line interface: "plumeau scan" and "plumeau clean"."""

import argparse
import subprocess
import sys
from itertools import groupby

from plumeau import _, plugins, selection
from plumeau.clean import clean
from plumeau.model import Residue, to_json
from plumeau.selection import human_size


def main(argv: list[str] | None = None) -> int:
    """Run the command and return its exit code (0 on success)."""
    parser = argparse.ArgumentParser(
        prog="plumeau",
        description=_("Find and explain files left behind by uninstalled software."),
    )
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
    except plugins.PluginError as error:
        # Stop rather than show a partial result.
        print(_("plumeau: scan failed: {error}").format(error=error), file=sys.stderr)
        if isinstance(error.__cause__, subprocess.CalledProcessError):
            # What the failed command said, e.g. "dpkg: database locked".
            print(error.__cause__.stderr.strip(), file=sys.stderr)
        return 1

    if args.command == "scan":
        print(to_json(residues) if args.json else table(residues))
        return 0
    return clean_command(residues, args.paths, args.dry_run, args.yes)


def clean_command(
    residues: list[Residue], paths: list[str], dry_run: bool, yes: bool
) -> int:
    """Show what will be removed, ask, remove, then say what happened."""
    if paths:
        # Only what the scan found can be removed, never any path.
        by_path = {str(r.path): r for r in residues}
        unknown = [p for p in paths if p not in by_path]
        if unknown:
            print(
                _("plumeau: not a leftover: {path}").format(path=unknown[0]),
                file=sys.stderr,
            )
            return 1
        # dict.fromkeys drops a path given twice, keeping the order.
        selected = [by_path[p] for p in dict.fromkeys(paths)]
    else:
        # Safety rule 3: only what would be ticked in advance.
        selected = [r for r in residues if selection.preselected(r)]
    if not selected:
        print(_("Nothing to remove."))
        return 0

    # Safety rule 5: a summary before any action.
    for r in selected:
        where = (
            _("backed up, then deleted (administrator password)")
            if r.needs_root
            else _("to the trash")
        )
        print(f"  {r.path}  ({human_size(r.size)}) -> {where}")
    print(selection.summary(selected, len(residues)))
    if dry_run:
        return 0
    if not yes and not confirmed():
        print(_("Nothing removed."))
        return 0

    errors, backup = clean(selected)
    if backup is not None:
        print(_("Backup of the system files: {path}").format(path=backup))
    for error in errors:
        print(_("plumeau: not removed: {error}").format(error=error), file=sys.stderr)
    if errors:
        return 1
    print(_("Done."))
    return 0


def confirmed() -> bool:
    """Ask before removing. No answer, e.g. no keyboard in a script, is no."""
    try:
        answer = input(_("Remove? [y/N] "))
    except EOFError:
        print()
        return False
    return answer.strip().lower() in ("y", "o")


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
        lines.append(origin or _("Unknown origin"))
        for r in group:
            # Safety rule 2: path, size, origin and reason for each item.
            # Say which plugin found it, and warn when it is not one of ours.
            found_by = (
                r.backend
                if plugins.builtin(r.backend)
                else _("{name}, third-party plugin").format(name=r.backend)
            )
            details = f"{human_size(r.size)}, {r.confidence}, {r.modified}, {found_by}"
            lines.append(f"  {r.path}  ({details})")
            lines.append(f"    {r.description}")
            lines.append(f"    {r.reason}")
        lines.append("")
    total = human_size(sum(r.size for r in residues))
    lines.append(
        _("Leftovers: {count}, total size: {total}").format(
            count=len(residues), total=total
        )
    )
    return "\n".join(lines)
