# CLAUDE.md

Guidance for Claude (and any other contributor) working in this repository.

## What plumeau is

A Linux tool that finds files left behind by uninstalled software, explains
what each one was for, and removes only what the user selects. Think of
Bulk Crap Uninstaller, but for Linux and much simpler. First targets:
Debian 13 and Bazzite. Python, GPL-3.0-or-later.

The maintainer is learning as he builds: work step by step, explain each
step and why, and keep code comments written for a reader who is not a
Python expert (see the existing modules for the tone).

## Commands

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install -e . --group dev        # Python 3.13+, gettext tools for the translation tests

ruff check && ruff format --check   # lint and format
mypy src tests tools                # strict typing, same scope as the CI
pytest                              # all tests

plumeau scan                        # readable list
plumeau scan --json                 # stable JSON (format_version 1)
```

Run all four checks before pushing: the CI (`.github/workflows/ci.yml`) runs
exactly these, in a `debian:13` container.

## Layout

- `src/plumeau/model.py`: `Residue`, `Confidence`, `Caution` and the JSON
  output. Changing the JSON in an incompatible way means bumping
  `FORMAT_VERSION`.
- `src/plumeau/plugins.py`: loads plugins from the `plumeau.backends`
  entry point group, refuses duplicate names, stops on any plugin failure.
- `src/plumeau/deb.py`, `src/plumeau/flatpak.py`: the built-in plugins,
  read only. Declared in `pyproject.toml` like third-party ones.
- `src/plumeau/cli.py`: `plumeau scan` (`--json`, `--disable`).
- `docs/plugins.md`: the public plugin contract. Keep it in sync with
  `plugins.py` and `model.py`.
- `po/fr.po` + `src/plumeau/locale/fr/LC_MESSAGES/plumeau.mo`: French
  translation.
- `tools/leftover-survey/`: scripts that measure what real apps leave in
  the home folder, and `FINDINGS.md` with the results. Input for phase 3.

## Safety rules

plumeau must never delete something the user has not seen, understood and
selected. These rules come before any feature. Code and tests cite them by
number ("safety rule 4"), so keep the numbering.

1. Scanning is read only and needs no administrator rights.
2. Each item shows its path, size, origin and why it was detected.
3. Only items with confidence `certain` and caution `normal` are
   pre-selected. Third-party plugins are never pre-selected.
4. When the origin is unknown, say so. Never guess. A plugin that cannot
   confirm returns nothing.
5. A summary (number of items, total size, destination) comes before any
   action.
6. In the home folder, items go to the trash, never permanent deletion.
7. In `/etc`, a backup archive is made before removal, and administrator
   rights are asked only at the moment of the action (polkit).
8. An exclusion list protects shared folders (gtk, dconf, systemd, pulse,
   mimeapps...) and the user's "don't show again" choices.
9. On servers, plumeau produces a report and removes nothing.
10. Every rule has at least one automated test that fails if it is broken.

A partial result must never pass for a complete one: if a plugin or a
command fails, stop with an error (exit code 1) and print nothing.

## Conventions

- Code, comments, docs and commit messages in English. User-facing
  messages go through `_("...")` and must be translated in `po/fr.po`;
  the tests fail on a missing translation or a stale `.mo`. The update
  commands are in the README, section Translations.
- Tests never touch the real system: fake commands on a temporary `PATH`
  and files under `tmp_path` (see `tests/test_deb.py`). Tests run in
  English (`tests/conftest.py`).
- `mypy --strict`: no untyped function, no `Any` without a reason.
- Standard library only at runtime. Ask before adding a dependency.
- Each user-visible change gets a line in `CHANGELOG.md`, section
  `[Unreleased]`.

## Git workflow

- `dev` is the working branch; `main` only receives releases.
- One branch per change, one pull request into `dev`, small and focused.
- Commit subjects in the imperative ("Add the deb backend"), with a body
  that says why.

## Roadmap

1. Core and CLI, version 0.1.0. Done: skeleton, CI, data model, Flatpak
   and deb backends, `scan`, French translation, plugins. Left:
   `plumeau clean` (confirmation, trash, `/etc` backup), integration tests
   in a Debian container, release 0.1.0.
2. GTK4 interface, version 0.2.0: one window (scan, checklist, summary,
   clean), polkit, then .deb, Flatpak and Flathub packages.
3. Home folder: app definitions (paths per packaging, see
   `tools/leftover-survey/FINDINGS.md`), scan of `~/.config`, `~/.cache`,
   `~/.local/share`, exclusion list, "don't show again".
4. Opening up: rpm, pacman, snap plugins, Ansible role for server reports,
   maybe a Cockpit module.

Stay within the current phase. If something belongs to a later phase,
note it rather than build it.
