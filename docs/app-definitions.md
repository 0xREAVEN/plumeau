# App definitions

> **Status: specification only.** plumeau does not read these files yet.
> The reader comes after the 0.1.0 release (phase 3 of the roadmap). The
> format is fixed now so that definitions can be written and checked
> before then: `tests/test_app_definitions.py` already checks every
> definition in `src/plumeau/apps/` against the rules below.

Package managers know nothing about what an app writes in your home
folder: removing a package never touches it. An **app definition** tells
plumeau which folders of the home belong to an app, so that plumeau can
offer them once the app is gone.

A definition is a small TOML file. It holds only data: no free text, no
code. Writing one needs no programming, and a definition can never run
anything on your computer.

## Example

`src/plumeau/apps/org.mozilla.firefox.toml`:

```toml
schema = 1
id = "org.mozilla.firefox"
name = "Firefox"
commands = ["firefox", "firefox-esr"]

[packages]
deb = ["firefox", "firefox-esr"]
flatpak = ["org.mozilla.firefox"]

[[paths]]
path = "{config}/mozilla/firefox"
kind = "profile"

[[paths]]
path = "{cache}/mozilla/firefox"
kind = "cache"
```

## Fields

| Field | Required | Content |
|---|---|---|
| `schema` | yes | Version of this format, `1`. First line of the file. |
| `id` | yes | The app's identifier: its Flathub id when it has one, otherwise the reverse-DNS id of its desktop file. The file is named `<id>.toml`. |
| `name` | yes | The app's name, as its authors write it. Shown as the origin of what is found; never translated. |
| `commands` | no | Commands the app installs in the `PATH`, for example `["gimp", "gimp-3.0"]`. |
| `packages` | no | For each package system, the names of the app's packages. Keys are package system names (`deb`, `flatpak`, later `rpm`, `pacman`…). |
| `paths` | yes | One `[[paths]]` table per file or folder of the app, each with a `path` and a `kind`. |

A definition needs at least one command or one package: without them,
plumeau could never tell that the app is installed. Any other key is an
error, so that a typo cannot silently drop a path.

### `path`

A path starts with one of these placeholders, then names a file or folder
below it:

| Placeholder | Folder | Default |
|---|---|---|
| `{config}` | settings | `$XDG_CONFIG_HOME`, or `~/.config` |
| `{cache}` | caches | `$XDG_CACHE_HOME`, or `~/.cache` |
| `{data}` | data | `$XDG_DATA_HOME`, or `~/.local/share` |
| `{state}` | state | `$XDG_STATE_HOME`, or `~/.local/state` |
| `{home}` | the home folder itself, for apps that ignore the folders above | `~` |

Paths are exact: no `..`, no `~`, no wildcards. Use `{config}` rather than
`{home}/.config`, so that the path follows the user's settings. Folders in
`~/.var/app` are left out: the Flatpak plugin already finds them, with
certainty.

List a path once it has been seen on a real installation (the leftover
survey in `tools/leftover-survey/` does that), not from memory.

### `kind`

Each path has a kind, taken from a closed list. plumeau derives from it
the description shown to the user, translated with the rest of plumeau,
and the caution:

| Kind | For | Caution | Description shown |
|---|---|---|---|
| `profile` | What the user made or set up in the app: browser profile, mail, messages, presets, brushes, game saves | `high` | Profile of `<name>` |
| `settings` | Settings that are easy to set again | `normal` | Settings of `<name>` |
| `extensions` | Add-ons, plug-ins, extensions that can be downloaded again | `normal` | Extensions of `<name>` |
| `state` | Logs, history, window positions | `normal` | State and logs of `<name>` |
| `cache` | Data the app rebuilds by itself | `normal` | Cache of `<name>` |
| `autostart` | A file in `{config}/autostart` that starts the app at login | `normal` | Starts `<name>` at login |

A definition cannot set a caution or a description itself. When unsure
between two kinds, take the one with the higher caution.

## When is an app uninstalled?

A path is offered only when its app is uninstalled, which plumeau decides
with a strict rule:

1. none of the app's packages is installed, for any package system
   plumeau can query, **and**
2. none of its commands exists in the `PATH`.

Even then, the path is offered with confidence **`likely`**, never
`certain`: no package manager confirms it. It is therefore never ticked
in advance (security rule 3).

If several definitions list the same path (for example two builds of an
editor sharing one folder), it is offered only when every one of these
apps is uninstalled, with all their names as origin.

**Known limit**: plumeau can only see the package systems it has a
plugin for. On Fedora without an rpm plugin, an app installed with rpm
is seen as installed only through its commands. This is one more reason
why these paths stay `likely`.

### Two kinds of plugin

"What is installed?" and "what do we look for?" are kept apart. Next to
the `plumeau.backends` plugins (see [Writing a plugin](plugins.md)),
a second entry point group, `plumeau.packages`, answers a single question:

```python
def installed() -> set[str]:
    """Return the names of the installed packages. Never change anything."""
```

Its name is the key used under `[packages]` (`deb`, `flatpak`…). The day
someone publishes an rpm or pacman plugin, every definition that lists
rpm or pacman packages works with it, without changing one file. As with
backends, a plugin that fails stops the scan.

## Shared places

Some places belong to every app, or to the user: `{config}/dconf` (GNOME
settings), `{config}/gtk-3.0`, `{data}/pki` (certificates), `~/.gnupg`
(keys), the Desktop and Documents folders… They are never one app's
leftover (security rule 8), even if an app wrote there.

A path may not be a shared place, nor be inside one, nor contain one. The
one exception is a file directly in `{config}/autostart` of kind
`autostart`: the folder is shared, but each file in it names the app it
starts. The list is kept in plumeau (for now in
`tests/test_app_definitions.py`), not in the definitions.

The same goes for what a new user already has after the first login, before
any app: `{config}/cinnamon`, `~/.bashrc`, `{data}/icc` (screen colours)…
These base files are measured on real desktops and listed in
`tools/leftover-survey/data/base-files-*.txt`, one file per family of
distributions, which the tests read too.

Paths that may also belong to another app are left out of a definition,
with a comment saying why. For example, GIMP writes `{cache}/babl` and
`{cache}/gegl-0.4`, which belong to the GEGL library used by other apps
too, and VS Code writes `~/.copilot`, also used by GitHub's Copilot
command-line tool.

## Where definitions are read

1. The ones shipped with plumeau: `src/plumeau/apps/`.
2. The ones of the system, added by a distribution: `/usr/share/plumeau/apps/`.
3. The user's own: `~/.local/share/plumeau/apps/`.

A file with the same name in a later folder replaces the earlier one.
Every definition goes through the same checks when it is read, wherever
it comes from: one that breaks a rule stops the scan with an error naming
the file, rather than giving an incomplete list.

## Where the paths come from

Each path in a definition must have been seen on a real installation (the
[leftover survey](../tools/leftover-survey/FINDINGS.md), or your own
computer), not only read in a list. Lists written by others, such as the
Arch wiki page "XDG Base Directory" or xdg-ninja, are good for knowing
**where to look**, but they can be out of date, and their text has its own license:

- The Arch wiki is under the GNU Free Documentation License, which cannot
  be mixed with plumeau's GPL. Never copy its tables into this folder,
  even rewritten by a script. Reading it to know what to check is fine.
- xdg-ninja is under the MIT license, which can be mixed with the GPL. If
  data is ever taken from it in bulk, keep its copyright notice: add it to
  `debian/copyright` and name it in the commit.

Write above the paths, as a comment, where and with which version they
were seen (`# Seen on Debian 13 (GIMP 3.0)`): when the app changes, the
next contributor knows what to check again. A path that a newer version
no longer creates stays listed, as people who used the old version still
have it. How to propose or fix a definition: [CONTRIBUTING.md](../CONTRIBUTING.md).

## Checks

`tests/test_app_definitions.py` runs in the CI on every definition
shipped with plumeau and fails if:

- the file does not parse, has a missing or unknown key, or a `schema`
  other than 1;
- the file name is not `<id>.toml`;
- the definition has neither command nor package;
- a path does not start with a placeholder, leaves its folder (`..`),
  uses `~` or a wildcard, names `.config`, `.cache` or `.local` from
  `{home}`, or is a shared place, inside one or contains one;
- a kind is not in the list above, or an `autostart` path is not a file
  directly in `{config}/autostart`;
- a path is listed twice in one definition, or a path of one definition
  is inside a path of another.

## Later

- The leftover survey writes a draft definition for each app it measures,
  for a human to review.
- Community definitions move to a repository of their own only once there
  are real contributions.

## Why this format

- **TOML**, not YAML or XML: Python reads it with its standard library
  (`tomllib`), so plumeau needs no dependency. It is the format of
  `pyproject.toml` and allows comments. Reading 5,000 definitions takes
  under a second.
- **One file per app**, named after its id: easy to review, to contribute,
  and to replace locally.
- **No free text**: BleachBit's XML definitions carry sentences that each
  need translating; here the kind gives the text, and a definition is pure
  data.
- **Never guess**: Bulk Crap Uninstaller guesses leftovers by matching
  folder names against the app's name. The leftover survey showed why that
  fails on Linux: `firefox` writes `mozilla`, `telegram-desktop` writes
  `TelegramDesktop`. plumeau offers only what a definition names.
