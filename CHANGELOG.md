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
- Rpm backend, for Fedora and Bazzite (read only): on Bazzite, the changed
  configuration files of packages removed with `rpm-ostree uninstall`, named
  by the previous image (certain); on Fedora, the `.rpmsave` and `.rpmnew`
  copies that no installed package owns (origin unknown, never pre-selected).
- `plumeau scan` command: readable list grouped by origin, or JSON with `--json`.
- French translation of the messages, chosen from the language of the session.
- Plugins: each package manager is a plugin found through the `plumeau.backends`
  entry point group, so that others can publish their own. `--disable` skips one.
- `plumeau-gtk`: a GTK 4 window that scans, explains each leftover and lets you
  tick what to remove.
  Modern libadwaita look: total size at the top, size per origin, coloured
  confidence tags, dark theme. A line at the top of the results unfolds to
  explain what each confidence tag means.
- `plumeau clean` and the Remove button: a summary, a confirmation, then home
  files go to the trash and system files are backed up in
  `/var/backups/plumeau` before being deleted, with the administrator
  password asked through pkexec. `--dry-run` shows what would be done.
- Specification of app definitions (`docs/app-definitions.md`): TOML files that
  tell which home folders belong to an app, with three examples (Firefox, GIMP,
  VS Code) checked by the tests. plumeau does not read them yet.
- AppImage: one file with Python, GTK 4 and libadwaita inside, built by
  `packaging/appimage/build.sh` and by CI on every push to `dev`.

- Debian package (`debian/`), built, checked by lintian, installed and
  tested by CI on every push. It installs the window in the applications
  menu, and `/usr/libexec/plumeau-system` with its polkit action: system
  files are then removed by a program that only root can change, with a
  clear password dialog.
- The tools that build the AppImage are pinned to a version and checked by
  SHA-256.
- The AppImage carries the license of each Debian package it contains,
  with their exact versions and where to find their source code
  (`usr/share/doc/plumeau/THIRD-PARTY`).
- Accessibility: a screen reader hears the path, reason, size and tags of
  each line with its check box, and is told when the window changes page
  (scanning, results, error). Keyboard use is tested.
- The `.deb` and the AppImage are downloaded with a `SHA256SUMS` file to
  check them.
- README: screenshots, use over SSH and on servers, what plumeau does not
  do (and which tool does), what it leaves behind and how to remove it,
  which systems the AppImage needs.
- `plumeau --version`, and a Cancel button while the window scans (a big
  home folder or a slow disk can take minutes). Ctrl+C stops
  `plumeau scan` quietly.
- The AppImage carries its update information and comes with a `.zsync`
  file: AppImage managers (Gear Lever, AppImageUpdate) can update it from
  the GitHub releases.
- Issue forms for bug reports and app leftovers, `CONTRIBUTING.md` (how to
  propose and update app definitions, how to release), and what a Flatpak
  of plumeau will need, in the README.
- README rewritten, with the logo, and translated into French
  (`README.fr.md`), with screenshots in each language.
- App icon: a dusty folder that a feather duster cleans, with a one-colour
  version for small sizes.

### Security

- System files are removed after a new scan as root that runs only plumeau's
  own plugins: plumeau never gives administrator rights to third-party
  plugin code. Python runs in isolated mode (`-I`) there.
- Root only deletes single files, never a folder and its content.
- `plumeau clean` no longer trusts the `APPIMAGE` variable, which another
  AppImage (e.g. a terminal) may have set: root could have started that file.
- A trash created by plumeau can only be read by its user.
- As root, plumeau refuses a path that is not a file, or that lies in a
  folder another account could change or that is a link: such a folder
  could be swapped for a link to another place between the scan and the
  deletion.
- The backup folder `/var/backups/plumeau` is set back to root-only on
  every removal, even if it already existed with wider rights.
- `SECURITY.md`: how to report a vulnerability, what plumeau protects and
  its known limits.
- A plugin must give absolute paths, or the scan stops. A relative path
  named another file in each folder plumeau was started from, and
  `plumeau clean` could send that file to the trash.
- The documentation no longer says that third-party plugins never run as
  root: started with `sudo`, plumeau runs every plugin as root, like any
  program. What holds is that plumeau itself never gives them
  administrator rights.

### Fixed

- Flatpak: a folder of `~/.var/app` that belongs to an app that was never
  started is no longer reported. On a new Bazzite, plumeau pre-selected nine
  of them: KDE Plasma makes one for each web browser it knows, installed or
  not, and Bazzite ships one for virt-manager.
- Flatpak: the data of an app that was renamed by an update, and not started
  since, is no longer reported as a leftover. The app is still installed,
  under its new name, and takes that data back when it starts.
- Rpm: a file name that is not valid UTF-8, or that holds a rare line
  separator, in any installed package no longer stops the scan. A
  `.rpmsave` copy next to a leftover of the same removed package is no
  longer missed. On Bazzite, files in folders that only root can open are
  mentioned, as for deb.
- One system file that plumeau refuses to touch no longer keeps all the
  others from being removed. Seen with redis on Debian: its folder
  `/etc/redis` can be changed by the account `redis`. That file stays, with
  the reason.
- An app installed again between the scan and the removal (e.g. in a window
  left open) keeps its data: home items are checked again just before they
  go to the trash, as system files already were.
- A backup that fails halfway (disk full, Ctrl+C) no longer leaves a broken
  archive in `/var/backups/plumeau`. A complete one is written to the disk
  before anything is deleted, so a power cut cannot lose both.
- The AppImage no longer runs Python files of the current folder: started
  from a folder holding a `json.py`, it ran that file. Its icons show even
  if its file name holds `&`.
- `plumeau-gtk` without a graphical session says so in one line and exits
  with code 1, instead of printing pages of errors and exiting with 0.
- Texts of a plugin that quote an odd file name are shown escaped, instead
  of stopping the list or the window.
- `plumeau scan > file` on a full disk says so in one line, without a
  Python error.
- A relative `XDG_DATA_HOME` is ignored, as the specification asks, instead
  of making a trash in the current folder.
- After a failed removal, plumeau no longer says that items are in the
  trash, nor how to install again a package whose files are still there.
- `plumeau clean` accepts `yes` and `oui`, not only `y` and `o`. Ctrl+C
  during the removal no longer shows a Python error.
- Configuration files of removed packages that cannot be checked without
  administrator rights (in folders such as `/etc/sudoers.d`) are no longer
  skipped in silence: the scan lists them, with the command that checks
  them (the right one for the AppImage, pipx or the Debian package). The
  window offers a button that explains why the password is needed, checks
  them as root without changing anything, and goes on without them if the
  password is not given.
- The window no longer crashes when no accessibility bus is running
  (e.g. through `ssh -X`): GTK 4.18 crashed when asked to announce a page
  change to screen readers.
- Deb: a configuration file of a removed package that an installed
  package now ships as an ordinary file is no longer reported. dpkg still
  lists it for the removed package; deleting it would break the other one.
- Deb: a configuration file of a removed package that an installed package
  uses through `ucf` is no longer reported. Seen on Debian 13:
  `/etc/default/grub` was pre-selected after removing `grub-cloud-amd64`,
  although `grub-pc` uses it.
- Deb: a configuration file flagged both `obsolete` and
  `remove-on-upgrade` by dpkg is read correctly.
- Flatpak: data of apps that are not installed is now `likely` instead of
  `certain`, and never selected in advance. After installing the system
  again and keeping `/home`, or for an app only built with
  `flatpak build`, it was all selected although nothing had been
  uninstalled. `plumeau clean` says how to name leftovers when none is
  selected in advance.
- Flatpak: a subfolder that cannot be read no longer stops the whole scan.
  The app is listed, and its reason says that it takes more space than
  shown.
- Deb: the links to the configuration files of removed packages, such as
  `/etc/rc2.d/S01nginx`, are listed too, saved and removed like the files.
  They used to stay, broken. Folders left empty are named after the
  removal, and stay in place.
- Two removals of system files in the same second no longer ask for the same
  backup name, which made the second one fail (nothing was deleted).
- The backup of system files keeps their access lists, extended attributes
  and SELinux labels, and the command that puts them back restores them.
- `plumeau scan` shows the confidence in the language of the session, like
  the window. The JSON output stays in English.
- `plumeau scan | head` no longer ends with a Python error.
- `plumeau clean` accepts a folder typed with a trailing `/` (as the Tab
  key writes it), and a path typed as it really is always names that
  file, never another one shown the same way.
- Ctrl+C while system files are being removed no longer stops halfway:
  the root helper finishes, and `plumeau clean` still gives the path of
  the backup. In the AppImage, Ctrl+C keeps plumeau's exit code.
- The AppImage no longer asks root to start another AppImage (such as a
  terminal) whose variables it inherited when started from an extracted
  folder.
- Sizes just under a unit are written `1.0 MB`, not `1000.0 kB`.
- A home item whose name holds bytes that are not valid UTF-8 now goes to
  the trash, instead of stopping `plumeau clean` with a Python error and
  leaving an empty file in the trash.
- If a system file cannot be deleted after the backup, the error says
  where the backup archive is. A leftover named twice (full path and
  `~/...`) is removed once.
- The window shows a scan error that quotes such a name, instead of
  staying on "Scanning…".
- File names holding a line break, invisible characters or bytes that are
  not valid UTF-8 are shown escaped (`\n`, `\xff`) in the list, the
  window and the summary, so that one path can never look like two or like
  another. They no longer stop the deb scan, and the JSON stays valid
  UTF-8 (such bytes are written `\udcff`).
- The home folder is shown as `~`, so a list pasted in a bug report no
  longer gives away the user name. `plumeau clean` accepts paths written
  that way. The JSON keeps full paths for scripts.
- If `dpkg-query` or `flatpak list` print something plumeau does not
  expect (e.g. a future version), the scan stops with an error instead of
  misreading it. Their output does not depend on the language.
- A system file whose package was installed again between the scan and the
  removal (e.g. in a window left open), or that only a third-party plugin
  reports, no longer keeps all the others from being removed. It stays,
  out of the backup too, with the reason, now translated.
- As root, the reason given for a path that is not a file is translated.
  If its name was not valid UTF-8, a Python error hid the path of the
  backup after the other files were deleted.
- The Debian package asks for Python 3.13 or later. It used to install on
  older systems such as Ubuntu 24.04, where the scan then failed with a
  Python error.
- The note that plumeau writes in the trash for each item (`.trashinfo`)
  is no longer an executable file.
- In the window, the command that checks files as root can be selected
  and copied.
- French: one word for leftovers ("résidus") and one for the scan
  ("analyse"), instead of two on the same screen.

- Flatpak: only folders named like an app ID are reported, and nothing is
  reported inside a container (Distrobox, Toolbox, Docker), where the apps
  of the real system cannot be listed.
- Deb: configuration files with a space in their path are read whole.
- The window shows names holding `&` or `<` as they are, and no longer
  stays on "Removing…" if the removal fails unexpectedly.
- A failed plugin command that captured no output no longer crashes the
  error report. A failure of pkexec itself is shown as it is.
- `plumeau clean`: no answer or Ctrl+C at the prompt means no.
- Flatpak: nothing is reported when plumeau runs as another user than the
  owner of the home folder (e.g. `sudo` or `su` keeping `HOME`). Root's
  `flatpak list` does not know the apps that user installed for themselves,
  which would have looked uninstalled.
- After removing system files, plumeau says how to restore the backup, and
  how to install the package again with its configuration files: dpkg does
  not put back a configuration file that was deleted, unless asked with
  `--force-confmiss`. The window keeps these lines in a dialog.
- An item on another disk than the trash is left in place with a clear
  message, instead of "Invalid cross-device link".
- After moving items to the trash, plumeau says that they still take disk
  space until the trash is emptied.
- The AppImage removes its temporary file even when it is stopped with
  Ctrl+C or killed.
