# Does an app leave the same places on Debian, Fedora and Arch?

Asked by Alexis on 2026-12-23: does a deb leave the same traces as an rpm or
an Arch package? The survey ([FINDINGS.md](FINDINGS.md)) had measured each
distribution on its own. Here the same apps are put side by side, one by one.

**Yes, for the home folder. The app writes there, not the package. What
changes the places is the version of the app, almost never the distribution.**
So one app definition serves all three, if it lists the places of the old and
the new versions.

## Results

1466 apps were measured on at least two of the three distributions, 773 of
them on all three. 543 leave nothing of their own anywhere. For 55 more, the
app stopped with an error on one side and the comparison proves nothing. For
the 868 others:

| | Apps | |
|---|---|---|
| Exactly the same places | 625 | 72 % |
| Different, and the versions differ | 217 | 25 % |
| Different, with the same version | 26 | 3 % |

The list of the apps that differ, with each place:
[tables/across-distros.md](tables/across-distros.md).

By number of distributions:


| On | Apps | Same places | Nothing left | Different versions | Same version, different places | Not known: it crashed on one side |
|---|---|---|---|---|---|---|
| debian + fedora + arch | 773 | 293 | 277 | 160 | 11 | 32 |
| debian + arch | 183 | 85 | 67 | 23 | 0 | 8 |
| debian + fedora | 397 | 199 | 148 | 26 | 12 | 12 |
| fedora + arch | 113 | 48 | 51 | 8 | 3 | 3 |

## What the differences are

**1. A new version moves its folder (41 apps have a place of their own on each
side).** Usually from a hidden folder of the home to the standard ones:

| App | Older version | Newer version |
|---|---|---|
| Thunderbird | `~/.thunderbird` (140 ESR, Debian) | `~/.config/thunderbird` (158 and 162) |
| Bluefish | `~/.bluefish` (2.2) | `~/.config/bluefish`, `~/.local/share/bluefish` (2.4) |
| ClamTk | `~/.clamtk` (6.07) | `~/.config/clamtk` (6.18) |
| Praat | `~/.praat-dir` (6.4) | `~/.config/praat` (7.0) |
| Workrave | `~/.workrave` (1.10) | `~/.config/workrave` and others (1.11.6) |
| Simutrans | `~/.simutrans` (124) | `~/.local/share/simutrans` (125) |
| QElectroTech | `~/.qet` (0.9) | `~/.config/QElectroTech` (0.100) |
| RSS Guard | `~/.config/RSS Guard 4` (4) | `~/.config/rssguard5` (5) |
| KeePassXC | `~/.cache/keepassxc` (2.7) | `~/.local/state/keepassxc` (2.8) |

A Debian user who upgrades will have both: a definition must list both.

**2. A new version writes one file more, or one less.** The biggest group is
KDE: 73 apps differ only by small files in `~/.local/state`, mostly
`<app>staterc` (the size of the window). Debian (mostly KDE 25.04) or
Fedora (26.04) writes one for 86 apps where Arch (26.12) does not. The cause was not looked
for; the file is harmless and still belongs in the definition.

**3. Same version, different places (26 apps).** These are the only
candidates for a real difference between distributions. Each was measured
twice. What the logs and the commands show:

- **The distribution changed the folder: 3 apps.** ConvertAll (`~/.convertall`
  on Debian, `~/.config/convertall` on Fedora), Marker (`marker` on Fedora,
  `com.github.fabiocolacio.marker` on Arch), and Freedoom, a set of game
  levels started with another game engine: dsda-doom on Debian, PrBoom on
  Fedora. That folder belongs to the engine, not to Freedoom.
- **Not the same program was started:** IcedTea-Web (its settings on Debian,
  its policy editor on Fedora and Arch).
- **One side did not get as far, or stopped:** the PyMOL, GNOME Photos and
  GSmartControl packages of Fedora end with an error.
- **For the others**, one side writes a file more (a high score, a log, a
  cache) or nothing at all. The reason is not known.

## For the app definitions

- Write one definition per app, not one per distribution.
- List every place seen on any of the three. A definition made from one
  distribution alone would miss places: 12.6 % of the
  places seen elsewhere from Debian, 7.6 % from Fedora, 16.7 % from Arch.
- The package names do differ (`firefox-esr`, `python3-spyder`,
  `wireshark-qt`): `packages` in the definition needs one name per
  distribution. [data/apps-across-distros.json](data/apps-across-distros.json)
  has them for these 1466 apps.

This is about the home folder. What stays in `/etc` and `/var` does depend on
the package format: see the seventh and eighth batches in FINDINGS.md.

## Method

- **Which packages are the same app?** Names are not enough (`gnome-notes` on
  Arch is `bijiben` elsewhere). Each package was linked to its source package
  with the index of its distribution, then to its project with
  [Repology](https://repology.org/), read on 2026-12-23. When a project has
  several apps, the command that was started tells them apart, then the
  package name. The home pages of the apps that differ were read to look for
  false matches: none, but four are forks or a changed upstream (Plug,
  Li-ri, Xpdf, Cantata).
- **Which places count?** The app's own: without the places shared by many
  apps (safety rule 8), from the lists of `survey_native.py` and
  `tests/test_app_definitions.py`.
- **Second measure.** 198 packages were measured again: those that differ at
  the same version, and those of the first batches that lacked a place and had
  not recorded how the app ended. 163 gave the same places; most of the 35
  others are Fedora packages of the first batches, which now left more. A place seen in either measure counts.

## Limits

- Versions come from the indexes of 2026-12-23; the first measures were made
  from 2026-12-05 on, so a version can be slightly newer than the one measured.
- One start of 90 seconds, without any use (see FINDINGS.md, Limits): "the same
  places" means the same places at first start.
- An app that stops with an error may have written part of its files first. If
  it stops everywhere in the same way, it counts as "same" or "nothing".

## Running it again

```sh
mkdir -p out
tar -xzf data/raw-results-2026-12-22.tar.gz -C out
tar -xzf data/raw-results-again-2026-12-23.tar.gz -C out
./compare.py            # the summary
./compare.py --table    # the list of apps
```
