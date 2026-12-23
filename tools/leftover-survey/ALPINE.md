# What apps leave on Alpine Linux (apk)

Measured on 2026-12-23 on Alpine 3.25 (repositories main and community). It
is the survey of [FINDINGS.md](FINDINGS.md) for one more format: install a
package, start it for 90 seconds, remove it, list what is new. postmarketOS
uses the same packages.

| | Candidates | Measured | Not measured |
|---|---|---|---|
| Alpine packages with a `.desktop` file | 932 | 800 | 129 have no visible menu entry, 3 cannot be installed (haruna, plasmatube, pcsc-tools-gscriptor: a dependency is missing in Alpine 3.25) |

137 of the 800 package names were in none of the Debian, Fedora and Arch
surveys. Per app: [tables/alpine.md](tables/alpine.md). Raw results:
`data/raw-results-alpine-2026-12-23.tar.gz`.

## Main results

1. **Alpine is like the others**: 461 of 800 packages (58 %) leave something
   of their own in the home, against 53 to 55 % on Debian, Fedora and Arch.
   291 only touch shared places and 48 leave nothing at all.
2. **A definition written for another distribution works here.** Packages with
   the same name that left something of their own on both sides:

   | | In both | Exactly the same places | Some in common | None |
   |---|---|---|---|---|
   | Alpine and Arch | 299 | 267 (89 %) | 29 | 3 |
   | Alpine and Fedora | 277 | 216 (78 %) | 57 | 4 |
   | Alpine and Debian | 290 | 215 (74 %) | 70 | 5 |

   Alpine and Arch are the closest, probably because both ship recent
   versions (not checked app by app). Two examples: Bluefish uses
   `~/.config/bluefish` on both and `~/.bluefish` on Debian; Powermanga uses
   `~/.config/tlk-games` here and `~/.config/tlk-game` on Debian and Fedora.
3. **A shared place that plumeau must never offer: `~/.config/glib-2.0`.**
   251 packages created it, and none on Debian, Fedora or Arch. GTK apps keep their settings in dconf when it is
   installed; few Alpine apps ask for it, so they all write in the same file
   instead, `~/.config/glib-2.0/settings/keyfile`. Deleting it would reset every
   GTK app at once. It is now in the list that app definitions are checked
   against (safety rule 8, `tests/test_app_definitions.py`) and in the
   survey's own list.
4. **A family of apps**: 16 CuboCore apps (coreaction, corefm, corepad...)
   share `~/.config/cubocore`. It may be offered only when all are gone.
5. **The standard folders hold nearly everything**: for 41 of the 461 packages
   (9 %), a scan of `~/.config`, `~/.cache` and `~/.local` would find nothing,
   against 30 % on Debian. Visible folders: `~/Zotero`, `~/gPodder`,
   `~/grassdata`, `~/Audiobooks`, `~/Projects`, `~/FS-UAE`, `~/osmin`, and some
   in `~/Documents`, `~/Pictures` and `~/Videos`. They can hold the user's
   own work.
6. **The system folders are clean**: after the removal 31 of 800 packages (4 %)
   leave something new in `/etc`, `/var`, `/opt`, `/srv` or `/usr/local`,
   against 51 % on Debian, 14 % on Fedora and 5 % on Arch. It is made at run or
   install time and listed by no package: `/var/cache/swcatalog` (15),
   `/etc/udev/hwdb.bin` (12), `/var/lib/geoclue` (8). 55 packages leave a
   system user, mostly `avahi` (32).

## What an apk plugin could find

Tested by hand with `cups`, outside the survey:

- `apk del` deletes the untouched configuration files, and **keeps the ones the
  user changed, in place and under the same name** (no `.rpmsave` or
  `.pacsave` copy). `apk del --purge` deletes them too.
- After that, apk no longer knows the package: `apk audit` only reports that
  `/etc/cups/` belongs to nothing, and `/var/log/apk.log` keeps the command
  typed, not the files. So a plugin could list these files, but not name their
  origin with certainty (safety rule 4): never `certain`, never pre-selected.
- Installing the package again keeps the user's file and puts the new one
  beside it, as `.apk-new`.

## Can it be trusted?

- All the packages but one (Mixxx) were measured twice, with an image corrected in between
  (see below). Of the 676 apps that ran normally both times, **674 left
  the same places of their own**. The other two: KAddressBook and KDE Partition
  Manager, each with one file seen only once.
- The published results are those of the second measure.

## Limits

- One start, 90 seconds, nobody using the app, no graphics card.
- 64 apps (8 %) stopped with an error and 15 more ended by themselves: their
  results may be incomplete. Main reasons: they only work on Wayland or on
  a phone, need hardware or a running desktop, or have a dependency that
  Alpine does not install. LibreOffice crashes in the container, after creating
  `~/.config/libreoffice`.
- Alpine installs no "recommended" packages. 102 results come from a second try
  with 24 optional packages present (`data/alpine-optional-packages.txt`),
  because the app had stopped too early without them. They are marked
  `with_optional_packages`. dconf came with them, so these apps did not
  write `~/.config/glib-2.0`. Their `system` part comes from the first try.
- For 8 apps the menu entry and the program are in two packages (Emacs, kitty,
  Drawpile, Solaar...): both were installed and removed together, see
  `COMPANIONS` in `survey_native.py`.
- `~/.cache/fontconfig` was created by 666 packages. It is the font cache of the
  new user of the container, not a sign of the app.

Faults of the survey image, found and fixed before the second measure:
apps could not create anything directly in `~/.local` (found by the AppImage
survey; no Alpine app turned out to do so), apps showing web pages with
WebKit, and Chromium, stopped at once because their sandbox cannot start in a
container.

## Running it again

    ./survey_native.py --distro alpine run gimp vlc-qt --jobs 28 --skip-done \
        --preinstall data/alpine-common-packages.txt
    ./survey_native.py --distro alpine report

`data/alpine-common-packages.txt` holds 364 libraries that at least 5 % of these
apps depend on. The list of packages with a `.desktop` file comes from
<https://pkgs.alpinelinux.org/contents>. About 14 packages a minute on
4 processors; a local copy of the Alpine mirror avoids downloading the same
package many times.
