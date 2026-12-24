<div align="center">

<img src="packaging/io.github._0xREAVEN.Plumeau.svg" alt="The Plumeau logo: a feather duster cleaning a dusty blue folder" width="128">

# Plumeau

**Find, understand and remove the files that uninstalled Linux software left behind.**

**English** · [Français](README.fr.md)

[![CI](https://github.com/0xREAVEN/plumeau/actions/workflows/ci.yml/badge.svg?branch=dev)](https://github.com/0xREAVEN/plumeau/actions/workflows/ci.yml)
[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)](LICENSE)

<img src="docs/screenshots/window.png" alt="The Plumeau window: leftovers grouped by software, with their path, size and why they were found" width="720">

</div>

Uninstalling software rarely removes everything: configuration files stay
in `/etc`, app data stays in your home folder. Plumeau lists these
leftovers, says where each one comes from and how sure it is, and removes
only what you select.

*Plumeau* is French for "feather duster".

> [!WARNING]
> Plumeau is in early development and has no release yet. Try it on a
> machine you can repair.

**Contents:** [What it finds](#what-it-finds) ·
[Safety](#safety) ·
[Install](#install) ·
[Use](#use) ·
[Put files back](#put-files-back) ·
[What it does not do](#what-it-does-not-do) ·
[Remove Plumeau](#remove-plumeau) ·
[Plugins](#plugins) ·
[Development](#development)

## What it finds

The first version targets Debian 13 and Bazzite.

| Source | Leftovers | Confidence |
|---|---|---|
| Debian packages (`deb`) | Configuration files of packages removed but not purged, and the links to them | certain |
| Flatpak apps (`flatpak`) | Data in `~/.var/app` of apps that are not installed | likely |
| rpm packages on Bazzite (`rpm`) | Configuration files you changed, of packages removed since the previous system image | certain |
| rpm packages on Fedora (`rpm`) | `.rpmsave` and `.rpmnew` copies in `/etc` that no installed package owns | uncertain |

[What rpm leaves behind](docs/rpm.md) explains the difference between
Fedora and Bazzite.

The confidence decides what is ticked in advance:

- **certain**: your system confirms that the software was uninstalled. It
  cannot know whether you still want its files, so check before removing.
  Only this level can be ticked in advance.
- **likely**: several clues agree, but nothing confirms it. Flatpak knows
  that an app is not installed, not that you uninstalled it: it may only
  be missing for now, for example after installing the system again and
  keeping `/home`.
- **uncertain**: unknown origin, or a single clue. When in doubt, keep it.

## Safety

- Scanning only reads, and needs no administrator rights.
- Nothing is removed until you have seen a summary and confirmed.
- Files of your home folder go to the trash.
- System files are first saved in an archive in `/var/backups/plumeau`,
  which Plumeau never deletes. Your administrator password is asked only
  then, or if you ask the window to check folders that only root can open.
- If a plugin fails, the scan stops with an error instead of showing a
  partial list. Folders that could not be checked are named.
- Plumeau never connects to the internet.

[SECURITY.md](SECURITY.md) describes the threat model, the known limits
and how to report a problem.

## Install

| Your system | Recommended |
|---|---|
| Debian 13 | [Debian package](#debian-package) |
| Bazzite, Fedora 42 or later, Ubuntu 25.04 or later | [AppImage](#appimage) |
| You want to follow the code as it changes | [pipx](#pipx) |

Until the first release, the Debian package and the AppImage are
downloaded from GitHub Actions, which requires being signed in to GitHub.

### Debian package

Open the latest
[CI run on `dev`](https://github.com/0xREAVEN/plumeau/actions/workflows/ci.yml?query=branch%3Adev),
download `plumeau-deb` from its artifacts and unzip it, then:

```sh
sha256sum -c SHA256SUMS   # checks that the download is intact
sudo apt install ./plumeau_*.deb
```

This is also the safest way to remove system files. The program that runs
as root, `/usr/libexec/plumeau-system`, is installed where only root can
change it. With pipx or the AppImage alone, root runs Plumeau from a place
your own account can change, so a program that had already taken over your
account could become root the next time you type your password. Once the
package is installed, the pipx and AppImage versions use its program too.

### AppImage

One file with everything inside (Python, GTK 4, libadwaita), nothing to
install. Open the latest
[AppImage run](https://github.com/0xREAVEN/plumeau/actions/workflows/appimage.yml),
download its artifact and unzip it, then:

```sh
sha256sum -c SHA256SUMS            # checks that the download is intact
chmod +x Plumeau-x86_64.AppImage
./Plumeau-x86_64.AppImage          # the window
./Plumeau-x86_64.AppImage scan     # the command line
```

It needs glibc 2.41 or later, so it does not start on Debian 12 or Ubuntu
24.04 LTS.

<details>
<summary>Updates and licenses of the AppImage</summary>

Once Plumeau has GitHub releases, an AppImage manager such as
[Gear Lever](https://flathub.org/apps/it.mijorus.gearlever) or
[AppImageUpdate](https://github.com/AppImageCommunity/AppImageUpdate) will
find the latest one and download only what changed.

The AppImage carries about a hundred Debian packages, each with its own
free software license. This command writes their license texts, exact
versions and where to get their source code to
`squashfs-root/usr/share/doc` (start with `plumeau/THIRD-PARTY`):

```sh
./Plumeau-x86_64.AppImage --appimage-extract usr/share/doc
```

</details>

### pipx

[pipx](https://pipx.pypa.io) installs Plumeau from the `dev` branch, in
its own environment. It requires Python 3.13 or later and Git. GTK comes
from the system, not from pip: `--system-site-packages` gives access to
it.

On Debian 13:

```sh
sudo apt install pipx git python3-gi gir1.2-gtk-4.0 gir1.2-adw-1
pipx ensurepath   # then open a new terminal
pipx install --system-site-packages git+https://github.com/0xREAVEN/plumeau@dev
```

On Bazzite, with the Homebrew that comes with it. The system Python is the
one that can see GTK:

```sh
brew install pipx
pipx ensurepath   # then open a new terminal
pipx install --python /usr/bin/python3 --system-site-packages git+https://github.com/0xREAVEN/plumeau@dev
```

To update, run the same `pipx install` command with `--force`.

<details>
<summary>If <code>plumeau-gtk</code> says that GTK or libadwaita is missing</summary>

The window needs GTK 4 and libadwaita 1.6 or later (Debian 13 has 1.7).
You can try it in a Debian 13 Distrobox, but not for real results: there,
Plumeau only sees the packages of the container, and the Flatpak plugin
reports nothing, because a container cannot tell which apps the real
system has.

</details>

### Flatpak (planned)

A Flatpak app runs in a sandbox: it sees neither the package database of
the system nor the data of other Flatpak apps, and it cannot ask for the
administrator password. A Flatpak of Plumeau will have to run commands
outside its sandbox, a wide permission that Flathub reviews closely.

## Use

Messages are in English or French, following the language of your session.

### The window

Open Plumeau from the applications menu, or run `plumeau-gtk`. Scan, read
what each leftover is, tick what you want to remove, then press Remove. A
summary says what goes where and asks before anything is removed.

<div align="center">
<img src="docs/screenshots/confirm.png" alt="Before removing, Plumeau says what goes where and asks" width="560">
</div>

### The command line

```sh
plumeau scan              # readable list, grouped by software
plumeau scan --json       # stable JSON, for scripts
plumeau clean --dry-run   # what clean would remove, without removing
plumeau clean             # shows what it will remove, asks, then removes
```

`plumeau scan` prints, for each leftover, its path, size, confidence, date
and why it was found:

```text
apache2
  /etc/apache2/apache2.conf  (7.2 kB, certain, 2026-03-12, deb)
    Configuration file of the package apache2
    Package apache2 was removed but its configuration was kept

org.gimp.GIMP
  ~/.var/app/org.gimp.GIMP  (2.4 MB, likely, 2026-03-12, flatpak)
    Data of the Flatpak app org.gimp.GIMP
    Flatpak app org.gimp.GIMP is not installed on this system

Leftovers: 2, total size: 2.4 MB
```

On its own, `plumeau clean` takes only the leftovers that the window ticks
in advance. To remove others, name them:

```sh
plumeau clean ~/.var/app/org.gimp.GIMP
```

Removing system files goes through pkexec (`sudo apt install pkexec` if it
is missing).

| Exit code | Meaning |
|---|---|
| 0 | Success |
| 1 | The scan failed (no list is printed), or something could not be removed |
| 2 | Usage error |
| 130 | Interrupted with Ctrl+C |

### Over SSH and on servers

Everything but the window works in a terminal. Over SSH, `plumeau clean`
asks for your password in the terminal itself, and `sudo plumeau clean`
works too. Without a terminal, for example from cron, nobody can type the
password: use `plumeau scan --json` for reports.

### Free the disk space

Files in the trash still take up space until you empty it. On a system
with snapshots (Btrfs on Bazzite or Fedora, Timeshift, Snapper), the files
also stay in the snapshots taken before, until those are deleted.

## Put files back

**Files of your home folder:** restore them from the trash.

**System files:** extract the archive from `/`. Plumeau prints this
command after removing:

```sh
sudo tar -xzf /var/backups/plumeau/plumeau-<date>.tar.gz -C / \
    --acls --xattrs --xattrs-include='*' --selinux
```

The options on the second line also put back access lists, extended
attributes and SELinux labels.

**If you install a Debian package again**, dpkg takes a missing
configuration file for your own choice and does not put it back. This
option does:

```sh
sudo apt install -o Dpkg::Options::=--force-confmiss <package>
```

A few links may still be missing then, such as
`/etc/nginx/sites-enabled/default`, which nginx only creates the first
time it is installed. The archive holds them too.

## What it does not do

Plumeau never removes software that is still installed, nor its files. For
other kinds of cleaning, your system already has the right tool:

| You want to remove | Use |
|---|---|
| Packages nothing needs any more, old kernels | `sudo apt autoremove` |
| Flatpak runtimes no app uses any more | `flatpak uninstall --unused` |
| Downloaded packages | `sudo apt clean` |
| Caches, browser history, logs | BleachBit, or your desktop's settings |
| Old snapshots or old Bazzite deployments | your snapshot tool, `rpm-ostree cleanup` |

## Remove Plumeau

Use the line that matches how you installed it. For the AppImage, delete
the file.

```sh
sudo apt purge plumeau
pipx uninstall plumeau
```

Plumeau keeps no settings and no cache. Two things stay, because you may
still need them: what it moved to the trash, and the archives of removed
system files. The archives are your only way back. Once you no longer need
them:

```sh
sudo rm -r /var/backups/plumeau
```

## Plugins

Each package manager is handled by a plugin. Anyone can write one for
another package manager and publish it separately: see
[Writing a plugin](docs/plugins.md). What a third-party plugin finds is
marked as such and never ticked in advance, and Plumeau never gives its
code administrator rights: the program that removes system files only
runs Plumeau's own plugins.

To skip a plugin: `plumeau scan --disable <plugin>`.

## Development

Requires Python 3.13 or later, and the gettext tools for the translation
tests (`sudo apt install gettext` on Debian).

```sh
git clone --branch dev https://github.com/0xREAVEN/plumeau.git
cd plumeau
python3 -m venv .venv
. .venv/bin/activate
pip install -e . --group dev
```

Run the same checks as the CI:

```sh
ruff check
ruff format --check
mypy src tests tools
pytest
```

The CI also removes real packages in Debian and Fedora containers, then
checks that Plumeau finds and removes what they left
(`tests/integration.sh` and `tests/integration-rpm.sh`). These scripts
refuse to run outside a container.

### Build the packages

The Debian package, in a Debian 13 container or machine:

```sh
sudo apt install build-essential debhelper dh-python pybuild-plugin-pyproject python3-all python3-setuptools
dpkg-buildpackage -us -uc -b
```

The AppImage:

```sh
docker run --rm -v "$PWD:/src" -w /src debian:13 packaging/appimage/build.sh
```

### Translations

Messages are written in English in the code, as `_("...")`, and translated
in `po/<language>.po`. After adding or changing a message:

```sh
xgettext --language=Python --keyword=_ -o /tmp/plumeau.pot src/plumeau/*.py
msgmerge --update po/fr.po /tmp/plumeau.pot   # then translate in po/fr.po
msgfmt -o src/plumeau/locale/fr/LC_MESSAGES/plumeau.mo po/fr.po
```

The tests fail if a message is not translated or if the compiled `.mo`
file is out of date. This README also exists in French: change
`README.fr.md` in the same pull request.

## Contributing

Bug reports, app definitions and code are welcome: see
[CONTRIBUTING.md](CONTRIBUTING.md). Before pasting Plumeau's output in an
issue, read it: it lists software you installed in the past.

## License

[GPL-3.0-or-later](LICENSE)
