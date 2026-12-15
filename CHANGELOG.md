# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Project skeleton: packaging, license, tests, linting, type checking and CI.
- Residue data model and its versioned JSON output (`format_version` 1).
- Flatpak backend: finds the data folders of uninstalled Flatpak apps (read only).
- Deb backend: finds the configuration files of removed packages (dpkg state "rc", read only).
- `plumeau scan` command: readable list grouped by origin, or JSON with `--json`.
- French translation of the messages, chosen from the language of the session.
- Plugins: each package manager is a plugin found through the `plumeau.backends`
  entry point group, so that others can publish their own. `--disable` skips one.
- `plumeau-gtk`: a GTK 4 window that scans, explains each leftover and lets you
  tick what to remove.
  Modern libadwaita look: total size at the top, size per origin, coloured
  confidence tags, dark theme.
- `plumeau clean` and the Remove button: a summary, a confirmation, then home
  files go to the trash and system files are backed up in
  `/var/backups/plumeau` before being deleted, with the administrator
  password asked through pkexec. `--dry-run` shows what would be done.
- Specification of app definitions (`docs/app-definitions.md`): TOML files that
  tell which home folders belong to an app, with three examples (Firefox, GIMP,
  VS Code) checked by the tests. plumeau does not read them yet.
- AppImage: one file with Python, GTK 4 and libadwaita inside, built by
  `packaging/appimage/build.sh` and by CI on every push to `dev`.

### Security

- System files are removed after a new scan as root that runs only plumeau's
  own plugins: third-party plugin code never runs as root. Python runs in
  isolated mode (`-I`) there.
