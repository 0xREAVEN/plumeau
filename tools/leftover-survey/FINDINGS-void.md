# What apps leave on Void Linux (2026-12-23)

The same measure as in [FINDINGS.md](FINDINGS.md), for Void Linux and its
package manager, xbps: install a package, start its app for 90 seconds on a
virtual screen, remove it, and list what is new. Every package of the `current`
and `nonfree` repositories with a menu entry was tried (x86_64, glibc; not the
three 32-bit ones).

| Candidates | Measured | No visible menu entry | Failed |
|---|---|---|---|
| 1429 | 1296 | 133 | 0 |

Every result: [`tables/void.md`](tables/void.md). Raw results:
`data/raw-results-void-2026-12-23.tar.gz`.

## What it shows

1. **776 of the 1296 packages (60 %) leave a folder of their own in the home**,
   against 53 to 55 % on the other distributions. 104 (8 %) leave nothing at
   all; the other 416 only write in shared places. Part of the difference comes
   from the tool: browsers and web apps now really start (see below).
2. **A definition written for another distribution works on Void.** For the
   packages with the same name that left something of their own in both:

   | Void and... | In both | Exactly the same places | Some in common | None |
   |---|---|---|---|---|
   | Fedora | 412 | 365 (89 %) | 46 | 1 |
   | Arch | 392 | 348 (89 %) | 36 | 8 |
   | Debian | 417 | 342 (82 %) | 63 | 12 |

   As before, the differences are mostly versions: `~/.config/ardour9` on Void
   and `~/.config/ardour8` on Debian. This compares equal names only. Void often keeps
   the author's spelling (`CopyQ`, `Aegisub`), so 345 of its packages match no
   name elsewhere, although many are the same apps.
3. **A name does not tell whose folder it is**, here either: 237 of the 1329
   places (18 %) have a name unrelated to the package. 120 of the 776
   packages (15 %) leave everything outside the standard folders.
4. **`~/.config/glib-2.0` is shared.** 479 apps (37 %) create it. GLib keeps the
   settings of all GTK apps there when dconf is not installed, and on Void
   an app does not bring dconf. It must never be proposed.
5. **Opera and Persepolis create the folders of other browsers.** Both create
   `~/.config/google-chrome`, and Persepolis also those of Chromium, Brave,
   Vivaldi and Opera, and `~/.mozilla`. In `~/.config/google-chrome` there is
   nothing but `NativeMessagingHosts`: such a folder does not prove that the
   browser was installed.

## What xbps leaves in the system

- **81 of the 1296 packages (6 %) leave something in `/etc` or `/var`**, like Arch
  (5 %) and unlike Debian (51 %). It is mostly folders made at install time or
  by a service: `/var/lib/upower` (27), `/etc/NetworkManager` (11),
  `/var/lib/AccountsService` (10), `/etc/geoclue` (9). Files that come from the
  common libraries, in the image from the start, are not seen.
- **A configuration file the user edited stays, and xbps forgets it.** Checked
  with `tor`: `/etc/tor/torrc` stays under its own name, no package claims it,
  and nothing like Debian's "removed but configured" state remembers where it
  came from. An untouched file goes with the package.
- **The system user stays, and says so.** 61 packages leave one. xbps changes its
  description to `... - for uninstalled package tor` in `/etc/passwd`. It is
  the only trace found that names the removed package.
- **Downloaded packages stay in `/var/cache/xbps`** (`xbps-remove -OO` removes those that are no longer
  installed).

For a Void plugin, this means there is no list of removed packages to read, as
dpkg has. It could show with certainty only the marked users; a file in
`/etc` that no package owns has an unknown origin (safety rule 4).

## Two defects of the tool, found and corrected here

They also touch the earlier results of `survey_native.py`:

- **`~/.local` belonged to root in the test home**, so no app could create
  `~/.local/bin` or `~/.local/lib`. 999 Void packages had been measured
  before the correction and were all measured again: **one** changed because
  of it, `fooyin` (`~/.local/lib/fooyin`).
- **Chromium, Opera, Vivaldi and the apps that show web pages with WebKitGTK
  (Epiphany, Evolution, Devhelp...) stopped at once**, because their own sandbox
  cannot start in the container. It is now turned off for them. Before, their
  results missed places such as `~/.cache/chromium` or
  `~/.local/share/keyrings`. In the results of 2026-12-22, the end of the log
  shows the same stop for 17 Arch packages (`chromium`, `discord`,
  `epiphany`...), 3 Debian ones and 1 Fedora one: they were not measured again.

This second measure is also a check of the method: of the 999 packages,
**988 left exactly the same places** both times (shared ones aside, with the list
of shared places used before this survey). Of the 11 others,
8 come from these two defects, and 3 (Krita, JOSM, Merkuro) left one more
folder the second time.

The report now says "stopped (error N)" for an app that ended with an error.
The older tables say "yes" for some of them.

## Limits

- **145 of the 1296 apps (11 %) stopped with an error**, so their results may be
  incomplete; 38 of them still left something. Often the package lacks a part
  that it needs: at least nine stop on a missing Python module, such as
  `telnetlib`, which Python 3.14 no longer has.
- One start, no use, no graphics card, no real session: as in FINDINGS.md.
- The image is Void's own container, completed with what an installed Void has:
  a graphics driver, a font, locales and the usual text tools.
- Some big packages were damaged on one of Void's mirrors (`repo-default`, `TSC`
  and `0ad-data`): xbps refused them, and they came from `repo-fastly`.

## Running it again

    ./survey_native.py --distro void run gimp vlc --jobs 30 --skip-done \
        --preinstall data/void-common-packages.txt
    ./survey_native.py --distro void report

The candidates come from Void's own index of files (`xlocate`): the packages
that hold a file in `/usr/share/applications`. TeX packages need more than the
20 minutes given to one app (`TIMEOUT` in `survey.py`) when many run at once.
`data/void-common-packages.txt` lists the 393 packages that at least 5 % of
the candidates depend on.
