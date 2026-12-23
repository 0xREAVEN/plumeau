# plumeau

[![CI](https://github.com/0xREAVEN/plumeau/actions/workflows/ci.yml/badge.svg?branch=dev)](https://github.com/0xREAVEN/plumeau/actions/workflows/ci.yml)

Find and explain files left behind by uninstalled Linux software.

> **Status: early development.** Not released yet: try it on a machine
> you can repair.

![The plumeau window: leftovers grouped by software, with their path, size and why they were found](docs/screenshots/window.png)

## Goals

plumeau scans your system for leftovers of software you have already
uninstalled, tells you what each one was for and how sure it is, and
removes only what you select.

The first version targets Debian 13 and Bazzite, with three sources:

- Debian packages removed but not purged (their configuration remains,
  and the links to it)
- Flatpak data left behind by uninstalled applications
- rpm packages removed on Fedora or Bazzite: the configuration files you
  changed, which rpm keeps (see [what rpm leaves](docs/rpm.md))

Messages are shown in English or French, following the language of your
session.

Each package manager is handled by a plugin. Anyone can write one for
another package manager and publish it separately: see
[Writing a plugin](docs/plugins.md). Skip a plugin with
`plumeau scan --disable <plugin>`.

plumeau never removes anything on its own. Scanning is read-only and
needs no administrator rights. When you remove leftovers, files of your
home go to the trash, and system files (in `/etc`) are first saved in an
archive in `/var/backups/plumeau`, which plumeau never deletes.

To put system files back, extract the archive from `/`, as plumeau
reminds you after removing:

```sh
sudo tar -xzf /var/backups/plumeau/plumeau-<date>.tar.gz -C / \
    --acls --xattrs --xattrs-include='*' --selinux
```

The options on the second line also put back access lists, extended
attributes and SELinux labels.

dpkg takes a missing configuration file for your own choice: if you
install the package again, it does not put the file back. plumeau also
reminds you of the option that does:

```sh
sudo apt install -o Dpkg::Options::=--force-confmiss <package>
```

A few links may still be missing then, such as
`/etc/nginx/sites-enabled/default`, which nginx only creates the first
time it is installed. The archive holds them too.

In the home folder, "removed" means "moved to the trash": the space is
only freed once you empty it. On a system with snapshots (Btrfs on
Bazzite or Fedora, Timeshift, Snapper), the files also stay in the
snapshots taken before, until those are deleted.

### What plumeau does not do

To stay simple and safe, plumeau only looks for what uninstalled software
left behind. For the rest, your system already has the right tool:

| You want to remove | Use |
|---|---|
| Packages nothing needs any more, old kernels | `sudo apt autoremove` |
| Flatpak runtimes no app uses any more | `flatpak uninstall --unused` |
| Downloaded packages | `sudo apt clean` |
| Caches, browser history, logs | BleachBit, or your desktop's settings |
| Old snapshots or old Bazzite deployments | your snapshot tool, `rpm-ostree cleanup` |

plumeau never removes software that is still installed, nor its files.

## Try it

### Debian package

The recommended way on Debian 13. Download `plumeau-deb` from the
artifacts of the latest
[CI run](https://github.com/0xREAVEN/plumeau/actions/workflows/ci.yml) on
`dev` (a zip to unpack), then:

```sh
sha256sum -c SHA256SUMS   # checks that the download is intact
sudo apt install ./plumeau_*.deb
plumeau scan     # the command line
plumeau-gtk      # the window, also in the applications menu
```

It is also the safest way to remove system files: the package installs
the small program that does it as root, `/usr/libexec/plumeau-system`,
where only root can change it. With pipx or the AppImage alone, root runs
plumeau from a folder your own account can change, so a program that had
already taken over your account could become root the next time you type
your password. Once the package is installed, the pipx and AppImage
versions use its program too.

To build it yourself, in a Debian 13 container or machine:
`sudo apt install build-essential debhelper dh-python pybuild-plugin-pyproject python3-all python3-setuptools`,
then `dpkg-buildpackage -us -uc -b`.

### AppImage

One file with everything inside (Python, GTK 4, libadwaita): nothing to
install. It runs on Debian 13, Fedora 42 or later, Ubuntu 25.04 or later
and Bazzite (glibc 2.41 or later). It does not start on older systems
such as Debian 12 or Ubuntu 24.04 LTS: their libraries are too old for
the GTK and libadwaita versions plumeau needs. Download
`Plumeau-x86_64.AppImage` from the artifacts of the latest
[AppImage run](https://github.com/0xREAVEN/plumeau/actions/workflows/appimage.yml)
(a zip to unpack), then:

```sh
sha256sum -c SHA256SUMS            # checks that the download is intact
chmod +x Plumeau-x86_64.AppImage
./Plumeau-x86_64.AppImage          # the window
./Plumeau-x86_64.AppImage scan     # the command line: scan, clean
```

To build it yourself: `docker run --rm -v "$PWD:/src" -w /src debian:13 packaging/appimage/build.sh`.

The AppImage carries about a hundred Debian packages, each with its own
free software license. Their license texts, exact versions and where to
get their source code are inside:
`./Plumeau-x86_64.AppImage --appimage-extract usr/share/doc` writes them
to `squashfs-root/usr/share/doc` (start with `plumeau/THIRD-PARTY`).

Updates: the AppImage knows where it comes from. Once plumeau has GitHub
releases, an AppImage manager such as
[Gear Lever](https://flathub.org/apps/it.mijorus.gearlever) or
[AppImageUpdate](https://github.com/AppImageCommunity/AppImageUpdate)
finds the latest release and downloads only what changed. plumeau itself
never connects to the internet.

### Flatpak (planned)

A Flatpak of plumeau is planned, but it is not simple. A Flatpak app runs
in a sandbox: it does not see the system's package database (dpkg, rpm),
nor the data of other Flatpak apps, nor can it ask for the administrator
password. A Flatpak plumeau will need to run those commands outside its
sandbox, a wide permission that Flathub reviews closely. Until then, use
the Debian package, the AppImage or pipx, which all see the real system.

### With pipx

To follow the code as it changes, install it from the `dev` branch with
[pipx](https://pipx.pypa.io), which puts it in its own environment.
Requires Python 3.13 or later and Git.

On Debian 13:

```sh
sudo apt install pipx git
pipx ensurepath   # then open a new terminal
```

On Bazzite, with the Homebrew that comes with it:

```sh
brew install pipx
pipx ensurepath   # then open a new terminal
```

Then:

```sh
pipx install git+https://github.com/0xREAVEN/plumeau@dev
plumeau scan          # readable list, grouped by software
plumeau scan --json   # stable JSON, for scripts
plumeau clean --dry-run   # what clean would remove, without removing
plumeau clean         # shows what it will remove, asks, then removes
```

`plumeau clean` takes only the leftovers that are certain and hold nothing
precious, the ones ticked in advance in the window. Name others to take
them instead: `plumeau clean ~/.var/app/org.gimp.GIMP`. Data of Flatpak
apps is never ticked in advance: Flatpak knows that an app is not
installed, not that you uninstalled it. It may only be missing for now,
e.g. after installing the system again and keeping `/home`. Removing system files asks
for your administrator password through pkexec (`sudo apt install pkexec`
if it is missing).

Update with `pipx install --force git+https://github.com/0xREAVEN/plumeau@dev`,
remove with `pipx uninstall plumeau`.

### The window

`plumeau-gtk` opens a GTK 4 window: scan, read what each leftover is, tick
what to remove, then Remove. Only certain items of the built-in plugins are
ticked in advance, and a summary asks before anything is removed.

It needs GTK 4 and libadwaita 1.6 or later (Debian 13 has 1.7).
GTK comes from the system, not from pip, so install it first and give pipx
access to it with `--system-site-packages`. On Debian 13:

```sh
sudo apt install python3-gi gir1.2-gtk-4.0 gir1.2-adw-1
pipx install --force --system-site-packages git+https://github.com/0xREAVEN/plumeau@dev
plumeau-gtk
```

On Bazzite, use the system Python, which is the one that can see GTK
(the Homebrew one cannot):

```sh
pipx install --force --python /usr/bin/python3 --system-site-packages git+https://github.com/0xREAVEN/plumeau@dev
plumeau-gtk
```

If `plumeau-gtk` says that GTK or libadwaita is missing, try it in a
Debian 13 Distrobox instead. There it only sees the container's packages,
and the Flatpak plugin reports nothing (a container cannot tell which apps
the real system has), so it is good for trying the window, not for real
results.

![Before removing, plumeau says what goes where and asks](docs/screenshots/confirm.png)

### Without a desktop (SSH, servers)

Everything but the window works in a terminal. Over SSH, `plumeau clean`
asks for your password in the terminal itself (pkexec does it when no
desktop is there to show a dialog). `sudo plumeau clean` works too.
Without any terminal, for example from cron, system files cannot be
removed, as nobody can type the password: use `plumeau scan --json` for
reports there.

### Removing plumeau

plumeau keeps no settings and no cache. What it leaves behind is what
you asked for:

- the archives of removed system files in `/var/backups/plumeau`: plumeau
  never deletes them, as they are your only way back. Once you no longer
  need them: `sudo rm -r /var/backups/plumeau`;
- what it moved to the trash, until you empty it.

Then remove plumeau itself: `sudo apt purge plumeau`, `pipx uninstall
plumeau`, or delete the AppImage file.

`plumeau scan` exits with code 0 on success, 1 if a plugin fails (nothing
is printed then, so a partial list is never mistaken for a full one), and 2
on a usage error. `plumeau clean` exits with 1 if anything could not be
removed.

## Development

Requires Python 3.13 or later, and the gettext tools for the translation
tests (`sudo apt install gettext` on Debian).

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
mypy src tests tools
pytest
```

The CI also runs `tests/integration.sh`, which removes a real package in
its Debian container and checks that plumeau finds and removes the
leftover. It refuses to run outside a container.

### Translations

Messages are written in English in the code, as `_("...")`, and translated
in `po/<language>.po`. After adding or changing a message:

```sh
xgettext --language=Python --keyword=_ -o /tmp/plumeau.pot src/plumeau/*.py
msgmerge --update po/fr.po /tmp/plumeau.pot   # then translate in po/fr.po
msgfmt -o src/plumeau/locale/fr/LC_MESSAGES/plumeau.mo po/fr.po
```

The tests fail if a message is not translated or if the compiled `.mo`
file is out of date.

## Contributing

Bug reports, app definitions and code are welcome: see
[CONTRIBUTING.md](CONTRIBUTING.md). Before pasting plumeau's output in an
issue, read it: it lists software you installed in the past.

## Security

To report a security problem, see [SECURITY.md](SECURITY.md).

## License

[GPL-3.0-or-later](LICENSE)
