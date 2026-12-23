#!/usr/bin/env python3
"""Survey what AppImages leave in the home folder once their file is deleted.

Same measure as survey_native.py, for AppImages. An AppImage is one file that
the user downloads, runs and deletes: nothing records that it was there.

    survey_appimage.py list [FILE]     find the download addresses (see below)
    survey_appimage.py run [NAME...]   download, launch, delete, compare
        [--jobs N] [--skip-done]       (every app of the list by default)
        [--shard I/N]                  one part of the list, for N machines
    survey_appimage.py report          Markdown table from the results
    survey_appimage.py cleanup         remove the Docker image

`list` reads the AppImage project's catalogue and asks GitHub for the last
release of each app, so it needs a token in GITHUB_TOKEN. FILE adds apps from
elsewhere: a JSON object, name -> address. It writes out/appimages.json.

The file is placed in ~/Applications, where the desktop integration tools put
it, and unpacked by itself (--appimage-extract) instead of being mounted:
mounting needs rights that a container should not give to an unknown program.
The app gets the same variables as if it were mounted ($APPIMAGE, $APPDIR).
"""

import argparse
import configparser
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from survey import (
    LABEL,
    OUT,
    cell,
    fetch_json,
    human,
    in_parallel,
    new_roots,
    ran_text,
    run_container,
    snapshot,
)
from survey_native import HOME_FOLDERS, imitate_desktop, is_shared, launch

IMAGE = "plumeau-survey-appimage:latest"
BASE = "debian:trixie-slim"
CATALOGUE = "https://appimage.github.io/feed.json"
LIST = OUT / "appimages.json"
RESULTS = OUT / "results-appimage"
FAILURES = OUT / "failures-appimage"
HOME = Path("/home/tester")
APPDIR = Path("/opt/appdir")

# An AppImage counts on what every desktop has (its "excludelist"), and often
# on GTK, WebKit or FUSE too.
DOCKERFILE = (
    f"""\
FROM {BASE}
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y \\
       --no-install-recommends xvfb xauth dbus dbus-x11 python3 procps \\
       ca-certificates curl file git libarchive-tools xdg-utils \\
       desktop-file-utils shared-mime-info zenity fontconfig fonts-dejavu-core \\
       fuse3 libfuse2t64 libnss3 libgtk-3-0t64 libgtk-4-1 libadwaita-1-0 \\
       libwebkit2gtk-4.1-0 libxkbcommon-x11-0 libegl1 libopengl0 libgl1 \\
       libgl1-mesa-dri libglu1-mesa libgles2 libvulkan1 mesa-vulkan-drivers \\
       libxfixes3 libxi6 libxss1 libxtst6 libsm6 libxinerama1 libxcursor1 \\
       libxrandr2 libxdo3 libasound2t64 libpulse0 libjack-jackd2-0 libcups2t64 \\
       libgbm1 libsecret-1-0 libnotify4 libayatana-appindicator3-1 libusb-1.0-0 \\
       libxcb-cursor0 libxcb-xinerama0 libxcb-icccm4 libxcb-keysyms1 \\
       libxcb-shape0 libxcb-image0 libxcb-xkb1 libxcb-render-util0 \\
       libxcb-randr0 libxcb-util1 libxft2 libdecor-0-0 libdbus-glib-1-2 \\
       libgtk2.0-0t64 libpipewire-0.3-0t64 libva-x11-2 libva-drm2 \\
       libva-wayland2 libvlc5 python3-gi gir1.2-gtk-3.0 gir1.2-gtk-4.0 \\
       gir1.2-adw-1 libgomp1 gstreamer1.0-plugins-base \\
       gstreamer1.0-plugins-good gstreamer1.0-libav \\
    && rm -rf /var/lib/apt/lists/*
"""
    + HOME_FOLDERS
)

# ---------------------------------------------------------------- list ----

RELEASES = """
r%d: repository(owner: %s, name: %s) { stargazerCount
  releases(first: 8, orderBy: {field: CREATED_AT, direction: DESC}) { nodes {
    isPrerelease releaseAssets(first: 100) { nodes { name downloadUrl size } }
  } } }"""

OTHER_CPU = re.compile(
    r"aarch64|arm64|armhf|armv[67]|i[36]86|ia32|x86[-_.]32|riscv|loong|ppc64|s390",
    re.IGNORECASE,
)


def letters(name: str) -> str:
    return re.sub(r"[^a-z0-9]", "", name.lower())


def pick(name: str, releases: list[dict[str, Any]]) -> dict[str, Any] | None:
    """The AppImage for an ordinary PC, in the newest release that has one."""
    # finished versions first; sorted() keeps the newest first in each group
    for release in sorted(releases, key=lambda r: bool(r["isPrerelease"])):
        found: list[dict[str, Any]] = [
            asset
            for asset in release["releaseAssets"]["nodes"]
            if asset["name"].lower().endswith(".appimage")
            and not OTHER_CPU.search(asset["name"])
        ]
        if found:
            # a project may publish several apps, or several variants of one:
            # take the one named like the app, then the plainest name
            return min(
                found,
                key=lambda a: (
                    letters(name) not in letters(a["name"]),
                    len(a["name"]),
                    a["name"],
                ),
            )
    return None


def github(query: str) -> dict[str, Any]:
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query}).encode(),
        {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"},
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        # a deleted project gives an error and a null, next to the others
        data: dict[str, Any] = json.load(response).get("data") or {}
    return data


def cmd_list(args: argparse.Namespace) -> None:
    apps: list[dict[str, Any]] = []
    on_github: list[tuple[str, str]] = []
    for item in fetch_json(CATALOGUE)["items"]:
        links = {link["type"]: link["url"] for link in item.get("links") or []}
        if re.fullmatch(r"[\w.-]+/[\w.-]+", links.get("GitHub", "")):
            on_github.append((item["name"], links["GitHub"]))
        elif links.get("Download"):
            # openSUSE's ".mirrorlist" is a page about the file next to it
            url = links["Download"].removesuffix(".mirrorlist")
            apps.append({"name": item["name"], "url": url})
    if args.extra:
        extra = json.loads(args.extra.read_text())
        apps += [{"name": name, "url": url} for name, url in extra.items()]
    missing = []
    for start in range(0, len(on_github), 15):
        group = on_github[start : start + 15]
        query = "".join(
            RELEASES % (n, *map(json.dumps, repo.split("/")))
            for n, (_, repo) in enumerate(group)
        )
        answer = github("{" + query + "}")
        for n, (name, repo) in enumerate(group):
            data = answer.get(f"r{n}")
            asset = pick(name, data["releases"]["nodes"]) if data else None
            if data and asset:
                apps.append(
                    {
                        "name": name,
                        "url": asset["downloadUrl"],
                        "repo": repo,
                        "stars": data["stargazerCount"],
                    }
                )
            else:
                missing.append(repo)
    # the same file can be listed under two names
    unique = {app["url"]: app for app in reversed(apps)}
    kept = sorted(unique.values(), key=lambda a: (-a.get("stars", 0), a["name"]))
    names: set[str] = set()
    for app in kept:  # two different apps can have the same name
        while app["name"].lower() in names:
            app["name"] += "-bis"
        names.add(app["name"].lower())
    LIST.write_text(json.dumps(kept, indent=1) + "\n")
    print(f"{len(kept)} apps, {len(missing)} projects without a usable AppImage")


# ----------------------------------------------------------------- run ----


def cmd_run(args: argparse.Namespace) -> None:
    if subprocess.run(
        ["docker", "image", "inspect", IMAGE], check=False, capture_output=True
    ).returncode:
        subprocess.run(
            ["docker", "build", "-q", "--label", LABEL, "-t", IMAGE, "-"],
            check=True,
            input=DOCKERFILE.encode(),
            env={**os.environ, "DOCKER_BUILDKIT": "0"},
        )
    RESULTS.mkdir(parents=True, exist_ok=True)
    FAILURES.mkdir(parents=True, exist_ok=True)
    apps = {app["name"]: app for app in json.loads(LIST.read_text())}
    names = args.names or list(apps)
    part, parts = map(int, args.shard.split("/"))
    names = names[part - 1 :: parts]
    if args.skip_done:
        names = [n for n in names if not (RESULTS / f"{n}.json").exists()]
    here = os.path.dirname(os.path.abspath(__file__))

    def work(name: str, slot: int) -> str:
        script = ["python3", "/survey/survey_appimage.py", "inside"]
        output, error = run_container(
            ["-v", f"{here}:/survey:ro", IMAGE, *script, apps[name]["url"]]
            + ["--seconds", str(args.seconds)]
        )
        if error:
            (FAILURES / f"{name}.txt").write_text(error + "\n")
            return f"   FAILED:\n{error}"
        data = {"package": name, **apps[name], **json.loads(output)}
        (RESULTS / f"{name}.json").write_text(json.dumps(data, indent=2))
        return (
            f"   exit code: {data['exit_code']}, "
            f"leftovers: {[item['path'] for item in data['leftovers']]}"
        )

    in_parallel(names, args.jobs, work)


# ------------------------------------------- inside the container only ----


def download(url: str) -> Path:
    """Save the AppImage in ~/Applications, as an ordinary user would."""
    folder = HOME / "Applications"
    folder.mkdir()
    curl = ["curl", "-fsSL", "--retry", "3", "--retry-all-errors", "-A", "Mozilla/5.0"]
    curl += ["-o", str(folder / "download"), "-w", "%{url_effective}", url]
    got = subprocess.run(curl, check=False, capture_output=True, text=True)
    if got.returncode != 0:
        sys.exit(f"download failed: {got.stderr}")
    with open(folder / "download", "rb") as file:
        if file.read(4) != b"\x7fELF":
            sys.exit("not an AppImage (not a program)")
    # the name in the address, or where it leads, or a plain one if none has it
    name = "app.AppImage"
    for address in (got.stdout, url):
        last = urllib.parse.unquote(address.split("?")[0]).rsplit("/", 1)[-1]
        if last.lower().endswith(".appimage"):
            name = last
    path = (folder / "download").rename(folder / name)
    path.chmod(0o755)
    for owned in (folder, path):
        shutil.chown(owned, "tester", "tester")
    return path


def unpack(app: Path) -> None:
    """Unpack the AppImage in APPDIR, read only for the app, as when mounted."""
    work = Path("/var/tmp/unpack")
    work.mkdir()
    shutil.chown(work, "tester", "tester")
    as_user = ["runuser", "-u", "tester", "--"]
    error = ""
    # the oldest AppImages (type 1) are disk images, which bsdtar can read
    for command in ([str(app), "--appimage-extract"], ["bsdtar", "-xf", str(app)]):
        try:
            result = subprocess.run(
                as_user + command,
                check=False,
                capture_output=True,
                text=True,
                errors="replace",
                cwd=work,
                timeout=400,
            )
            error += result.stderr[-500:]
        except (subprocess.TimeoutExpired, OSError) as problem:
            error += str(problem)
        for start in (*work.glob("*/AppRun"), *work.glob("AppRun")):
            start.parent.resolve().rename(APPDIR)
            subprocess.run(["chown", "-R", "-h", "root:root", APPDIR], check=True)
            subprocess.run(["chmod", "-R", "a+rX,go-w", APPDIR], check=True)
            return
    sys.exit(f"cannot unpack it:\n{error}")


def menu_entry() -> tuple[str, dict[str, str]]:
    """The .desktop file at the top of the AppImage: its name and content."""
    for file in sorted(APPDIR.glob("*.desktop")):
        entry = configparser.ConfigParser(interpolation=None, strict=False)
        entry.optionxform = str  # type: ignore[assignment, method-assign]
        try:
            entry.read_string(file.read_text(errors="replace"))
            return file.name, dict(entry["Desktop Entry"])
        except (OSError, configparser.Error, KeyError):
            continue
    return "", {}


def mentions(new: list[str]) -> list[dict[str, str]]:
    """New files that point to the AppImage: broken once it is deleted.

    Such as a menu entry that starts it. Logs and caches do not count.
    """
    places = (str(HOME / "Applications"), str(APPDIR))
    found = []
    for path in new:
        file = HOME / path.removeprefix("~/")
        if "cache" in path.lower() or path.endswith(".log"):
            continue
        if file.is_symlink():
            text = os.readlink(file)
        elif file.is_file() and file.stat().st_size < 200_000:
            text = file.read_text(errors="replace")
        else:
            continue
        for line in text.splitlines():
            if "\0" not in line and any(place in line for place in places):
                found.append({"path": path, "line": line[:300]})
                break
    return found[:20]


def cmd_inside(args: argparse.Namespace) -> None:
    imitate_desktop()
    app = download(args.url)
    size = app.stat().st_size
    with app.open("rb") as file:
        kind = file.read(11)[8:]  # "AI" then 1 or 2
    unpack(app)
    desktop_file, entry = menu_entry()
    command = [str(APPDIR / "AppRun")]
    # Chromium's own sandbox cannot start in a container (see EXTRA_ARGS in
    # survey_native.py); this file is in every app built on it
    chromium = any(APPDIR.rglob("*_100_percent.pak"))
    if chromium:
        command.append("--no-sandbox")
    if entry.get("Terminal", "").lower() == "true":
        in_terminal = "stty rows 40 cols 120; " + " ".join(command)
        command = ["script", "-qec", in_terminal, "/dev/null"]
    session = [f"--chdir={HOME}", f"APPIMAGE={app}", f"APPDIR={APPDIR}"]
    session += [f"ARGV0={app}", f"OWD={HOME}", "QTWEBENGINE_DISABLE_SANDBOX=1"]
    before = snapshot()

    run, exit_code = launch(
        command, args.seconds, session=("env", *session, "dbus-run-session", "--")
    )

    app.unlink(missing_ok=True)  # an app that updates itself may have moved it
    after = snapshot()
    new = sorted(set(after) - set(before))
    json.dump(
        {
            "file": app.name,
            "file_size": size,
            "type": kind[2] if kind[:2] == b"AI" else None,
            "desktop_file": desktop_file,
            "desktop_name": entry.get("Name", ""),
            "chromium": chromium,
            "command": command,
            "still_running_at_stop": "APP_STILL_RUNNING" in run.stdout,
            "exit_code": exit_code,
            "log_tail": (run.stdout + run.stderr).splitlines()[-15:],
            "leftovers": [
                {
                    "path": path,
                    "size": size,
                    "contents": [
                        p
                        for p in new
                        if p.startswith(path + "/")
                        and p.count("/") <= path.count("/") + 2
                    ][:15],
                }
                for path, size in new_roots(before, after).items()
            ],
            "points_to_the_appimage": mentions(new),
        },
        sys.stdout,
        indent=2,
    )


# -------------------------------------------------------------- report ----


def cmd_report(args: argparse.Namespace) -> None:
    print(
        "| AppImage | Ran | Left in the home once the file is deleted (observed) "
        "| Also written, shared with other apps |"
    )
    print("|---|---|---|---|")
    for file in sorted(RESULTS.glob("*.json")):
        data = json.loads(file.read_text())
        own: list[str] = []
        shared: list[str] = []
        for item in data["leftovers"]:
            text = f"`{item['path']}` ({human(item['size'])})"
            (shared if is_shared(item["path"]) else own).append(text)
        print(
            f"| {data['package']} | {ran_text(data)} | {cell(own)} | {cell(shared)} |"
        )


def cmd_cleanup(args: argparse.Namespace) -> None:
    subprocess.run(["docker", "image", "rm", IMAGE, BASE], check=False)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    find = sub.add_parser("list")
    find.add_argument("extra", nargs="?", type=Path)
    run = sub.add_parser("run")
    run.add_argument("names", nargs="*")
    run.add_argument("--seconds", type=int, default=90)
    run.add_argument("--jobs", type=int, default=1, help="apps run at the same time")
    run.add_argument("--skip-done", action="store_true", help="skip measured apps")
    run.add_argument("--shard", default="1/1", help="I/N: part I of N of the list")
    inside = sub.add_parser("inside")  # used by `run`, inside the container
    inside.add_argument("url")
    inside.add_argument("--seconds", type=int, default=90)
    sub.add_parser("report")
    sub.add_parser("cleanup")
    args = parser.parse_args()
    if args.command != "inside":
        OUT.mkdir(exist_ok=True)
    globals()[f"cmd_{args.command}"](args)


if __name__ == "__main__":
    main()
