# What apps leave with Nix and Guix (2026-12-23)

The same measure as in [FINDINGS.md](FINDINGS.md), for the packages of Nix
(nixpkgs 26.11, the stable channel) and Guix (revision of 2026-08-23): start
the app for 90 seconds on a virtual screen, then list what is new in the home.
Both package managers also work on Debian, Fedora and Bazzite, next to the
system's own.

| | Candidates | Measured | No visible menu entry | Failed |
|---|---|---|---|---|
| Nix | 3584 | 3379 | 204 | 1 |
| Guix | 1105 | 988 | 116 | 1 |

Every result: [`tables/nix.md`](tables/nix.md) and
[`tables/guix.md`](tables/guix.md). Raw results:
`data/raw-results-nix-guix-2026-12-23.tar.gz`.

## What it shows

1. **Removing a package does not remove the program.** Nix and Guix keep every
   earlier state of the user's packages (a "generation"), to be able to go
   back. Tried with one app (Mousepad) and the real commands:

   | After | Nix (`nix profile` and `nix-env`) | Guix |
   |---|---|---|
   | removing the package | the whole program is still on the disk | the same |
   | the ordinary clean-up (`nix-collect-garbage`, `guix gc`) | still there | still there |
   | deleting the old generations, then cleaning up | gone | gone |

   So on these systems the biggest leftover is not in the home. AerynOS does the
   same (see [FINDINGS-small-distros.md](FINDINGS-small-distros.md)).
2. **The home is never cleaned, like elsewhere.** 2232 of the 3379 Nix packages
   (66 %) and 646 of the 988 Guix packages (65 %) leave something of their own
   there. 221 (7 %) and 56 (6 %) leave nothing at all; the others only write in
   shared places. Half of the Nix packages leave more than 2 MB, shared caches
   included.
3. **A definition written for another distribution works here.** For packages
   with the same name that ran until the end and left something of their own
   in both:

   | | In both | Exactly the same places | At least one in common |
   |---|---|---|---|
   | Nix and Debian | 557 | 424 (76 %) | 533 (96 %) |
   | Nix and Fedora | 504 | 413 (82 %) | 494 (98 %) |
   | Nix and Arch | 502 | 455 (91 %) | 492 (98 %) |
   | Guix and Debian | 386 | 338 (88 %) | 376 (97 %) |
   | Guix and Fedora | 359 | 303 (84 %) | 352 (98 %) |
   | Guix and Arch | 302 | 227 (75 %) | 291 (96 %) |
   | Guix and Nix | 416 | 331 (80 %) | 404 (97 %) |

   The pairs with nothing in common that were looked at are mostly versions
   that moved their folder: `~/.config/ardour9` and `~/.config/ardour8`,
   `~/.config/praat` and `~/.praat-dir`.
4. **A name does not tell whose folder it is**, here either: 708 of the 3744
   places left by Nix packages (19 %) and 144 of 1050 with Guix (14 %) have a
   name that looks unrelated to the package.
5. **`~/.config/glib-2.0` is shared.** 140 Guix apps (14 %) and 57 Nix apps
   create it, against none of the Debian, Fedora and Arch packages measured the
   day before. GLib keeps the settings of all GTK apps there when an app does
   not find dconf. It must never be proposed. Alpine and Void show the same.
6. **Visible folders.** 119 Nix packages (4 %) and 16 Guix packages leave
   something outside the hidden folders, such as `~/Bitwig Studio`, `~/Arduino`
   or `~/Documents/Audacity4`. They can hold the user's work.
7. **Different apps can share a folder because they are built on the same
   engine**: `~/.local/share/godot` (17 Nix packages), `~/.config/scummvm` (11),
   `~/.config/Electron` (11, apps that did not set their own name). None of
   them says which app was installed.

## What it means for plumeau

A Nix or Guix plugin would find something the others do not: the programs kept
only by old generations. They belong to no installed package, so this is
certain, but deleting a generation also deletes the possibility to go back. This
is for a later phase and for the maintainer to decide. For the home folder, the
app definitions need nothing special for Nix or Guix.

## Method

- **Finding the apps.** Nix: the lists of files that its cache publishes, for
  the 25 314 packages at the top level of nixpkgs and in the desktop sets (KDE,
  Pantheon, LXQt...). Guix publishes no such lists: the archives of the 2907
  packages that use a graphical library were read instead.
- **Installing.** A package lives in one read-only folder of the "store" and
  puts nothing elsewhere, so the container of each app sees the host's store
  read only instead of installing. In the home, the package managers themselves
  only leave their own `~/.nix-profile`, `~/.nix-defexpr`, `~/.cache/nix` and
  `~/.guix-profile`, whatever the app (seen in the removal test of point 1).
- **Apps that the Nix cache does not serve** (Chrome, VS Code, Steam, Discord,
  Spotify...), because their licence forbids it: those that their authors ship
  already compiled were built on the spot (256 of the 3379). The others would
  have to be compiled one by one.
- **Checks.** 1147 Nix packages were measured twice: 1140 (99 %) left the same
  places. For Guix, 387 of 389 that ran until the end twice.

## Limits

- One start of 90 seconds, no use, no graphics card, no Wayland, no system
  services (like the other batches).
- **328 Nix and 140 Guix packages stopped with an error**; 247 and 85 of them
  left nothing of their own. Their result may be incomplete. The usual reasons:
  no hardware or service to talk to, Wayland only, a package that needs another
  one next to it. For Guix, some libraries that a full installation makes
  available may also be missing here.
- Only the home was measured. NixOS and Guix System services also keep
  data in `/var/lib` after they are turned off: not measured.
- Apps without a menu entry were left out. About 920 Nix packages that the cache
  does not serve were not measured either, whether they have a window or not:
  172 failed to build here and the others were not tried.
- The removal test of point 1 was made on a single app.

## Running it again

Needs Docker, and Nix or Guix on a machine where nothing else depends on them:
the store is emptied when the disk is nearly full. `NIXPKGS` is an unpacked
nixpkgs.

    ./survey_nix_apps.py nix NIXPKGS       # list the apps (about 5 minutes)
    ./survey_nix.py run --jobs 30 --skip-done --mesa "$(nix-build NIXPKGS -A mesa)"
    ./survey_nix_apps.py guix
    ./survey_nix.py --store guix run --jobs 30 --skip-done
    ./survey_nix.py report

For an app that the cache does not serve, build it first and add it to
`data/nix-apps.json`: `NIXPKGS_ALLOW_UNFREE=1 nix-build NIXPKGS -A google-chrome`.
Measured on 4 processors and 16 GB: about 17 apps a minute.
