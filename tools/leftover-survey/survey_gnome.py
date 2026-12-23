#!/usr/bin/env python3
"""Same survey as survey.py, for GNOME Shell extensions (extensions.gnome.org).

An extension is a folder of JavaScript that runs inside GNOME Shell, the
program that draws the GNOME desktop. It needs no package and no administrator:
it is unpacked in ~/.local/share/gnome-shell/extensions.

    survey_gnome.py list                   every extension of the site -> out/
    survey_gnome.py images                 build the two test desktops
    survey_gnome.py run [UUID...]          install, use, remove, compare
        [--shell 48|50] [--jobs N]         ... without UUID: every extension
        [--skip-done] [--results FOLDER]
    survey_gnome.py report                 Markdown table from the results
    survey_gnome.py cleanup                remove the images

A UUID is the name of an extension, such as gsconnect@andyholmes.github.io.
Two desktops are used: Debian 13 (GNOME 48) for every extension that supports
it, Fedora 44 (GNOME 50) for the others that support GNOME 49 or 50.

For each extension, in a fresh container whose GNOME session was already
opened once:
  1. note the files of the home and the settings of dconf ("before"). dconf is
     the one file, ~/.config/dconf/user, where GNOME programs keep settings;
  2. install the extension, start GNOME Shell without a screen, turn the
     extension on, wait, then open its preferences window;
  3. remove it with `gnome-extensions uninstall`, which asks GNOME Shell to do
     it, like the Extensions app and the web site;
  4. close the session and compare: what is new is a leftover.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from survey import (
    HOME,
    LABEL,
    OUT,
    cell,
    docker,
    fetch_json,
    human,
    in_parallel,
    new_roots,
    run_container,
    snapshot,
)
from survey_native import HOME_FOLDERS, is_shared

SITE = "https://extensions.gnome.org"
INDEX = OUT / "gnome-extensions.json"
ZIPS = OUT / "gnome-extensions"
RESULTS = "results-gnome"

# The desktop as each distribution installs it, plus what the survey needs:
# python3-dbusmock imitates the system services a container does not have. The
# libraries named "gir1.2-..." are the ones extensions ask the user to install.
DOCKERFILES = {
    "48": """\
FROM debian:trixie-slim
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y \\
       gnome-core dbus dconf-cli python3-dbusmock procps openssl python3-nautilus \\
       gir1.2-gtop-2.0 gir1.2-gda-5.0 gir1.2-gmenu-3.0 gir1.2-ecal-2.0 \\
       gir1.2-ebook-1.2 gir1.2-goa-1.0 gir1.2-gudev-1.0 gir1.2-gsound-1.0 \\
       gir1.2-vte-3.91 gir1.2-dbusmenu-glib-0.4 gir1.2-webkit-6.0 \\
    && rm -rf /var/lib/apt/lists/*
"""
    + HOME_FOLDERS,
    "50": """\
FROM quay.io/fedora/fedora:44
RUN dnf install -y @gnome-desktop dbus-daemon dconf python3-dbusmock procps-ng \\
       openssl nautilus-python gnome-extensions-app libgtop2 libgda \\
    && dnf clean all
"""
    + HOME_FOLDERS,
}

# Turned on, then removed, when the image is built. What GNOME itself writes the
# first time is then part of "before", and not mistaken for a leftover.
CONTROL = "control@plumeau"
CONTROL_FILES = {
    "extension.js": """\
import {Extension} from 'resource:///org/gnome/shell/extensions/extension.js';
export default class Control extends Extension { enable() {} disable() {} }
""",
    "prefs.js": """\
import Adw from 'gi://Adw';
import {ExtensionPreferences} from
    'resource:///org/gnome/Shell/Extensions/js/extensions/prefs.js';
export default class Prefs extends ExtensionPreferences {
    fillPreferencesWindow(window) { window.add(new Adw.PreferencesPage()); }
}
""",
}

EXTENSIONS = Path(HOME, ".local/share/gnome-shell/extensions")
# What changes in any session, seen with the control extension
ALWAYS_CHANGING = (
    "~/.cache/ibus/dbus-",
    "~/.cache/mesa_shader_cache_db/",
    "~/.cache/tracker3/",
    "~/.config/dconf/user",
    "~/.local/share/gnome-shell/session-active-history.json",
    "~/.local/share/gvfs-metadata/",
)
# Inside the container, where the session leaves its result
RESULT_FILE = Path("/tmp/result.json")
# 6: loaded, but made for another screen, such as the lock screen
STATES = {1: "active", 2: "inactive", 3: "error", 4: "out of date", 6: "loaded"}


def image(shell: str) -> str:
    return f"plumeau-survey-gnome{shell}:latest"


# ---------------------------------------------------------------- list ----


def cmd_list(args: argparse.Namespace) -> None:
    """Save the index of the site: names, downloads, supported GNOME versions."""
    found: dict[str, Any] = {}
    page = pages = 1
    while page <= pages:
        data = fetch_json(
            f"{SITE}/extension-query/?sort=downloads&shell_version=all"
            f"&n_per_page=100&page={page}"
        )
        pages = data["numpages"]
        for item in data["extensions"]:
            found[item["uuid"]] = {
                key: item[key] for key in ("name", "downloads", "shell_version_map")
            }
        page += 1
    INDEX.write_text(json.dumps(found, indent=1, sort_keys=True) + "\n")
    print(f"{len(found)} extensions")


def pick(extension: dict[str, Any]) -> tuple[str, int] | None:
    """The desktop to use and the package number (pk) to download, if any."""
    packages = {
        # "46.1" and "46" are the same GNOME version, "3.38" is an old one
        version.split(".")[0]: entry["pk"]
        for version, entry in extension["shell_version_map"].items()
    }
    for version, shell in (("48", "48"), ("50", "50"), ("49", "50")):
        if version in packages:
            return shell, packages[version]
    return None


def download(uuid: str, pk: int) -> Path:
    file = ZIPS / f"{uuid}.zip"
    if not file.exists():
        name = urllib.parse.quote(uuid)
        url = f"{SITE}/download-extension/{name}.shell-extension.zip?version_tag={pk}"
        with urllib.request.urlopen(url, timeout=60) as response:
            data = response.read()
        file.write_bytes(data)
    return file


# -------------------------------------------------------------- images ----


def cmd_images(args: argparse.Namespace) -> None:
    here = Path(__file__).resolve().parent
    for shell in args.shells:
        base = image(shell).replace(":latest", "-base:latest")
        docker(
            *("build", "-q", "--label", LABEL, "-t", base, "-"),
            input=DOCKERFILES[shell].encode(),
            env={**os.environ, "DOCKER_BUILDKIT": "0"},
        )
        # Open a session once with the control extension, and keep the result
        name = f"plumeau-survey-prepare-{shell}"
        docker(
            *("run", "--init", "--name", name, "--label", LABEL),
            *("-v", f"{here}:/survey:ro", base),
            *("python3", "/survey/survey_gnome.py", "inside", CONTROL),
        )
        docker("commit", name, image(shell), stdout=subprocess.DEVNULL)
        docker("rm", name, stdout=subprocess.DEVNULL)


# ----------------------------------------------------------------- run ----


def cmd_run(args: argparse.Namespace) -> None:
    index = json.loads(INDEX.read_text())
    ZIPS.mkdir(exist_ok=True)
    results = OUT / args.results
    results.mkdir(exist_ok=True)
    here = Path(__file__).resolve().parent
    # the most downloaded first
    uuids = args.uuids or sorted(index, key=lambda u: -index[u]["downloads"])
    uuids = [u for u in uuids if pick(index[u])]
    if args.skip_done:
        uuids = [u for u in uuids if not (results / f"{u}.json").exists()]

    def work(uuid: str, slot: int) -> str:
        chosen = pick(index[uuid])
        assert chosen  # filtered above
        shell, pk = chosen
        if args.shell:
            shell = args.shell
        try:
            file = download(uuid, pk)
        except OSError as error:
            return f"   FAILED: not downloaded: {error}"
        output, error_text = run_container(
            [
                "--init",
                *("-v", f"{here}:/survey:ro"),
                *("-v", f"{file}:/extension.zip:ro"),
                image(shell),
                *("python3", "/survey/survey_gnome.py", "inside", uuid),
                *("--seconds", str(args.seconds)),
            ]
        )
        if error_text:
            return f"   FAILED:\n{error_text}"
        data = {"uuid": uuid, "pk": pk, "gnome": shell, **json.loads(output)}
        (results / f"{uuid}.json").write_text(json.dumps(data, indent=2) + "\n")
        return (
            f"   {data['state']}, leftovers: {[i['path'] for i in data['leftovers']]}"
            f", settings: {len(data['settings'])}"
        )

    in_parallel(uuids, args.jobs, work)


# ------------------------------------------- inside the container only ----


def cmd_inside(args: argparse.Namespace) -> None:
    """As root: imitate the system services, then open the user's session."""
    # The X server that GNOME Shell starts for old apps wants this folder
    Path("/tmp/.X11-unix").mkdir(mode=0o1777, exist_ok=True)
    os.chmod("/tmp/.X11-unix", 0o1777)
    Path("/run/dbus").mkdir(exist_ok=True)
    Path("/run/dbus/pid").unlink(missing_ok=True)  # left in the image
    subprocess.run(["dbus-daemon", "--system", "--fork"], check=True)
    for service in ("logind", "upower", "networkmanager", "power_profiles_daemon"):
        subprocess.Popen(
            ["python3", "-m", "dbusmock", "--system", "--template", service],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    time.sleep(3)
    environment = {
        "HOME": HOME,
        "XDG_RUNTIME_DIR": "/run/user/1000",
        "XDG_CURRENT_DESKTOP": "GNOME",
        "XDG_SESSION_TYPE": "wayland",
        "LANG": "C.UTF-8",
        "PATH": "/usr/local/bin:/usr/bin:/bin",
    }
    subprocess.run(
        ["runuser", "-u", "tester", "--", "env", "-i"]
        + [f"{key}={value}" for key, value in environment.items()]
        + ["dbus-run-session", "--", "python3", __file__, "session", args.uuid]
        + ["--seconds", str(args.seconds)],
        cwd=HOME,
        check=True,
        # the services of the session print there too: the result is in a file
        stdout=subprocess.DEVNULL,
    )
    print(RESULT_FILE.read_text())


def ask(*command: str) -> str:
    """Run a command, and return what it printed, errors included."""
    try:
        run = subprocess.run(
            command,
            check=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
            timeout=30,
        )
    except subprocess.TimeoutExpired:
        return "no answer after 30 s"
    return run.stdout.strip()


def shell_call(method: str, *arguments: str) -> str:
    return ask(
        *("gdbus", "call", "--session", "--dest", "org.gnome.Shell"),
        *("--object-path", "/org/gnome/Shell", "--method", method, *arguments),
    )


def dconf_settings() -> dict[str, str]:
    """Every setting that is not at its default value: {"/org/...": value}."""
    settings = {}
    folder = ""
    for line in ask("dconf", "dump", "/").splitlines():
        if line.startswith("[") and line.endswith("]"):
            folder = "/" + line[1:-1].strip("/") + "/"
        elif "=" in line:
            key, _, value = line.partition("=")
            settings[folder.replace("//", "/") + key] = value
    return settings


def desktop_defaults() -> dict[str, str]:
    """The default value of GNOME's settings, written as in dconf_settings()."""
    defaults = {}
    # with this "backend", gsettings does not see what the user changed
    memory = ("env", "GSETTINGS_BACKEND=memory", "gsettings", "list-recursively")
    for line in ask(*memory).splitlines():
        schema, _, rest = line.partition(" ")
        key, _, value = rest.partition(" ")
        defaults[f"/{schema.replace('.', '/')}/{key}"] = value
    return defaults


def state_of(uuid: str) -> str:
    """What GNOME Shell says of the extension: active, error..."""
    answer = shell_call("org.gnome.Shell.Extensions.GetExtensionInfo", uuid)
    # GVariant text: ... 'state': <3.0>, ... 'error': <'...'>
    _, found, rest = answer.partition("'state': <")
    if not found:
        return "unknown to the shell"
    number = int(float(rest.split(">")[0]))
    return STATES.get(number, f"state {number}")


def install(uuid: str) -> str:
    if uuid != CONTROL:
        return ask("gnome-extensions", "install", "/extension.zip")
    folder = EXTENSIONS / CONTROL
    folder.mkdir(parents=True)
    for name, text in CONTROL_FILES.items():
        (folder / name).write_text(text)
    metadata = {
        "uuid": CONTROL,
        "name": "Control",
        "description": "Does nothing",
        "shell-version": ["48", "50"],
    }
    (folder / "metadata.json").write_text(json.dumps(metadata))
    # no "Welcome to GNOME" window, and no answer to wait for
    return ask(
        *("gsettings", "set", "org.gnome.shell"),
        *("welcome-dialog-last-shown-version", "999"),
    )


def outside(uuid: str) -> dict[str, int]:
    """The files of the home, without the extension's own folder."""
    own = f"~/.local/share/gnome-shell/extensions/{uuid}"
    return {
        path: size
        for path, size in snapshot().items()
        if path != own and not path.startswith(own + "/")
    }


def cmd_session(args: argparse.Namespace) -> None:
    """As the user, in their session: install, use, remove, compare."""
    uuid = args.uuid
    before, settings_before = snapshot(), dconf_settings()
    install_output = install(uuid)
    log_path = Path("/tmp/shell.log")
    with log_path.open("w") as log:
        shell = subprocess.Popen(
            ["gnome-shell", "--headless", "--virtual-monitor", "1280x800"],
            stdout=log,
            stderr=log,
        )
    for _ in range(90):
        time.sleep(1)
        if "ListExtensions" in ask(
            *("gdbus", "introspect", "--session", "--dest", "org.gnome.Shell"),
            *("--object-path", "/org/gnome/Shell"),
        ):
            break
    else:
        sys.exit("GNOME Shell did not start:\n" + log_path.read_text()[-2000:])
    # Programs started from now on, by the extension too, find the screen
    os.environ["WAYLAND_DISPLAY"] = "wayland-0"
    ask("dbus-update-activation-environment", "WAYLAND_DISPLAY")
    time.sleep(3)
    ask("gnome-extensions", "enable", uuid)
    if uuid == CONTROL:
        # Several extensions wake up the file manager: its own files are GNOME's
        subprocess.Popen(["nautilus"], stdout=subprocess.DEVNULL)
    time.sleep(args.seconds)
    state = state_of(uuid)
    has_preferences = (EXTENSIONS / uuid / "prefs.js").exists()
    preferences = ""
    if has_preferences:
        preferences = ask("gnome-extensions", "prefs", uuid)
        time.sleep(10)
        # its window belongs to a separate program
        ask("pkill", "-TERM", "-f", "org.gnome.Shell.Extensions")
        time.sleep(1)
    while_used = outside(uuid)
    crashed = shell.poll() is not None
    if crashed:
        uninstall_output = "GNOME Shell had stopped: folder deleted by the survey"
        ask("rm", "-rf", str(EXTENSIONS / uuid))
    else:
        uninstall_output = ask("gnome-extensions", "uninstall", uuid)
        time.sleep(3)
    shell.terminate()
    try:
        shell.wait(10)
    except subprocess.TimeoutExpired:
        shell.kill()
    time.sleep(2)
    after, settings_after = snapshot(), dconf_settings()
    settings = {
        key: value
        for key, value in settings_after.items()
        if settings_before.get(key) != value
    }
    defaults = desktop_defaults()
    text = log_path.read_text(errors="replace")
    result = {
        "state": state,
        "shell_crashed": crashed,
        "has_preferences": has_preferences,
        "leftovers": [
            {
                "path": path,
                "size": size,
                "contents": [p for p in after if p.startswith(path + "/")][:50],
            }
            for path, size in new_roots(before, after).items()
        ],
        # files that were there before, and that the extension changed
        "resized": sorted(
            p
            for p in before
            if p in after
            and before[p] != after[p]
            and not p.startswith(ALWAYS_CHANGING)
        ),
        "deleted": sorted(set(before) - set(after)),
        # written while in use, then cleaned by the extension itself
        "cleaned": sorted(
            p for p in new_roots(after, while_used) if not p.startswith(ALWAYS_CHANGING)
        ),
        "settings": settings,
        # changed, then put back by the extension: written, but without effect
        "set_to_default": sorted(k for k in settings if defaults.get(k) == settings[k]),
        "install_output": install_output[-1000:],
        "preferences_output": preferences[-1000:],
        "uninstall_output": uninstall_output[-1000:],
        "log": text[-3000:],
    }
    RESULT_FILE.write_text(json.dumps(result, indent=2))


# -------------------------------------------------------------- report ----

# Written by GNOME itself: the list of the extensions turned on, the programs that
# showed a notification, the last choices made in GTK's own windows
SHELL_SETTINGS = (
    "/org/gnome/shell/enabled-extensions",
    "/org/gnome/desktop/notifications/",
    "/org/gtk/",
)
# Caches and logs of the desktop, not of the extension
DESKTOP = (
    "~/.cache/fontconfig",
    "~/.cache/mesa_shader_cache",
    "~/.local/share/gnome-shell/extension-updates",
    "~/.local/share/gvfs-metadata",
)
OWN_SETTINGS = "/org/gnome/shell/extensions/"


def places(data: dict[str, Any]) -> list[str]:
    """What the extension left, as paths that say something.

    The home of the survey was nearly empty: an extension that adds a menu entry
    also made ~/.local/share/applications. In such a shared folder, only the
    files count.
    """
    found = []
    for item in data["leftovers"]:
        path = item["path"]
        if path.startswith(DESKTOP):
            continue
        files = [
            inner
            for inner in item["contents"]
            if not any(other.startswith(inner + "/") for other in item["contents"])
        ]
        if is_shared(path) and files:
            found += [f"{file} (shared folder)" for file in files]
        else:
            found.append(f"{path} ({human(item['size'])})")
    return found


def settings_folders(data: dict[str, Any]) -> tuple[list[str], list[str]]:
    """Settings left: the extension's own folders, and changed keys of GNOME."""
    own: dict[str, int] = {}
    desktop = []
    for key in data["settings"]:
        if key.startswith(SHELL_SETTINGS) or key in data["set_to_default"]:
            continue
        if key.startswith(OWN_SETTINGS):
            folder = OWN_SETTINGS + key.removeprefix(OWN_SETTINGS).split("/")[0] + "/"
            own[folder] = own.get(folder, 0) + 1
        else:
            desktop.append(key)
    return [f"{folder} ({count})" for folder, count in own.items()], desktop


def cmd_report(args: argparse.Namespace) -> None:
    """One line for each extension that left something."""
    print(
        "| Extension | GNOME | State | Left in the home | Its settings in dconf "
        "| Other settings changed |"
    )
    print("|---|---|---|---|---|---|")
    for file in sorted((OUT / args.results).glob("*.json")):
        data = json.loads(file.read_text())
        own, desktop = settings_folders(data)
        if not (places(data) or own or desktop):
            continue  # it left its name in the list of GNOME, like all the others
        columns = [cell([f"`{i}`" for i in c]) for c in (places(data), own, desktop)]
        state = "GNOME Shell crashed" if data["shell_crashed"] else data["state"]
        print(f"| {data['uuid']} | {data['gnome']} | {state} | {' | '.join(columns)} |")


def cmd_cleanup(args: argparse.Namespace) -> None:
    for shell in DOCKERFILES:
        base = image(shell).replace(":latest", "-base:latest")
        subprocess.run(["docker", "image", "rm", image(shell), base], check=False)


def main() -> None:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    images = sub.add_parser("images")
    images.add_argument("shells", nargs="*", default=list(DOCKERFILES))
    run = sub.add_parser("run")
    run.add_argument("uuids", nargs="*")
    run.add_argument("--shell", choices=DOCKERFILES, help="use this desktop for all")
    run.add_argument("--jobs", type=int, default=1, help="how many at the same time")
    run.add_argument("--skip-done", action="store_true")
    run.add_argument("--results", default=RESULTS, help="folder under out/")
    run.add_argument("--seconds", type=int, default=45)
    for name in ("inside", "session"):  # used by `run`, inside the container
        inside = sub.add_parser(name)
        inside.add_argument("uuid")
        inside.add_argument("--seconds", type=int, default=15)
    report = sub.add_parser("report")
    report.add_argument("--results", default=RESULTS)
    sub.add_parser("cleanup")
    args = parser.parse_args()
    if args.command not in ("inside", "session"):
        OUT.mkdir(exist_ok=True)
    globals()[f"cmd_{args.command}"](args)


if __name__ == "__main__":
    main()
