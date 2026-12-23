# What apps leave behind on Gentoo (2026-12-23)

The same measure as in [FINDINGS.md](FINDINGS.md), for Gentoo: install an app
in a fresh container, start it once for 90 seconds on a virtual screen, remove
it with the packages that came with it, and list what is new in the home and in
the system folders. Script: `survey_gentoo.py`. Per app: [table](tables/gentoo.md).

Gentoo compiles packages on the user's machine, from recipes (*ebuilds*). Since
2023 it also publishes some of them already built. Both kinds were measured.

| | Candidates | Measured | Not measured |
|---|---|---|---|
| Published already built | 535 | 467 | 66 have no visible menu entry, 2 did not finish |
| Only as source, compiled here | 1327 | 443 | 142 have no visible menu entry, 67 did not compile or download, 675 not tried |

910 apps in all. The ones not tried are mostly the longest to compile.

## Main results

1. **Half of the apps leave something of their own in the home**: 456 of 910
   (50 %), 185 (20 %) only touch shared places, 269 (30 %) leave nothing.
   Debian, Fedora and Arch gave 53 to 55 %.
2. **The places are the same as on the other distributions.** For the packages
   with the same name that left something of their own in both:

   | | In both | Exactly the same places | Some in common | None |
   |---|---|---|---|---|
   | Gentoo and Debian | 281 | 206 (73 %) | 67 | 8 |
   | Gentoo and Fedora | 266 | 200 (75 %) | 61 | 5 |
   | Gentoo and Arch | 258 | 222 (86 %) | 31 | 5 |

   The few with nothing in common are other versions: Scribus 1.7 writes
   `~/.config/scribus-1.7`, 1.6 writes `~/.config/scribus`. So app definitions
   need no Gentoo variant, only the old and new places of each app.
3. **A name does not tell whose folder it is**: 28 % of the 840 places have a
   name unrelated to the package (23 to 26 % elsewhere). For 86 of the 456 apps,
   nothing is in `~/.config`, `~/.cache` or `~/.local`.
4. **127 places, from 98 apps, had never been seen** in the earlier batches, in
   any format. Gentoo ships apps the others do not, such as Moneydance
   (`~/.moneydance`) and MegaMek (`~/.megamek`).
5. **Nine apps make a visible folder**: `~/Zotero`, `~/Calibre Library`,
   `~/thunderbird`, `~/logseq`, `~/gPodder`, `~/gtk-gnutella-downloads`,
   `~/Documents/MuseScore4`, `~/Desktop/Capture` (Entangle) and
   `~/Pictures/Screenshots` (Wine). All may hold the user's own files.
6. **An app wrote in `~/.local/bin`**: Logseq. The earlier batches could not
   see this, see "Two faults" below.
7. **`~/.local/share/keyrings` is written by 15 apps** (Slack, Spotify, Vivaldi,
   Edge, Geary...). It holds the user's saved passwords and must never be
   offered. The survey's shared list does not have it yet, so the table shows
   it as the app's own.
8. **System folders**: 65 of 910 (7 %) leave something new in `/etc`, `/var`,
   `/opt`, `/srv` or `/usr/local`, nearly always made at install time and listed
   by no package: `/etc/ssl/certs/java` (27 apps), `/etc/java-config-2` (26),
   `/var/lib/wxwidgets` (15), `/etc/texmf`. 23 leave a system user. (Debian:
   51 %, Fedora: 14 %, Arch: 5 %.) What comes from the common libraries, already
   in the image, is not counted.

## What a Gentoo plugin could rely on

Checked by hand with one package (`joe`), not over the whole batch:

- Portage, Gentoo's package manager, removes an untouched file of `/etc` with
  its package, but **keeps one the user edited** (`/etc/joe/joerc`), without
  renaming it.
- It has no "removed but configured" state like Debian: the package's record in
  `/var/db/pkg` is gone, and with it the list of its files.
- `/var/log/emerge.log` still names every package removed, with the date. It
  gives a name, not the files. Tying a file of `/etc` to a package would
  therefore be a guess, which safety rule 4 forbids.

## Method

`emerge` could not be used to choose the packages. Gentoo publishes several
builds of a package, made with different options (*USE flags*), and `emerge`
only takes those that match the machine: it refused many apps, Firefox and LibreOffice
among them.
`gentoo_plan.py` picks for each dependency a build that suits the packages
needing it, then checks that no shared library is missing. `emerge` still does
the installing and the removing.

Apps with no published build were compiled in a separate container, from the
least work to the most, without optimisation (`-O0`, first ones `-O1`): that
changes their speed, not where they write.

**Checks.** 40 apps drawn at random were measured a second time: all 40 left
the same places of their own. Four apps measured without the common libraries
in the image gave the same own places as with them.

**Two faults of the scripts**, found by the other surveys of the same night,
were fixed here before any result was kept:

- `~/.local` belonged to root, so no app could make `~/.local/bin`. The Debian,
  Fedora and Arch results of 2026-12-22 have this fault.
- Chromium and Electron apps stop at once (exit code 133) because their own
  sandbox cannot start in a container. They are now started again with
  `--no-sandbox`: 24 apps ran that way, among them Chrome, Discord and Signal.

## Limits

- 102 of the 910 apps (11 %) stopped with an error, and may be incomplete: a
  missing optional package (LÖVE games, Java 11), no graphics or sound card, or
  a password prompt (`gparted`). They have an `exit_code` in the raw results.
- Options are those of a systemd desktop. A Gentoo user chooses their own, and
  can so have more or fewer leftovers.
- As always: one start, 90 seconds, nobody using the app.
- `/var/lib/polkit-1/.cache`, in 84 raw results, is a trace of the container's
  own polkit service, not of the apps. It is left out of the numbers above, and
  of future runs.

## Running it again

Needs Docker and about 60 GB of free disk.

    ./survey_gentoo.py fetch               # base system, package tree, index
    ./survey_gentoo.py image               # with the common libraries
    ./survey_gentoo.py build apps.txt --jobs 4   # only for unpublished apps
    ./survey_gentoo.py plan apps.txt       # "category/package", one per line
    ./survey_gentoo.py run --jobs 24 --skip-done
    ./survey_gentoo.py report

`fetch` takes the packages of the day, so the versions will differ. The raw results are in
`data/raw-results-gentoo-2026-12-23.tar.gz` (one JSON file per app), and
`data/gentoo-common-packages.txt` lists the libraries put in the image.
