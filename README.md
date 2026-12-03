# plumeau

[![CI](https://github.com/0xREAVEN/plumeau/actions/workflows/ci.yml/badge.svg?branch=dev)](https://github.com/0xREAVEN/plumeau/actions/workflows/ci.yml)

Find and explain files left behind by uninstalled Linux software.

> **Status: early development.** Nothing works yet. Do not use.

## Goals

plumeau scans your system for leftovers of software you have already
uninstalled, tells you what each one was for and how sure it is, and
removes only what you select.

The first version targets Debian 13 and Bazzite, with two sources:

- Debian packages removed but not purged (their configuration remains)
- Flatpak data left behind by uninstalled applications

plumeau never removes anything on its own. Scanning is read-only and
needs no administrator rights.

## Development

Requires Python 3.13 or later.

```sh
git clone https://github.com/0xREAVEN/plumeau.git
cd plumeau
python3 -m venv .venv
. .venv/bin/activate
pip install -e . --group dev
```

Run the same checks as the CI:

```sh
ruff check
ruff format --check
mypy src tests
pytest
```

## License

[GPL-3.0-or-later](LICENSE)
