# What a new system already has in the home folder (rpm family)

The other surveys measure what an app adds. This one measures the starting
point: what the distribution and its desktop put in the home folder by
themselves, before the user installs or opens anything. plumeau must never
offer those files.

Measured on 2026-12-23 with `base_files_rpm.py`. Which system has which
place: [tables/base-files-rpm.md](tables/base-files-rpm.md).

| System | Version | Desktop | Places found |
|---|---|---|---|
| `bazzite-gnome` | 45 | GNOME 51.2 | 54 |
| `bazzite-kde-vm` | 45 | Plasma 6.8 | 83 |
| `bazzite-kde` | 45 | Plasma 6.8 | 85 |
| `fedora-kde` | 45 | Plasma 6.8 | 103 |
| `fedora-workstation` | 45 | GNOME 51.2 | 40 |
| `kinoite` | 45 | Plasma 6.8 | 84 |
| `opensuse-gnome` | 20261222 | GNOME 51.2 | 43 |
| `opensuse-kde` | 20261222 | Plasma 6.8 | 74 |
| `silverblue` | 45 | GNOME 51.2 | 41 |

A "place" is one entry of `~/.config`, `~/.cache`, `~/.local/share`,
`~/.local/state`, `~/.var/app` or the home folder itself.

## How

Each system runs in a container that starts the real systemd. The script
creates a user, opens a real GNOME or Plasma session (90 seconds, on a virtual
screen), logs out, and does it a second time. Bazzite, Silverblue and Kinoite
publish the very image they install; Fedora Workstation, Fedora KDE and
openSUSE are built from their official package groups.

**Checked against a virtual machine.** Bazzite KDE was also started in QEMU,
with its own kernel, a virtual graphics card and its login screen. Of the 85
places seen in the container, 80 were there too. The five others are caches
and small state files (`ksplash`, `bluedevilglobalrc`, `kickerstaterc`...),
one of which has a name that changes on each machine. The machine added two
of its own, `~/.cache/kwin` and `~/.local/share/plasmalogin`, now in the list.

## What was learned

1. **plumeau reported folders of apps that were never installed.** Plasma
   prepares a folder in `~/.var/app` for eight web browsers, installed or not,
   and Bazzite ships one for virt-manager in `/etc/skel` (its GNOME version
   also has one for DistroShelf). They were `certain`, so pre-selected. Fixed
   in PR #59: none of the folders measured here is reported any more.
2. **Most of the starting point does not depend on the distribution**, but on
   the desktop. Fedora Workstation and Silverblue have the same places, apart
   from one font cache.
3. **An existing path does not prove that an app ran.** Fedora creates an
   empty `~/.config/mozilla` for every new user, and Bazzite creates
   `~/.steam`, `~/.local/share/Steam` and `~/.config/autostart/steam.desktop`
   even for someone who never opens Steam. To remember when the app
   definitions are read (phase 3): an empty folder is not worth reporting, and
   on Bazzite Steam is part of the system.

## The list

[data/base-files-rpm.txt](data/base-files-rpm.txt) holds the 111 places that
belong to the system or its desktop. 45 of them were not yet among the
shared places of `tests/test_app_definitions.py`.

Left out on purpose:

- files of apps that come with the system but can be uninstalled (Discover,
  GNOME Software, KDE Connect, Steam, the welcome apps...): after that, they
  are real leftovers;
- `~/.var/app`, which the Flatpak plugin handles;
- names that change from one machine to the next:
  `~/.cache/event-sound-cache.tdb.*` and `~/.cache/ksycoca6_*`.

## Limits

- No network: what a desktop downloads at the first login is missing.
- No graphics card, Bluetooth or battery: their settings files may be missing.
- The container opens the session without typing a password, so the password
  stores (GNOME keyring, KWallet) may create more on a real machine.
- The user is created with `useradd`, not by the installer or by the welcome
  screen of the first start.
- No language is set. On a French system the user's folders have French names
  (`~/Bureau` for `~/Desktop`...): `~/.config/user-dirs.dirs` gives them.
