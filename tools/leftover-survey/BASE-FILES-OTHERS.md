# What a new home folder holds, on Arch, Alpine, Void and others (2026-12-23)

The same question as in [BASE-FILES-DEBIAN.md](BASE-FILES-DEBIAN.md) and
[BASE-FILES-RPM.md](BASE-FILES-RPM.md), for the distributions that use neither
deb nor rpm: what is already in the home folder of a new user, before any app
is installed or opened? plumeau must never offer these files.

Script: `base_files.py`. Per system and per path:
[table](tables/base-files-others.md). List read by the tests:
`data/base-files-others.txt`.

## Main results

62 systems, on ten distributions: Arch with 16 desktops, EndeavourOS and Void
with 9, Alpine with 7, NixOS and Solus with 5, Manjaro with 4, CachyOS with 3,
Gentoo and Slackware 15.0 with 2.

1. **The names come from the desktop, much less from the distribution.** GNOME
   writes 31 to 33 places on each of eight distributions, 28 of them the same
   everywhere. Plasma goes from 54 to 89, because the distributions do not
   install the same number of its parts: Solus adds the mail and calendar
   services. Slackware differs most, as its Plasma dates from 2022.
2. **From almost nothing to 94 entries.** A bare Sway leaves 2 to 5 entries,
   Plasma 58 to 94; half of the systems have 27 or more.
3. **49 places were protected nowhere yet**, although the lists of Debian and
   of Fedora had already been added: `~/.zshrc`, `~/.xinitrc`, `~/.dbus`,
   `~/.config/ksmserverrc`, `~/.cinnamon`... The list holds 223 places.
4. **A distribution may prepare settings for apps that are not there.**
   Manjaro puts settings for HexChat and Vivaldi in every new home of its
   Cinnamon edition, and for VLC in its Xfce edition; EndeavourOS and CachyOS
   prepare a dozen small tools (Rofi, Dunst, Polybar, Waybar...) for their i3
   and Sway editions. Debian's survey saw the same with Zorin. So a folder does
   not prove that its app was ever installed.
5. **Plasma's folders for browsers that were never installed exist here too**:
   up to eight names in `~/.var/app`, on eight of the ten distributions with Plasma (not
   Void nor Slackware). The Flatpak plugin ignores them since PR #59:
   checked by running `plumeau scan` on copies of these homes, with a `flatpak`
   command that lists no app.
6. **The second session adds little**: 0 to 3 entries that the first had not
   created.

## How it was measured

Each system is built in a container from the packages of its distribution, plus
the packages that carry the distribution's own settings when it has some
(CachyOS, Manjaro, EndeavourOS). The script starts the real service manager,
creates a user, opens a real session on a screen that exists only in memory,
and waits until no new file has appeared for 30 seconds. It logs out, then does
it all a second time.

The main program of the desktop (`gnome-shell`, `plasmashell`, `xfce4-panel`...)
must be running, otherwise the measure is refused.

An *entry* is a file or folder directly in the home, or directly in
`~/.config`, `~/.config/autostart`, `~/.cache`, `~/.local/share`,
`~/.local/state` or `~/.var/app`.

## What is left out of the list

- `~/.var/app/<id>`: the Flatpak plugin's business (see result 5).
- Names that differ on every computer (`~/.cache/ksycoca6_...`,
  `~/.cache/event-sound-cache.tdb...`): a definition cannot claim them.
- Settings that a distribution prepares for apps (result 4), or that belong to
  an app or an extension that can be removed alone: they are real leftovers once
  it is uninstalled. On Slackware, the mail and image programs of KDE are in this
  case. The paths are in `NOT_BASE`, in the script. The settings of i3
  and Sway are among them, because both are often installed just to try them.

## Limits

- These are packages installed in a container, not the live images that the
  installers copy. An edition may add packages that this survey did not see.
- No graphics card, no network, no sound card and no Bluetooth: a real computer
  may add a few files.
- Sessions open without typing a password, so the password safes
  (`~/.local/share/keyrings`, `~/.local/share/kwalletd`) may hold more in
  reality.
- Measured in English. In French, `~/Desktop` is `~/Bureau`, and so on.
- Not measured: Xfce on CachyOS, Enlightenment on Void and GNOME on Gentoo,
  which do not start in the container.
