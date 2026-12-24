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
pytest                              # all tests (window tests need GTK, else skipped)

plumeau scan                        # readable list
plumeau scan --json                 # stable JSON (format_version 1)
plumeau clean --dry-run             # what clean would remove
```

Run these checks before pushing. The CI (`.github/workflows/ci.yml`) runs
them in a `debian:13` container, plus shellcheck, the window tests under
Xvfb, `tests/integration.sh` (real dpkg, containers only) and the build of
the Debian package; the same checks in `fedora:43`, with
`tests/integration-rpm.sh` (real rpm and dnf).

## Layout

- `src/plumeau/model.py`: `Residue`, `Confidence`, `Caution` and the JSON
  output. Changing the JSON in an incompatible way means bumping
  `FORMAT_VERSION`.
- `src/plumeau/plugins.py`: loads plugins from the `plumeau.backends`
  entry point group, refuses duplicate names, stops on any plugin failure.
- `src/plumeau/deb.py`, `src/plumeau/flatpak.py`, `src/plumeau/rpm.py`:
  the built-in plugins, read only. Declared in `pyproject.toml` like
  third-party ones. `docs/rpm.md`: what rpm and rpm-ostree leave, measured.
- `src/plumeau/selection.py`: what is pre-selected, and the summary line.
  No GTK: shared by the command line and the window.
- `src/plumeau/clean.py`: the only module that removes. Home files go to
  the trash; system files are handed to the root helper through pkexec.
- `src/plumeau/system.py`: the root helper. It trusts nothing it is given:
  it scans again with the built-in plugins only, backs up, then deletes.
- `src/plumeau/cli.py`: `plumeau scan` and `plumeau clean`.
- `src/plumeau/gui.py`, `src/plumeau/window.py`: `plumeau-gtk`, the GTK 4
  and libadwaita window. No safety rule lives there.
- `src/plumeau/apps/` + `docs/app-definitions.md`: app definitions (TOML)
  and their specification. Not read by the code yet.
- `debian/`, `packaging/`: the Debian package (root helper in
  `/usr/libexec`, polkit action) and the AppImage.
- `SECURITY.md`: how to report a vulnerability, threat model, known
  limits. Keep it in sync with `system.py` and `clean.py`.
- `docs/plugins.md`: the public plugin contract. Keep it in sync with
  `plugins.py` and `model.py`.
- `po/fr.po` + `src/plumeau/locale/fr/LC_MESSAGES/plumeau.mo`: French
  translation.
- `README.md` and `README.fr.md`: same content in English (the reference)
  and French. Change both together: a test compares their commands.
- `CONTRIBUTING.md`, `.github/ISSUE_TEMPLATE/`: how people report bugs
  (without leaking private data) and propose app definitions.
- `tools/leftover-survey/`: scripts that measure what real apps leave in
  the home folder, and `FINDINGS.md` with the results. Input for phase 3.
- `tools/cross-check/`: the survey checked against the Arch wiki,
  xdg-ninja, Debian's lists and piuparts, plus a measure of Debian system
  packages (`FINDINGS.md`).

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
9. Nothing is ever removed without a confirmation. On servers, use
   `plumeau scan --json` for reports.
10. Every rule has at least one automated test that fails if it is broken.

Plugin rules: a plugin only finds, plumeau removes; third-party plugins
are marked, never pre-selected, and never run by the root helper (started
with `sudo`, plumeau itself runs every plugin as root).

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

- `dev` is the working branch. Merging `dev` into `main` is the
  maintainer's decision.
- One branch per change, one pull request into `dev`, small and focused.
- Commit subjects in the imperative ("Add the deb backend"), with a body
  that says why.

## Roadmap

The roadmap and every architecture decision live in the project's scoping
document, kept by the maintainer. In short: 0.1.0 is the core, the command
line, the window, the deb, Flatpak and rpm plugins, the Debian package and
the AppImage; then the home folder through app definitions; then more
plugins (pacman, snap).

Stay within the current phase. If something belongs to a later phase,
note it rather than build it.
