#!/usr/bin/env python3
"""What Debian's own tests find left on the system after a purge.

    piuparts.py fetch    download the trixie reports into out/piuparts.json
    piuparts.py report   most common leftover folders, Markdown

piuparts (piuparts.debian.org) installs, removes and purges every Debian
package in a clean system, and lists what is still there after the purge.
Its reports list two kinds of problems: files that no package owns any more
("unowned"), and files still owned by another package ("owned"). Only the
logs carry the paths, so this script downloads each log and keeps the
"Package purging left files on system" block.

About 15,000 logs for trixie: around 20 minutes with 12 downloads at a time.
"""

import argparse
import json
import re
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAVED = HERE / "out" / "piuparts.json"
BASE = "https://piuparts.debian.org/trixie/"
PAGES = ["unowned_files_after_purge_issue.html", "owned_files_after_purge_issue.html"]


# Left by the helper packages a minimal test system installs along the way
# (fontconfig, debconf, systemd): every real system already has them, so
# they say nothing about the package tested.
SHARED = (
    "/etc/fonts/conf.d",
    "/var/cache/debconf",
    "/root/",
    "/etc/default/locale",
    "/etc/vconsole.conf",
    "/var/lib/private",
    "/var/cache/private",
    "/var/log/private",
    "/etc/systemd",
    "/var/lib/systemd",
    "/var/lib/portables",
    "/var/lib/machines",
    "/etc/motd.d",
    "/etc/issue.d",
    "/usr/",
)


def download(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "plumeau-survey"})
    with urllib.request.urlopen(request, timeout=120) as answer:
        text: str = answer.read().decode(errors="replace")
    return text


def left_files(log: str) -> tuple[str, list[str]]:
    """Package name and the paths listed after a purge, one log."""
    package = log.removeprefix("pass/").split("_")[0]
    try:
        text = download(BASE + log)
    except OSError:
        return package, []
    paths, inside = [], False
    for line in text.splitlines():
        if "Package purging left files on system" in line:
            inside = True
        elif inside and line.strip().startswith("/"):
            # "/var/lib/mysql/<tab> not owned" -> "/var/lib/mysql". A path
            # still owned by another package (a shared folder) is skipped.
            if "not owned" in line:
                paths.append(line.split("\t")[0].split(" -> ")[0].strip().rstrip("/"))
        elif inside and line.strip():
            inside = False
    return package, paths


def cmd_fetch(args: argparse.Namespace) -> None:
    logs = sorted(
        {
            log
            for page in PAGES
            for log in re.findall(r'href="(pass/[^"]+\.log)"', download(BASE + page))
        }
    )
    with ThreadPoolExecutor(12) as pool:
        found = dict(pool.map(left_files, logs))
    SAVED.parent.mkdir(exist_ok=True)
    SAVED.write_text(json.dumps(found, indent=1))
    print(f"{len(found)} packages, saved in {SAVED}")


def cmd_report(args: argparse.Namespace) -> None:
    found: dict[str, list[str]] = json.loads(SAVED.read_text())
    own = {
        package: [p for p in paths if not p.startswith(SHARED)]
        for package, paths in found.items()
    }
    # Count each folder (/var/lib/mysql) once per package.
    folders: Counter[str] = Counter()
    for paths in own.values():
        folders.update({"/".join(p.split("/")[:4]) for p in paths})
    print(f"{len(found)} packages flagged by piuparts, ", end="")
    print(
        f"{sum(1 for p in own.values() if p)} once shared helper files are left out\n"
    )
    print("| Folder | Packages leaving something there |")
    print("|---|---|")
    for folder, count in folders.most_common(args.top):
        print(f"| `{folder}` | {count} |")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    commands = parser.add_subparsers(required=True)
    commands.add_parser("fetch").set_defaults(run=cmd_fetch)
    report = commands.add_parser("report")
    report.add_argument("--top", type=int, default=40)
    report.set_defaults(run=cmd_report)
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
