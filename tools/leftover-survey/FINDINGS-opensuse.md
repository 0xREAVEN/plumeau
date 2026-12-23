# What apps leave behind on openSUSE

The same measure as in [FINDINGS.md](FINDINGS.md) (eighth batch), on
**openSUSE Tumbleweed**, snapshot 20261221, the night of 2026-12-23. openSUSE
uses rpm packages like Fedora, but installs them with zypper.

Every package of the two main repositories (oss and non-oss) with a menu entry
was a candidate. Each one was installed with its recommended packages, started
once for 90 seconds on a virtual screen, asked to quit, then removed with
`zypper remove --clean-deps`.

| Candidates | Measured | Not measured |
|---|---|---|
| 1904 | 1681 | 218 have no visible menu entry, 5 cannot be installed from this snapshot (a dependency is missing): `cinnamon`, `deluge`, `devilutionx`, `devilutionx-32bit`, `FocusTimer` |

- Table, one line per package: [tables/opensuse.md](tables/opensuse.md)
- Raw results, one JSON file per package:
  `data/raw-results-opensuse-2026-12-23.tar.gz`, same format as described in
  [data/README.md](data/README.md)
- Second measure of 160 packages (see "Can the fast method be trusted?"): the
  folder `check-opensuse/` of the same archive
- `data/opensuse-common-packages.txt`: the libraries installed beforehand

## Main results

1. **The same share as elsewhere.** 887 packages of 1681 (53 %) left something
   of their own in the home, 580 (35 %) only touched shared places, 214 (13 %)
   left nothing. Debian: 53 %, Fedora: 54 %, Arch: 55 %.
2. **The same places as elsewhere.** For the packages with the same name that
   left something of their own on both sides:

   | openSUSE and | In both | Exactly the same places | Some in common | None |
   |---|---|---|---|---|
   | Fedora | 461 | 379 (82 %) | 75 | 7 |
   | Debian 13 | 481 | 341 (71 %) | 112 | 28 |
   | Arch | 422 | 382 (91 %) | 34 | 6 |

   openSUSE Tumbleweed is closest to Arch, which also always ships the latest
   versions. The differences seen are mostly newer or older versions
   (`~/.pingus`, then `~/.config/pingus`). So app definitions written for the
   other distributions serve openSUSE too, provided they list old and new
   places.
3. **Outside the standard folders:** for 151 of the 887 packages (17 %),
   everything they leave is outside `~/.config`, `~/.local/share`, `~/.cache`
   and `~/.local/state`. Fedora: 27 %, Arch: 11 %. 33 packages put
   something visible in the home (`~/Calibre Library`, `~/grassdata`,
   `~/GOG Games`).
4. **Names do not tell.** 22 % of these places have a name unrelated to the
   package. (Computed again with one script for all: 22 % on Fedora and Debian,
   21 % on Arch. FINDINGS.md gives 23 to 26 % with a slightly different
   comparison of names.)
5. **New apps:** 502 of the 1681 package names were not in the Debian, Fedora
   or Arch results, and 221 of them left something of their own. A part are
   the same apps under another name (`MozillaFirefox`), so this is not a count
   of new apps.

## What is special to openSUSE

**Settings files that no package owns, in `/etc/sysconfig`.** This is the main
difference with Fedora. Many openSUSE packages do not ship their
`/etc/sysconfig/<name>` file: they ship a template in
`/usr/share/fillup-templates/`, and a script run at install time (`fillup`)
creates the real file from it. rpm therefore does not know that file, and does
not remove it. Checked by hand with `avahi` and `samba`: `rpm -qf` says "not
owned by any package" while the package is still installed, and the file is
still there after its removal.

- 214 packages of the main repository ship such a template.
- 225 of the 1681 packages measured (13 %) left at least one file in
  `/etc/sysconfig`, their dependencies included: 40 different files. The most
  frequent: `yast2` (61), `avahi` (53), `storage` (33), `fonts-config` (25).

**System folders in general.** 431 packages (26 %) left something new in
`/etc`, `/var`, `/opt`, `/srv` or `/usr/local`, against 14 % on Fedora, 5 % on
Arch and 51 % on Debian. Besides `/etc/sysconfig`: records of alternative
libraries in `/var/lib/alternatives`, systemd links, empty or nearly empty
folders. 150 packages (9 %) left a system user (`avahi`, `wsdd`, `dnsmasq`...).

**Default settings in `/usr/etc`.** 217 packages of the main repository ship
default settings in `/usr/etc` (`/usr/etc/chrony.conf`). The user who wants
to change them creates a file in `/etc`, which rpm does not know either.

## Does plumeau's rpm plugin work here?

Yes, as it is. Tried in a container with chrony, nginx and squid, after
changing some of their configuration files:

| Before `zypper remove` | After | plumeau |
|---|---|---|
| Configuration file changed by the user | kept as `<file>.rpmsave` | reported, origin unknown, `uncertain` |
| `<file>.rpmnew` left by an update | kept | reported, origin unknown, `uncertain` |
| File added by the user (`/etc/nginx/conf.d/mysite.conf`) | kept | not reported |
| `/etc/sysconfig/<name>` made by `fillup` | kept | not reported |

It is the same behaviour as on Fedora ([docs/rpm.md](../../docs/rpm.md)). The
last line is a gap that only openSUSE has. Once the package is gone, its
template is gone too, and nothing tells where the file came from: such a file
could only be reported with an unknown origin, never pre-selected.

## Notes for app definitions

- **Firefox and Thunderbird share `~/.config/mozilla`.** Thunderbird writes
  crash reports in it, its mail stays in `~/.thunderbird`. It also creates an
  empty visible folder, `~/thunderbird`, as on Debian.
- **Opera creates `~/.config/google-chrome`**, another example of an app that
  creates another app's folder.
- **Families:** `~/.config/libreoffice` (7 packages), `~/.config/blender`
  (5 versions side by side), `~/.idlerc` (11 packages of Python's editor
  IDLE), `~/.parallelrealities` (4 games), `~/.nbems` (3), `~/.config/rncbc.org`
  (3), `~/.local/share/inter-doom` (3).
- **Candidates for the shared list** (safety rule 8), not added here because
  the other formats measured the same night should be compared first:
  `~/.npm` (npm's cache, created by the Jupyter packages) and `~/.idlerc`.

## Can the fast method be trusted?

45 packages ran at once, with about 820 common libraries installed beforehand. 160
packages drawn at random, 50 of them among those that had stopped with an
error, were measured again without these libraries: 158 left exactly the same
places of their own. For the two others (`pinta`, `fritzing`) the fast run found
one place more. No place was missed.

## Limits

- One start, 90 seconds, nobody using the app. In this cloud container, plain
  HTTP worked but HTTPS did not (the proxy's certificate was not trusted), so
  apps that download something at their first start could not.
- 268 packages (16 %) stopped with an error; their results may be incomplete.
  About 65 need the administrator password or a desktop's password window,
  among them nearly all the YaST modules (53): **YaST was not really measured**.
  Others need Wayland, hardware, or a module that their package does
  not ask for.
- Chromium, Opera, Heroic and WinBoat stopped at once (exit code 133: their
  sandbox cannot start in a container) and were measured again with
  `--no-sandbox`. `vnote` ends with the same code, with or without this option,
  for a reason not found.
- Only Tumbleweed was measured, not Leap (the stable version), nor the
  community repositories (Packman, OBS).
- The numbers on system folders miss what comes from the common libraries,
  installed from the start.
- A test user made by openSUSE already has `~/.local/bin`, so an app that only
  creates this folder would not show; a file put in it would.

## Running it again

    ./survey_native.py --distro opensuse run gimp vlc --jobs 30 --skip-done \
        --preinstall data/opensuse-common-packages.txt
    ./survey_native.py --distro opensuse report

This uses the current Tumbleweed, not the snapshot of this survey, which stays
for some weeks at
`https://download.opensuse.org/history/20261221/tumbleweed/repo/`. The night's
run went through a small local mirror of that snapshot. LaTeX editors need more
than the script's 20 minutes (`TIMEOUT` in `survey.py`): installing LaTeX takes
about 15 minutes by itself.
