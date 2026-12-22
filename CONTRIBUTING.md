# Contributing to plumeau

Thanks for your interest. plumeau deletes files, so every change follows
the safety rules listed in [CLAUDE.md](CLAUDE.md#safety-rules): nothing is
removed that the user has not seen, understood and selected.

## Reporting a bug

Open an issue with the **Bug report** form. It asks for
`plumeau --version`, your system and how plumeau is installed.

The output of plumeau says a lot about you: the software you installed in
the past, and, in the JSON output, your user name in every path. Paste
`plumeau scan` rather than `plumeau scan --json` (it writes your home
folder as `~`), keep only the lines that show the problem, and read it
before you send it. Security problems go through the private form
described in [SECURITY.md](SECURITY.md), never a public issue.

## Proposing an app definition

App definitions ([format](docs/app-definitions.md)) tell plumeau which
files of the home folder belong to an app. They live in
`src/plumeau/apps/`, one TOML file per app, named after its id.

1. Install the app, start it, use it a little, then uninstall it, ideally
   in a fresh user account or a virtual machine. Note what is left in
   `~/.config`, `~/.cache`, `~/.local/share`, `~/.local/state` and the home
   folder itself. Never write a path from memory or from a guess.
2. Leave out any folder another app may use too (see "Shared places" in
   the format).
3. Add a comment above the paths saying where and with which version you
   saw them, e.g. `# Seen on Debian 13 (GIMP 3.0.4) and the Flatpak.`
4. Lists such as the Arch wiki or xdg-ninja tell you where to look, but
   never copy the Arch wiki's tables: its license (GFDL) cannot be mixed
   with plumeau's. See "Where the paths come from" in the format.
5. Open a pull request into `dev`. The CI checks every definition. If you
   cannot write the file, open an issue with the **Leftovers of an app**
   form instead.

## Keeping definitions up to date

Apps move their files between versions. When a definition is wrong or
incomplete, open an issue with the **Leftovers of an app** form, or a pull
request that fixes the file and updates its "Seen on" comment. A path that
a new version no longer creates stays in the definition: people who used
the old version still have it.

The maintainer reviews each change against a real install before merging.

## Code

Setup and checks are in the [README](README.md#development). In short:
small pull requests into `dev`, one change each, tests with every change,
`ruff`, `mypy --strict` and `pytest` green, a line in `CHANGELOG.md`, and
user-facing messages translated in `po/fr.po`.

## Releasing (maintainer)

1. On `dev`, in one pull request: set the version in `pyproject.toml`
   (`0.1.0`) and in `debian/changelog` (`dch -v 0.1.0`, then
   `dch -r`), and rename the `[Unreleased]` section of `CHANGELOG.md` to
   `[0.1.0] - <date>`, with a new empty `[Unreleased]` above it.
2. Merge `dev` into `main`.
3. Tag that commit of `main` and push the tag:
   `git tag -a v0.1.0 -m "plumeau 0.1.0" && git push origin v0.1.0`.
4. The Release workflow checks that the tag, `pyproject.toml`,
   `debian/changelog` and `CHANGELOG.md` agree, builds and tests the
   `.deb` and the AppImage, and prepares a **draft** GitHub release with
   them, the AppImage's `.zsync` file (without it, AppImage update tools
   find nothing) and `SHA256SUMS`. Its notes are the changelog section.
5. Read the draft on GitHub (Releases), then press Publish.
6. Afterwards, on `dev`: set the next development version
   (`0.2.0.dev0`, `0.2.0~dev0` in `debian/changelog`).
