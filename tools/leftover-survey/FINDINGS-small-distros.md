# What apps leave on Solus, Slackware and AerynOS (2026-12-23)

The same measure as in [FINDINGS.md](FINDINGS.md), for three smaller
distributions, each with its own package manager: install a package, start its
app for 90 seconds on a virtual screen, remove it, and list what is new. Every
package with a menu entry was tried (x86_64), except the biggest downloads on
Slackware.

| | Package manager | Candidates | Measured | No visible menu entry | Failed |
|---|---|---|---|---|---|
| Solus | eopkg | 1056 | 949 | 104 | 3 |
| Slackware 15.0 | pkgtools | 2072 | 1986 | 82 | 4 |
| AerynOS | moss | 312 | 252 | 60 | 0 |

For Slackware: 226 official packages, and 1760 of
[SlackDCE](https://slackware.uk/slackdce/), a community repository that builds
the SlackBuilds.org recipes. Its 188 apps that need more than 150 MB of
downloads were left out, to spare a mirror run by volunteers.

Every result: [`tables/solus.md`](tables/solus.md),
[`tables/slackware.md`](tables/slackware.md),
[`tables/aerynos.md`](tables/aerynos.md). Raw results:
`data/raw-results-small-distros-2026-12-23.tar.gz`.

## What it shows

1. **About 60 % of the packages leave something of their own in the home**:

   | | Solus | Slackware | AerynOS |
   |---|---|---|---|
   | Something of their own | 590 (62 %) | 1196 (60 %) | 147 (58 %) |
   | Nothing at all | 234 (25 %) | 214 (11 %) | 52 (21 %) |
   | Only in shared places | 125 (13 %) | 576 (29 %) | 53 (21 %) |
   | Name unrelated to the package | 21 % of the places | 27 % | 34 % |

   Many old apps on Slackware write in shared places (`~/.config/gconf`,
   `~/.cache/fontconfig`), hence the third line. The share of
   unrelated names depends on the mix of apps, so compare it with care.
2. **What decides is the age of the app, once more, not the package format.** For
   the packages with the same name that left something of their own in both:

   | | In both | Exactly the same places | Some in common | None |
   |---|---|---|---|---|
   | Solus and Arch | 332 | 299 (90 %) | 27 | 6 |
   | Solus and Fedora | 321 | 272 (85 %) | 46 | 3 |
   | Solus and Debian | 321 | 250 (78 %) | 61 | 10 |
   | AerynOS and Arch | 106 | 80 (75 %) | 25 | 1 |
   | Slackware and Debian | 533 | 386 (72 %) | 96 | 51 |
   | Slackware and Arch | 368 | 244 (66 %) | 97 | 27 |

   Solus and AerynOS follow new versions; Slackware 15.0 dates from 2022. Most
   of its differences are the older places of the same app: `~/.xca` (now
   `~/.local/share/xca`), `~/.etr` (now `~/.config/etr`), and 52 KDE
   apps that wrote `~/.config/<app>rc` and now write
   `~/.local/state/<app>staterc`. This compares equal names only.
3. **An app can still create the folders of other browsers.** 1Password creates
   those of eight browser versions (Chrome, Chromium, Brave, Edge,
   Vivaldi...) and `~/.mozilla`; Opera creates `~/.config/google-chrome`. Such a
   folder does not prove that the browser was installed.
4. **New shared places**, never to be proposed:
   `~/.local/share/gsettings-data-convert` (309 packages on Slackware: old
   GNOME settings), `~/.cache/samba` (32), and three files of KDE families:
   `~/.config/akonadi_akonotes_resource_0rc`,
   `~/.local/share/akonadi_maildir_resource_0`, `~/.config/knfsshare`. They are in
   the list of `survey_native.py`; plumeau's own list
   (`tests/test_app_definitions.py`) does not have them yet.
5. **Visible folders in the home**: 22 packages on Solus, 55 on Slackware, none
   on AerynOS.

## What each package manager leaves in the system

- **Slackware: configuration files stay, and nothing remembers them.** A
  package holds `/etc/x.new`, and its install script renames it to `/etc/x`.
  `removepkg` only knows the first name, so `/etc/x` stays, even if nobody changed
  it. 221 packages (11 %) leave something in `/etc`: `/etc/geoclue`,
  `/etc/cups/cupsd.conf`, `/etc/mplayer/mplayer.conf`...
  Removed packages keep their file list in `/var/log/pkgtools/removed_packages`,
  `.new` names included: a plugin could tell with certainty where such a file
  comes from. No package created a system user: the recipes ask the
  administrator to do it.
- **Solus: 114 packages (12 %) leave something**, mostly links that start a
  service (`/etc/systemd/system/...`) and folders filled at run time
  (`/etc/ModemManager`, `/etc/libnl`). 40 leave a system user. Solus keeps
  default settings in `/usr`, so `/etc` holds little else.
  Downloaded packages stay in `/var/cache/eopkg/packages`, 53 MB per app on
  average, up to 2.1 GB (`bisq`); `eopkg delete-cache` empties it.
- **AerynOS: a removed app is still on the disk, whole.** moss keeps the earlier
  states of the system in `/.moss/root/<number>`, to go back to them. Checked
  with `signal-desktop`: `/.moss` went from 1872 MB to 2392 MB, stayed there
  after `moss pkg remove`, and came back to 1872 MB only with
  `moss state remove`. On average 160 MB per app. This is a feature, not a
  leftover: plumeau could show the size, and must not touch it.
  Besides that, 26 packages (10 %) leave something in `/etc` or `/var` and 10 a system
  user.

## Can the numbers be trusted?

- **36 apps of Solus and AerynOS drawn at random and 24 of Slackware were
  measured a second time**, with the final version of the tool and images built
  from its recipes: all 60 left the same places.
- **551 Solus apps were measured twice** because of a defect in the test home (see
  below): 545 left the same places. 3 of the others come from Chromium's sandbox,
  2 are mail apps that wrote fewer shared KDE or GNOME files, and one is the
  defect itself.
- **The 400 apps that had stopped with an error were measured again** after two
  corrections. 379 gave the same places, 21 left more; this second result is
  the one kept. 366 still stop: 131 on Solus, 208 on Slackware, 27 on
  AerynOS. For those, places may be missing. Many are broken as
  packaged, or need a device, a server or a program they do not bring (Java).

Defects found on the way, all corrected before these numbers:

- `~/.local` belonged to root in the test home (found by the AppImage survey).
  Of 551 Solus apps, it had hidden the places of **one**, `fooyin`.
- Chromium and WebKitGTK apps stop when their own sandbox cannot start in a
  container: it is now turned off for them.
- Slackware: some audio apps hold special rights (`cap_sys_nice`) and
  did not start at all, the machine had no D-Bus identifier, and the configuration files
  of official packages were not seen.
- AerynOS: the first test system had no graphics driver; everything was measured
  again.

## Limits

- One start of 90 seconds, without any use, as in the other surveys.
- Slackware 15.0 is the stable version; the development version has newer apps.
- Slackware packages do not name what they need. The image holds every official
  package, as a normal Slackware does; for SlackDCE, its index gives the others,
  and they are removed with the app.
- The most common libraries of Solus are in the image from the start, so what they
  leave in `/etc` is not seen.
- AerynOS is still in development and has few packages. It has no virtual
  X11 screen: apps ran on Weston, with Xwayland.
- No systemd is running in the containers: what a service would write is missing.

## Running it again

Each distribution downloads from `MIRROR`, a local copy or cache of the
repositories at `http://172.17.0.1:8099/<host>/<path>` (any HTTP cache does):
thousands of installs must not all reach the real servers.

```sh
./survey_small_distros.py solus image --preinstall data/solus-common-packages.txt
./survey_small_distros.py solus run geany vlc --jobs 20 --skip-done

./survey_small_distros.py slackware image
./survey_small_distros.py slackware plan > plan.json      # what to install
./survey_small_distros.py slackware run --plan plan.json xca --jobs 26

./survey_small_distros.py aerynos image
export AERYNOS_ROOTS=/var/tmp/aerynos-roots
# then the test system: `aerynos-root.sh make $(cat data/aerynos-base-packages.txt)`
# in a container that may mount, see the top of that file
./survey_small_distros.py aerynos run geany --jobs 5

./survey_small_distros.py solus report                    # Markdown table
```

The candidates of Solus and AerynOS are in `data/small-distros-apps.json`.
