# What GNOME Shell extensions leave behind (2026-12-23)

An extension adds something to the GNOME desktop: a dock, a clipboard history,
a link with the phone. It is a folder of JavaScript that runs inside GNOME
Shell, the program that draws the desktop. Users install it from
[extensions.gnome.org](https://extensions.gnome.org) or with Extension Manager,
without a package and without a password.

The site has 3572 extensions. The 1779 that support GNOME 48, 49 or 50 were
each installed, turned on and removed with `survey_gnome.py`, in a real GNOME
Shell without a screen: 1510 on Debian 13 (GNOME 48), 269 on Fedora 44
(GNOME 50). Per extension: [table](tables/gnome-extensions.md) (only those that
left more than their name, see point 1).

| Left after removal | Extensions |
|---|---|
| Their name in GNOME's list of extensions turned on | 1779 (100 %) |
| Settings of their own in dconf | 226 (13 %) |
| Files or folders of their own in the home | 125 (7 %) |
| Only files or folders in a shared place (`~/.config/gtk-4.0`...) | 28 (2 %) |
| A changed setting of GNOME itself | 21 (1 %) |
| Nothing but their name | 1432 (80 %) |

An extension can be in several lines. *dconf* is the one file,
`~/.config/dconf/user`, where GNOME and its programs keep all their settings.

## Main results

1. **GNOME remembers every removed extension.** Removing one deletes its folder,
   `~/.local/share/gnome-shell/extensions/<name>`, and nothing else. Its name
   stays in the setting `/org/gnome/shell/enabled-extensions`: 1779 times out
   of 1779. A name in this list without a folder is a trace of an extension that
   was there. Two cautions: an extension turned off before
   it is removed leaves the list, and a list copied from another computer names
   extensions that were never here.
2. **GSConnect is the one that leaves the most places**, and it is the 10th most
   downloaded. See below.
3. **Few leave files**: 7 % against 53 to 55 % of the Debian, Fedora and Arch
   packages with a window. 79 of the 153 that left files or folders left only
   empty ones.
4. **Settings are the usual leftover, and 13 % is a minimum.** Nobody changed
   anything during the survey: these 226 extensions wrote settings by
   themselves, or when their preferences window opened. 1268 of the 1779 (71 %) have settings of their own, and each one a
   user changes stays in dconf after the removal.
5. **These settings are easy to locate, not to attribute.** 1265 of these 1268
   extensions use only folders under `/org/gnome/shell/extensions/`. But the name
   of the folder is chosen by the author, and says nothing sure: `chromaleon`
   belongs to `user-accent-colors@fabito02`, and five different extensions share
   `clipboard-history`. The file that ties the two goes away with
   the extension.
6. **A few change GNOME itself and do not put it back**: 21 extensions. Seven
   leave another wallpaper (`shuzhi@tuberry` points to a file in `/tmp`, and
   `jfx-wallpaperchanger@josfx13.github.com` to `file:///undefined`), others the
   dark theme, the favourite apps, keyboard shortcuts or the window tiling. 46
   others wrote the default value back: written, but without effect.
7. **The names of the files are mostly clear**: 26 of the 150 places carry the
   exact name of the extension (`~/.config/copyous@boerdereinar.dev`), and most
   others a part of it. 23 have an unrelated name, such as `~/.config/bangs.json`,
   written by two different extensions.
8. **Some write in the home itself**: 13 extensions, among them `~/.dict_history.json`,
   `~/.commands.json`, `~/todo.txt`, `~/NotesExtension`, `~/Applications`.
   `~/undefined.bak` is a mistake of Forge, a window tiling extension (the 60th
   most downloaded): it copies its style sheet to a name it forgot to define.
9. **Some places are not the extension's to delete**: `~/todo.txt` holds the
   user's list, `claude-code-switcher` writes in `~/.claude`, four leave
   a `gtk.css`, the style sheet of every GTK app, and `gnube-config-manager`
   leaves a file in `~/.bashrc.d`, which every new terminal reads on Fedora.
10. **They are small**: the biggest are `~/.cache/gjs-osk` (39 MB) and
    `~/.cache/touchshell` (6 MB). Everything else is under 5 MB.

## GSConnect

Its code had been read on 2026-12-16 ([FINDINGS.md](FINDINGS.md)), it is now
measured, with the same result on GNOME 48 and 50. Once removed, there remain:

| Place | What it is |
|---|---|
| `~/.config/chromium`, `google-chrome`, `google-chrome-beta`, `google-chrome-unstable`, `microsoft-edge-beta`, `microsoft-edge-dev`, `mozilla`, and `BraveSoftware` (three versions) | one file each, which lets the browser talk to GSConnect. None of these browsers was installed |
| `~/.config/gsconnect` | certificate and **private key**, which identify the computer to paired phones |
| `~/.config/mimeapps.list` | created, to open phone numbers and SMS links with GSConnect. Shared: it holds the user's default apps |
| `~/.local/share/applications` | two entries, hidden from the menu |
| `~/.local/share/icons/hicolor/scalable/apps` | two icons |
| `~/.local/share/dbus-1/services` | a service that starts a program that is gone |
| `~/.local/share/nautilus-python`, `nemo-python` | links to a deleted file |
| `~/.cache/gsconnect` | empty |
| `/org/gnome/shell/extensions/gsconnect/` | settings |

So `~/.config/google-chrome` does not prove that Chrome was installed. A
browser folder holding only `NativeMessagingHosts` (`native-messaging-hosts` for
Mozilla) is not that browser's leftover.

## What it means for plumeau

Nothing is built here, these are notes for the phase of the app definitions.

- **An app definition cannot describe an extension today.** The
  [specification](../../docs/app-definitions.md) decides that an app is gone from
  its packages and its commands, and an extension has neither. It would need one
  more key, the name of the extension: it is installed if its folder exists in
  `~/.local/share/gnome-shell/extensions` or `/usr/share/gnome-shell/extensions`.
  GSConnect needs both, since Debian and Fedora also package it.
- **The list of point 1 can tell the origin**, for the 26 places that carry the
  exact name of an extension, without any definition.
- **Settings are not files.** plumeau moves files to the trash, and `~/.config/dconf`
  is in the exclusion list, rightly: the file holds the settings of the whole desktop.
  Removing the settings of one extension (`dconf reset -f`) would be a
  new kind of action, with its own backup. They take a few hundred bytes: showing
  them is probably enough.
- **A changed setting of GNOME must never be "repaired"**: plumeau cannot know
  whether the user or the extension chose it.

## How it was measured

GNOME Shell runs in a container with a virtual screen (`--headless`). Services a
container does not have (sessions, battery, network) are imitated with
`python-dbusmock`. The session had been opened once before, with a control
extension that does nothing, so that what GNOME writes at its first start is
not counted. For each extension: install, turn on, wait 45 seconds, open its
preferences window for 10 seconds if it has one, remove with
`gnome-extensions uninstall`, close the session, compare the home and dconf.
That command asks GNOME Shell to do the removal, with the function
(`UninstallExtension`) it offers to every other program.

**Checks.**

- The control extension, measured four times on each system, leaves nothing
  but caches of the graphics driver.
- 80 extensions drawn at random were measured again with 180 seconds instead of
  45: all 80 left the same places and settings.
- The first 182 were measured a second time: the containers together had reached a
  limit of the system (number of watched folders, `max_user_instances`) that
  stopped some of them.

## Limits

- **Nobody used the extensions**: no phone paired, no account, no option changed.
  These are minimums, above all for settings.
- **50 stopped with an error and 20 did not load**, for lack of a program (tmux,
  tesseract), of hardware, of a lock screen, or because they were not made for
  that version. 7 more only work on the lock screen, which was not opened. They are in
  the numbers above.
- One made GNOME Shell stop (`wallpaper-changer@vladyslav.local`): its folder was
  deleted by the script, not by GNOME.
- The 1769 extensions that stop at GNOME 47 or before were not measured, nor
  the 24 that are only for GNOME 51.
- Extensions installed by a package (`gnome-shell-extension-...`) were not measured
  here, and can leave less: GSConnect as a package leaves only
  `~/.config/gsconnect` and `~/.cache/gsconnect`, see [FINDINGS.md](FINDINGS.md).

## Running it again

Needs Docker, 12 GB of disk, and 0.5 GB of memory per job. With 20 jobs
or more, raise the limit first: `sysctl fs.inotify.max_user_instances=8192`.

    ./survey_gnome.py list                    # index of the site
    ./survey_gnome.py images                  # the two desktops
    ./survey_gnome.py run --jobs 20 --skip-done
    ./survey_gnome.py run gsconnect@andyholmes.github.io --shell 50
    ./survey_gnome.py report

The raw results are in `data/raw-results-gnome-2026-12-23.tar.xz`: `results-gnome/`,
`results-gnome-long/` (the 80 measured for 180 seconds) and the index of the site
that day.
