"""Command line interface: "plumeau scan" and "plumeau scan --json"."""

import argparse
import subprocess
import sys
from itertools import groupby

from plumeau import _, plugins
from plumeau.model import Residue, to_json


def main(argv: list[str] | None = None) -> int:
    """Run the command and return its exit code (0 on success)."""
    parser = argparse.ArgumentParser(
        prog="plumeau",
        description=_("Find and explain files left behind by uninstalled software."),
    )
    commands = parser.add_subparsers(dest="command", required=True)
    scan = commands.add_parser("scan", help=_("list leftovers, change nothing"))
    scan.add_argument("--json", action="store_true", help=_("print JSON for scripts"))
    scan.add_argument(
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

    print(to_json(residues) if args.json else table(residues))
    return 0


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


def human_size(size: float) -> str:
    """Return a size in bytes as text, e.g. 48213 -> "48.2 kB"."""
    for unit in ["B", "kB", "MB"]:
        if size < 1000:
            return f"{size} B" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1000
    return f"{size:.1f} GB"
