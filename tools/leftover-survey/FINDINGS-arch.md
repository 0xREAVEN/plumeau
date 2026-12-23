# What the rest of Arch Linux leaves (2026-12-23)

The earlier survey ([FINDINGS.md](FINDINGS.md), eighth batch) measured the 1457
official packages of Arch with a menu entry. This one measures nearly
everything else, 17,397 packages:

- the official packages **without** a menu entry (core, extra, multilib):
  commands, services, libraries, fonts, themes;
- the packages of the **AUR**, where Arch users share recipes for what Arch
  does not package. Building them takes too long, so these are the ones that
  [Chaotic-AUR](https://aur.chaotic.cx/) publishes already built.

| | Candidates | Measured | Leave a place of their own in the home |
|---|---|---|---|
| AUR, with a menu entry | 921 | 873 | 634 (73 %) |
| AUR, with commands | | 945 | 145 (15 %) |
| AUR, neither | | 1411 | 0 |
| Official, with commands | | 5037 | 499 (10 %) |
| Official, neither | | 9131 | 0 |
| **Total** | **17,637** | **17,397** | **1278** |

Of the 921 with a menu entry, 39 have no visible one and were measured with
the commands. 240 packages have no result: 180 are part of the test image itself
(`filesystem`, `tzdata`...), 28 conflict with another package, 17 need a
package that no longer exists, 14 are too big for the disk (AMD's ROCm), and one
could not be downloaded.

The lists: [`tables/arch-2026-12-23.md`](tables/arch-2026-12-23.md). Raw results:
`data/raw-results-arch-2026-12-23.tar.xz`.

## What it shows

1. **A package without any command leaves nothing in the home.** Not one of the
   10,542 libraries, fonts and themes did. The app definitions can ignore them.
2. **Commands leave little when they are only started.** Each one was run alone,
   then with `--help`: 644 packages of 5982 (11 %) left something of their own,
   against 57 to 73 % for apps with a window. Real use writes more, so this is a
   minimum. A few write even when only asked for help: `npm`, `gcloud`, `az`,
   `codex`, `wrangler`, `pm2`.
3. **On Arch, several packages share one folder, and this is a trap.** The same
   app often exists as `name`, `name-git` (latest code) and `name-bin`. Of the
   120 pairs where both left something, **113 left exactly the same places**, 5
   some in common, and only 2 kept them apart (`lapce-git`, `signal-desktop-beta`).
   `~/.config/qBittorrent` belongs to six packages, `~/.wine` to six,
   `~/.config/mozilla` to four Firefox packages and to Mozilla VPN. So if
   `firefox` is gone but `firefox-developer-edition` is installed, the folder is
   **not** a leftover. An app definition for Arch must name every variant, and
   nothing may be proposed while one of them is installed.
4. **AUR apps leave more, and more in plain sight.** Visible folders at the top
   of the home, made at first start: `~/Postman`, `~/bruno`, `~/ES-DE`,
   `~/grassdata`, `~/Amiberry`, `~/SeaDrive`, `~/MEGA`. Several are meant to hold the user's
   own files: propose them only if empty, as decided for `~/Zotero`.
5. **A name does not tell whose folder it is**, here either: 218 of the 1107
   places of the AUR apps (20 %) have a name unrelated to the package.
6. **Some create the folders of other apps.** Free Download Manager creates
   `~/.config/google-chrome`, `~/.config/BraveSoftware` and `~/.mozilla`, without
   any of these browsers: they only hold its link to them (`NativeMessagingHosts`). `mermaid-cli` creates `~/.config/chromium`.
7. **The biggest leftovers are downloads made at first start**: `juliaup`
   1 GB in `~/.julia`, OpenCode 700 MB, `kani` 930 MB in `~/.rustup` and
   `~/.kani`, Discord PTB and the Minecraft launcher about 500 MB each.

## What pacman leaves in the system

- **763 of the 17,397 packages (4 %) leave something in `/etc`, `/var`, `/opt`,
  `/srv` or `/usr/local`**, as for the apps (5 %) and unlike Debian (51 %).
  Mostly data folders made at install time and listed by no package:
  `/etc/fonts` links (79), `/var/lib/geoclue` (73), `/var/lib/colord` (66),
  TeX indexes (49). Databases and servers leave their (empty)
  data folder: `/var/lib/postgres`, `/var/lib/zabbix`, `/var/lib/clamav`.
- **No `.pacsave` file at all.** pacman keeps one only for a configuration file
  the user edited, so a future pacman plugin can only be tested with edited files.
- **1371 packages (8 %) leave a system user**, `polkitd` first (575). It often
  comes from a dependency.
- `firejail-pacman-hook` leaves links in `/usr/local/bin` that replace commands such
  as `ping` and `strings`, and now point to a program that is gone.

These are counted per package installed, dependencies included: the same
`/var/lib/geoclue` is seen again for each package that brings `geoclue`. And what
the libraries of the test image had already created is not seen.

## The results of 2026-12-22, corrected

Two defects of the tool, found by other surveys the same night, touched the
1457 apps measured the day before: `~/.local` belonged to root, and Chromium
and Electron apps could not start their sandbox. 1456 of them were
measured again with both corrected (one no longer installs).

- 1432 (98 %) left the same places of their own in the home.
- 18 left something only the second time. They had looked clean and are
  not: Chromium's cache, DeltaChat, draw.io, Feishin, Mattermost, Mullvad VPN,
  Podman Desktop, Super Productivity, Zettlr, Vivaldi's cache, Jami,
  MediathekView, PPSSPP, VLC, Quadrapassel...
- The 6 others left a place less, or a file whose name changes each time. A place
  seen in either measure counts.

The new results are the last part of the table; `tables/arch.md` still shows the
first ones.

The packages of this survey measured before the correction were measured again
too: 4005 of 4018 gave the same result. Six had been missing a place in
`~/.local`: `distrobox`, `pipx`, `unityhub`, `tor-browser-bin`, `edopro-bin` and
`fooyin-git`.

## Changed in plumeau

Five more places that no app definition may claim (safety rule 8), in
`tests/test_app_definitions.py` and in the survey's own list: libraries
(`~/.cache/JNA`, `~/.cache/snowflake`, `~/.config/configstore`), the logs of the
UKUI desktop (`~/.log`), and what belongs to the user (`~/.android`, which holds
the keys of their phones). The numbers above use the longer list, with the places
that [the Fedora survey](FINDINGS-fedora.md) added the same day.

## Limits

- **Started, not used.** Most commands print their help and stop. At most 15
  commands per package, 150 seconds in all.
- Services were not started: there is no systemd in the container. What a
  running server writes in `/var/lib` is not measured.
- 162 of the 873 AUR apps (19 %) ended before the 90 seconds, 33 of them because a
  program was missing (error 127): their results may be incomplete.
- Chaotic-AUR holds about 3,300 packages, chosen by demand; the AUR
  has over 100,000.
- No graphics card, no real session: as in FINDINGS.md.

## How it ran, and running it again

About 80 to 110 packages a minute on 4 processors, once pacman was made faster:
disk writes not waited for (`eatmydata`), and the hooks that rebuild icon and
file type lists turned off. Checked on 64 packages measured both ways: 63 gave the
same result, and one left a place more.

    ./survey_commands.py --distro arch run htop tig --jobs 14 --skip-done \
        --preinstall data/arch-commands-common-packages.txt
    ./survey_native.py run chromium --app-sandbox --jobs 24 --skip-done \
        --preinstall data/arch-common-packages.txt

`--app-sandbox` lets Chromium and Electron start their own sandbox, whatever
the app's name, instead of a list of apps to start with `--no-sandbox`. For the AUR,
the `chaotic-aur` repository and its key were added to the image by hand, as
its site explains. This run also used a local mirror, to download each package once.
