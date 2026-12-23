"""Check every app definition shipped with plumeau (docs/app-definitions.md).

plumeau does not read these files yet: the reader comes after 0.1.0. Until
then, these checks keep the definitions in line with the specification.
The lists below move into the reader when it is written.
"""

import tomllib
from pathlib import Path, PurePosixPath

import pytest

APPS = Path(__file__).parent.parent / "src" / "plumeau" / "apps"

KEYS = {"schema", "id", "name", "commands", "packages", "paths"}
KINDS = {"profile", "settings", "extensions", "state", "cache", "autostart"}
PLACEHOLDERS = {
    "{home}": "~",
    "{config}": "~/.config",
    "{cache}": "~/.cache",
    "{data}": "~/.local/share",
    "{state}": "~/.local/state",
}
AUTOSTART = PurePosixPath("~/.config/autostart")

# Places that belong to every app or to the user, never to one app
# (security rule 8). Most were measured by the leftover survey: see
# "Shared places" in tools/leftover-survey/FINDINGS.md and `survey.py shared`.
SHARED = {
    PurePosixPath(path)
    for path in [
        "~/.config/autostart",
        "~/.config/KDE",
        "~/.config/dleyna-server-service.conf",
        "~/.config/dconf",
        "~/.config/enchant",
        "~/.config/environment.d",
        "~/.config/fontconfig",
        "~/.config/glib-2.0",  # settings of every GTK app when dconf is absent
        "~/.config/gtk-3.0",
        "~/.config/gtk-4.0",
        "~/.config/goa-1.0",
        "~/.config/ibus",
        "~/.config/kde.org",
        "~/.config/libaccounts-glib",
        "~/.config/menus",
        "~/.config/mimeapps.list",
        "~/.config/pulse",
        "~/.config/systemd",
        "~/.config/user-dirs.dirs",
        "~/.cache/babl",
        "~/.cache/dconf",
        "~/.cache/favicons",
        "~/.cache/fontconfig",
        "~/.cache/gegl-0.4",
        "~/.cache/gstreamer-1.0",
        "~/.cache/gtk-4.0",
        "~/.cache/icon-cache.kcache",
        "~/.cache/KDE",
        "~/.cache/flatpak",
        "~/.cache/fedoraproject.org",
        "~/.cache/mesa_shader_cache",
        "~/.cache/mesa_shader_cache_db",
        "~/.cache/qtshadercache-x86_64-little_endian-lp64",
        "~/.cache/thumbnails",
        "~/.cache/tracker3",
        "~/.local/share/applications",
        "~/.local/share/baloo",
        "~/.local/share/flatpak",
        "~/.local/share/fonts",
        "~/.local/share/gegl-0.4",
        "~/.local/share/gvfs-metadata",
        "~/.local/share/icons",
        "~/.local/share/KDE",
        "~/.local/share/keyrings",
        "~/.local/share/mime",
        "~/.local/share/pki",
        "~/.local/share/recently-used.xbel",
        "~/.local/share/Trash",
        "~/.local/share/user-places.xbel",
        "~/.local/share/user-places.xbel.bak",
        "~/.local/share/user-places.xbel.tbcache",
        # KDE: the desktop's own settings (declared by 228 Flatpaks), and
        # places shared by a family of KDE apps (PIM, text editor part).
        # Kept out of every definition: a definition may miss a family
        # member that is still installed.
        "~/.config/kdeglobals",
        "~/.config/kioslaverc",
        "~/.config/akonadi",
        "~/.config/akonadi-firstrunrc",
        "~/.config/akonadi_contacts_resource_0rc",
        "~/.config/akonadi_ical_resource_0rc",
        "~/.config/akonadi_indexing_agentrc",
        "~/.config/akonadi_maildir_resource_0rc",
        "~/.config/emaildefaults",
        "~/.config/emailidentities",
        "~/.config/katevirc",
        "~/.config/phishingurlrc",
        "~/.config/specialmailcollectionsrc",
        "~/.cache/akonadi_ical_resource_0",
        "~/.local/share/akonadi",
        "~/.local/share/akonadi_migration_agent",
        "~/.local/share/apps",
        "~/.local/share/contacts",
        "~/.local/share/local-mail",
        "~/.local/share/phishingurl",
        # GNOME: settings live in dconf (above), but its calendar, contacts
        # and media services keep files shared by several apps.
        "~/.cache/evolution",
        "~/.config/evolution",
        "~/.local/share/evolution",
        "~/.cache/folks",
        "~/.local/share/folks",
        "~/.local/share/grilo-plugins",
        # Python's plotting library, used by many apps
        "~/.cache/matplotlib",
        "~/.config/matplotlib",
        # Libraries used by unrelated apps (seventh survey batch)
        "~/.cache/QtProject",
        "~/.cache/appstream",
        "~/.cache/guile",
        "~/.cache/kio_http",
        "~/.cache/pocl",
        "~/.cache/shumate",
        "~/.cache/xine-lib",
        "~/.config/QtProject.conf",
        "~/.config/Unknown Organization",
        "~/.config/fltk.org",
        "~/.config/lomiri-ui-toolkit",
        "~/.fltk",
        "~/.local/share/gravatar",
        "~/.local/share/kpeople",
        "~/.local/share/kpeoplevcard",
        "~/.local/share/stalefiles",
        "~/.local/share/telepathy",
        "~/.local/share/zeitgeist",
        "~/.mono",
        "~/.net",
        "~/.openjfx",
        "~/.swt",
        "~/.texlive2025",
        # Settings of a whole desktop, not of one of its apps
        "~/.cache/efreet",
        "~/.config/compiz",
        "~/.config/lxqt",
        "~/.config/mate",
        "~/.config/plasma-workspace",
        "~/.config/wireplumber",
        "~/.config/xfce4",
        "~/.config/xsettingsd",
        "~/.elementary",
        "~/GNUstep",
        # The user's own, whoever created them
        "~/.Xauthority",
        "~/.emacs.d",
        "~/.ipython",
        "~/.local/share/jupyter",
        "~/.password-store",
        "~/.sh_history",
        "~/.viminfo",
        # Eighth survey batch (Fedora, Arch, snaps): libraries...
        "~/.cache/champlain",
        "~/.cache/glycin",
        "~/.cache/libdnf5",
        "~/.cache/org.kde.ki18n",
        "~/.config/Trolltech.conf",  # Qt 4 settings, in 51 Fedora apps
        "~/.qt",  # the same for Qt 3
        # ... settings of a whole desktop, old ones included...
        "~/.cache/compizconfig",
        "~/.config/cosmic",
        "~/.config/gconf",
        "~/.config/lumina-desktop",
        "~/.gnome2",
        "~/.gnome2_private",
        "~/.kde",
        "~/.local/state/cosmic",
        "~/.mcop",
        "~/.mcoprc",
        # ... and the user's own
        "~/.local/share/containers",  # Podman's containers and images
        "~/.subversion",  # settings and saved passwords of svn
        "~/snap",  # the data of every snap
        # Ninth survey batch (Flatpaks): what themes, wallpapers and commands
        # are installed for the user, whichever app put them there
        "~/.local/bin",
        "~/.local/lib",
        "~/.local/src",
        "~/.local/share/backgrounds",
        "~/.local/share/bash-completion",
        "~/.local/share/gnome-background-properties",
        "~/.local/share/gnome-shell",
        "~/.local/share/gtksourceview-5",
        "~/.local/share/nautilus",
        "~/.local/share/pixmaps",
        "~/.local/share/sounds",
        "~/.local/share/themes",
        "~/.local/share/umu",  # Windows games: Lutris, Heroic, Bottles...
        "~/.local/share/wallpapers",
        "~/.local/share/zsh",
        # Fedora's command-line tools: histories and settings of the user that
        # several commands write or read...
        "~/.history",
        "~/.local/state/lesshst",  # the pager less, started by many commands
        "~/.node_repl_history",
        "~/.python_history",
        "~/.sqlite_history",
        "~/.config/libvirt",  # the user's virtual machines
        "~/.local/share/kwalletd",  # KDE's saved passwords
        "~/.virtualenvs",  # the user's Python environments
        # ... caches of the tools of a programming language...
        "~/.cache/python-entrypoints",
        "~/.local/share/virtualenv",
        "~/.m2",
        "~/.npm",
        "~/.local/share/wget",
        "~/.local/state/dnf5.log",
        # ... and the settings of the whole Plasma desktop
        "~/.config/gtkrc",
        "~/.config/gtkrc-2.0",
        "~/.config/kconf_updaterc",
        "~/.config/kdedefaults",
        "~/.config/kglobalshortcutsrc",
        "~/.config/ktimezonedrc",
        "~/.config/kwinrc",
        "~/.config/kwinrulesrc",
        "~/.config/plasma-localerc",
        "~/.config/user-dirs.locale",
        # Arch and AUR survey (2026-12-23): libraries...
        "~/.cache/JNA",  # lets Java apps call the system
        "~/.cache/snowflake",  # database driver, in telegraf, grafana...
        "~/.config/configstore",  # npm library
        "~/.log",  # logs of the whole UKUI desktop, and of a2jmidid
        # ... and the user's own: the keys of their phones
        "~/.android",
        # Debian's command-line tools: histories and choices of the user...
        "~/.guile_history",
        "~/.irb_history",
        "~/.selected_editor",  # the editor chosen for crontab and others
        "~/.erlang.cookie",  # the secret of every Erlang program
        # ... and caches of libraries
        "~/.cache/js-v8flags",
        "~/.cache/menus",
        # DevOps tools (2026-12-23): each of these is used by several tools, and
        # most hold the user's passwords and keys
        "~/.ansible",
        "~/.terraform.d",
        "~/.vault-token",
        # Comparison of every format (2026-12-23), see
        # tools/leftover-survey/ACROSS-FORMATS.md: desktops and KDE families...
        "~/.cache/deepin",
        "~/.cache/ksvg-elements",
        "~/.cache/plasma_theme_default.kcache",
        "~/.cache/samba",
        "~/.config/akonadi_akonotes_resource_0rc",
        "~/.config/deepin",
        "~/.config/knfsshare",
        "~/.local/share/akonadi_maildir_resource_0",
        "~/.local/share/deepin",
        "~/.local/share/desktop-directories",
        "~/.local/share/gsettings-data-convert",
        "~/.local/share/knewstuff3",
        "~/.sugar",
        "~/.thumbnails",
        # ... libraries used by unrelated apps...
        "~/.cache/AppRun",
        "~/.cache/AppImage-Cache",
        "~/.cache/Microsoft",
        "~/.cache/ezdxf",
        "~/.cache/font_index_v6.cache",
        "~/.cache/fyne",
        "~/.cache/huggingface",  # AI models, often several GB
        "~/.cache/install4j",
        "~/.cache/ms-playwright",
        "~/.cache/nucleus",
        "~/.cache/puppeteer",
        "~/.cache/swc-native-1000",
        "~/.cache/update-informer-rs",
        "~/.cache/webkitgtk",
        "~/.config/Electron",  # Electron apps that did not set their name
        "~/.config/anylinux-ca",
        "~/.config/auto-updates-policy",
        "~/.config/cef_user_data",
        "~/.config/fyne",
        "~/.config/simple-update-notifier",
        "~/.config/unity3d",  # saves of the games made with Unity
        "~/.fontconfig",
        "~/.local/share/data",
        "~/.local/share/godot",  # saves of the games made with Godot
        "~/.local/share/gstreamer-1.0",
        "~/.local/share/libgda",
        "~/.local/share/love",  # the same, for LÖVE
        "~/.local/share/webkitgtk",
        "~/.skiko",
        "~/.texlive",
        # ... folders of the package managers of programming languages...
        "~/.bun",
        "~/.cache/go-build",
        "~/.cache/goimports",
        "~/.cache/node-gyp",
        "~/.cache/pip",
        "~/.cache/uv",
        "~/.cargo",
        "~/.config/go",
        "~/.dotnet",
        "~/.local/share/NuGet",
        "~/.local/share/pipx",
        "~/.local/share/uv",
        "~/.local/state/pipx",
        "~/.npm-global",
        "~/.rustup",
        "~/go",
        # ... settings that many tools edit, those of AI assistants first...
        "~/.agents",
        "~/.claude",
        "~/.claude.json",
        "~/.codex",
        "~/.copilot",
        "~/.gemini",
        "~/.config/io.datasette.llm",
        "~/.idlerc",
        "~/.jupyter",
        "~/.local/state/gh",
        # ... and the user's own
        "~/.aws",
        "~/.bash_completion",
        "~/.bashrc",
        "~/.docker",
        "~/.kube",
        "~/.lesshst",
        "~/.profile",
        "~/.wget-hsts",
        "~/.wine",  # Windows programs and their documents
        "~/bin",
        # Flatpak data: the Flatpak plugin handles it.
        "~/.var",
        "~/.gnupg",
        "~/.bash_history",
        "~/.cert",
        "~/.fonts",
        "~/.gitconfig",
        "~/.icons",
        "~/.java",
        "~/.pki",
        "~/.ssh",
        "~/.themes",
        "~/Applications",
        "~/Desktop",
        "~/Documents",
        "~/Downloads",
        "~/Games",
        "~/Music",
        "~/Pictures",
        "~/Projects",
        "~/Public",
        "~/Templates",
        "~/Videos",
    ]
}

# What a new user finds in their home after the first login on a system just
# installed, before any app. One file per family of distributions, measured by
# tools/leftover-survey/survey_desktop.py and the like. "#" starts a comment.
BASE_FILES = sorted(
    (APPS.parents[2] / "tools" / "leftover-survey" / "data").glob("base-files-*.txt")
)


def read_base_files(text: str) -> set[PurePosixPath]:
    lines = [line.partition("#")[0].strip() for line in text.splitlines()]
    return {PurePosixPath(line) for line in lines if line}


SHARED |= {path for file in BASE_FILES for path in read_base_files(file.read_text())}

FILES = sorted(APPS.glob("*.toml"))


def resolve(path: str) -> PurePosixPath:
    """Turn "{config}/GIMP" into ~/.config/GIMP, refusing anything unsafe."""
    placeholder, _, rest = path.partition("/")
    assert placeholder in PLACEHOLDERS, f"{path}: must start with a placeholder"
    assert rest and not rest.endswith("/"), f"{path}: must name a file or folder"
    parts = rest.split("/")
    assert all(p not in ("", ".", "..") for p in parts), f"{path}: not exact"
    assert not any(c in rest for c in "~*?[]{}"), f"{path}: not exact"
    if placeholder == "{home}":
        assert parts[0] not in (".config", ".cache", ".local"), (
            f"{path}: use {{config}}, {{cache}}, {{data}} or {{state}}"
        )
    return PurePosixPath(PLACEHOLDERS[placeholder], *parts)


def overlap(a: PurePosixPath, b: PurePosixPath) -> bool:
    """Tell whether a and b are the same place, or one is inside the other."""
    return a == b or a.is_relative_to(b) or b.is_relative_to(a)


def read(file: Path) -> dict[str, object]:
    with file.open("rb") as stream:
        return tomllib.load(stream)


def claimed(file: Path) -> list[PurePosixPath]:
    paths = read(file)["paths"]
    assert isinstance(paths, list)
    return [resolve(entry["path"]) for entry in paths]


def check(app: dict[str, object], filename: str) -> None:
    """Fail with an AssertionError if the definition breaks a rule."""
    assert set(app) <= KEYS, f"unknown keys: {set(app) - KEYS}"
    assert app["schema"] == 1
    assert filename == f"{app['id']}.toml"
    assert isinstance(app["name"], str) and app["name"]
    commands = app.get("commands", [])
    packages = app.get("packages", {})
    assert isinstance(commands, list) and isinstance(packages, dict)
    assert all(isinstance(c, str) and c for c in commands)
    for names in packages.values():
        assert isinstance(names, list) and names
        assert all(isinstance(n, str) and n for n in names)
    assert commands or packages, "needs a command or a package"

    paths = app["paths"]
    assert isinstance(paths, list) and paths
    seen: list[PurePosixPath] = []
    for entry in paths:
        assert set(entry) == {"path", "kind"}, entry
        assert entry["kind"] in KINDS, entry
        path = resolve(entry["path"])
        if entry["kind"] == "autostart":
            assert path.parent == AUTOSTART and path.suffix == ".desktop", entry
        else:
            assert not any(overlap(path, shared) for shared in SHARED), entry
        assert not any(overlap(path, other) for other in seen), entry
        seen.append(path)


def test_there_are_definitions() -> None:
    assert FILES


def test_there_are_base_files() -> None:
    assert BASE_FILES


@pytest.mark.parametrize("file", BASE_FILES, ids=lambda f: f.name)
def test_base_files_are_exact_paths_in_the_home(file: Path) -> None:
    # A line such as "~/.config" would silently refuse every definition.
    too_wide = {PurePosixPath(path) for path in PLACEHOLDERS.values()}
    too_wide.add(PurePosixPath("~/.local"))
    for path in read_base_files(file.read_text()):
        assert path.parts[0] == "~" and path not in too_wide, path
        assert not any(c in str(path)[1:] for c in "~*?"), path


@pytest.mark.parametrize("file", FILES, ids=lambda f: f.name)
def test_definition_follows_the_specification(file: Path) -> None:
    check(read(file), file.name)


def test_no_definition_claims_inside_another() -> None:
    # Two definitions may name the same path (it is then offered only when
    # both apps are gone), but never a path inside another's.
    for file in FILES:
        for other in FILES:
            if other == file:
                continue
            for path in claimed(file):
                for theirs in claimed(other):
                    assert path == theirs or not overlap(path, theirs), (
                        f"{file.name}: {path} overlaps {theirs} of {other.name}"
                    )


def app(**changes: object) -> dict[str, object]:
    """A valid definition, with some fields changed."""
    good: dict[str, object] = {
        "schema": 1,
        "id": "org.example.App",
        "name": "App",
        "commands": ["app"],
        "paths": [{"path": "{config}/app", "kind": "settings"}],
    }
    return good | changes


def test_a_valid_definition_passes() -> None:
    check(app(), "org.example.App.toml")
    autostart = [{"path": "{config}/autostart/app.desktop", "kind": "autostart"}]
    check(app(paths=autostart), "org.example.App.toml")


def paths(*entries: tuple[str, str]) -> list[dict[str, str]]:
    return [{"path": path, "kind": kind} for path, kind in entries]


@pytest.mark.parametrize(
    "bad",
    [
        app(schema=2),
        app(id="org.example.Other"),
        app(caution="normal"),  # a definition cannot set its own caution
        app(commands=[]),  # nothing to tell that the app is installed
        app(paths=[]),
        app(paths=paths(("{config}/app", "precious"))),
        app(paths=paths(("~/.config/app", "settings"))),
        app(paths=paths(("{config}", "settings"))),
        app(paths=paths(("{config}/", "settings"))),
        app(paths=paths(("{config}/../.ssh", "settings"))),
        app(paths=paths(("{config}/a//b", "settings"))),
        app(paths=paths(("{config}/app*", "settings"))),
        app(paths=paths(("{nope}/app", "settings"))),
        app(paths=paths(("{config}/dconf", "settings"))),  # shared
        app(paths=paths(("{config}/gtk-3.0/bookmarks", "settings"))),  # inside
        app(paths=paths(("{config}/cinnamon-session", "settings"))),  # base file
        app(paths=paths(("{home}/.config/app", "settings"))),  # use {config}
        app(paths=paths(("{home}/Documents/app", "profile"))),
        app(paths=paths(("{config}/autostart", "autostart"))),
        app(paths=paths(("{config}/app/app.desktop", "autostart"))),
        app(paths=paths(("{config}/autostart/app.desktop", "settings"))),
        app(paths=paths(("{config}/app", "settings"), ("{config}/app", "cache"))),
        app(paths=paths(("{config}/app", "profile"), ("{config}/app/x", "cache"))),
    ],
)
def test_a_broken_definition_is_refused(bad: dict[str, object]) -> None:
    with pytest.raises(AssertionError):
        check(bad, "org.example.App.toml")
