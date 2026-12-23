# What a new home folder holds, on Debian and its family (2026-12-23)

The other surveys measure what one app adds, in containers without a desktop.
This one measures the starting point: the home folder of a new user after the
first two logins, on a system just installed, before any app is opened.
plumeau must never offer these files.

Script: `survey_desktop.py`. Per path: [table](tables/base-files-debian.md).
List read by the tests: `data/base-files-debian.txt`.

## Main results

28 systems: Debian 13 with its seven desktops, Ubuntu 24.04, 26.04 and 26.10,
ten other editions of Ubuntu, Linux Mint 27 (three) and LMDE 7, Zorin OS 18
(two), Pop!_OS 24.04 and elementary OS 8.1. The desktop really ran on
all of them.

1. **A new home is not empty**: 25 to 78 entries before any app is opened, 42
   in the middle. KDE writes the most (74 to 78), LXQt and LXDE the least.
2. **Two thirds of these places were not protected.** Of the 225 paths kept for
   the list, 144 were in no list of shared places, `~/.bashrc`, `~/.profile`,
   `~/.config/cinnamon` and `~/.config/plasmashellrc` among them. 75 of these
   144 had never shown up in any survey of apps. No definition may claim them
   now: `tests/test_app_definitions.py` reads the list.
3. **KDE creates Flatpak folders for browsers that were never installed.** On
   Debian 13 KDE, Kubuntu and Ubuntu Studio, the first login makes 6 or 7
   folders such as `~/.var/app/com.google.Chrome` and
   `~/.var/app/org.mozilla.firefox`, for the browser integration of Plasma.
   Flatpak itself is not installed on these images, so plumeau says nothing.
   Once the user installs it, plumeau reports all of them as `certain` and
   pre-selects them: verified by running `plumeau scan` on the same folders
   with a `flatpak` command that lists no app. Each holds a small launcher and
   one settings file, never `cache`, `config` and `data` together as for an
   app that ran. Fixed in PR #59, from the survey of Fedora and Bazzite, which
   found the same: with it, the same test reports nothing.
4. **plumeau found nothing on any of the 28 systems**, as it should.
5. **A folder does not prove that its app was ever there.** Zorin prepares
   `~/.config/BraveSoftware` in every new home, Zorin and Xubuntu
   `~/.config/libreoffice`, Ubuntu MATE `~/.config/smplayer` and
   `~/.config/tilda`. The future reader of definitions would offer them as
   leftovers of an app that may never have been installed. They would not be
   pre-selected (`likely` at most), but the text should not say "uninstalled"
   as a fact.
6. **The same desktop writes the same places everywhere**, plus a few names of
   the distribution's own: `~/.config/xubuntu`, `~/.local/share/pop-transition`,
   `~/.local/share/session_migration-zorin`.

## How it was measured

The official live image of each distribution holds the very system that its
installer copies to the disk. The script starts it in a container, creates a
user, and opens a real session of the default desktop: same systemd, same
D-Bus, same session command as from the login screen. It waits until no new
file has appeared for 20 seconds, logs out, logs in again, and logs out. Then
it runs `plumeau scan` on the result.

"Desktop ran" is not assumed: the main program of the desktop (`gnome-shell`,
`plasmashell`, `xfce4-panel`...) had to be running, and the X11 desktops were
photographed.

An *entry* is a file or folder directly in the home, or directly in
`~/.config`, `~/.cache`, `~/.local/share`, `~/.local/state` or `~/.var/app`.

## What is left out of the list

- `~/.var/app/<id>`: the Flatpak plugin's business (see result 3).
- Names with a checksum in them (`~/.cache/ksycoca6_...`,
  `~/.cache/event-sound-cache.tdb...`): they differ on every computer, so a
  definition, which names exact paths, cannot claim them.
- Settings that a distribution prepares for apps (result 5): they are real
  leftovers once the app is uninstalled. The ten paths are in `NOT_BASE`, in
  the script.

## Limits

- No graphics card, no network, no sound card and no Bluetooth in the
  container. A real computer may add a few files, for instance for a second
  screen.
- The live image also holds the installer and its tools, which the installed
  system does not keep. Debian's put an "Install Debian" icon in `~/Desktop`.
- Ubuntu installs its first snaps (Firefox, the app store) at the first boot,
  which cannot work in this container. Their files go to `~/snap`, already
  protected.
- The session starts without typing a password, so the password safe
  (`~/.local/share/keyrings`) is not always created.
- Measured in English. In French, `~/Desktop` is `~/Bureau`, and so on.
- Nothing was opened or clicked. Files that a preinstalled app creates when it
  is first opened are in the other surveys.
- The sessions were opened up to six at a time on 4 processors; a slow start
  can make a small part of a desktop give up, without changing the folders it
  had already created.
- Not measured: Devuan and MX Linux (their images are laid out differently),
  Kali (no desktop live image in its current folder), Deepin.
