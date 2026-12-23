# What the other Flatpaks leave (2026-12-23)

Follows the seventh batch of [FINDINGS.md](FINDINGS.md), same method: install,
one start of 90 seconds on a virtual screen, nobody using the app, uninstall,
compare the home folder. Tables: [flatpak-2026-12-23.md](tables/flatpak-2026-12-23.md).

Nearly all of Flathub's current apps had been measured. This batch takes what
was left: the apps Flathub has **retired** (end of life, but still on many
computers) and the apps of **seven other Flatpak sources**.

| Source | New app ids | Measured | Same app as on Flathub, measured again |
|---|---|---|---|
| Flathub | 756 (733 retired) | 737 | |
| elementary AppCenter | 107 | 107 | 55 |
| Fedora | 95 | 95 | 470 |
| GNOME nightly builds | 79 | 79 | 27 |
| COSMIC (Pop!_OS) | 79 | 18 | |
| KDE nightly builds | 42 | 42 | 152 |
| Flathub beta | 11 | 10 | 187 |
| PureOS | 0 | 0 | 271 |
| **Total** | **1169** | **1088** | **1162** |

A new id is not always a new app: 201 of the 1088 are the old name of an app
that Flathub has renamed, and most GNOME nightly builds are the development
version of a known app. With the earlier batches, 4543 Flatpak ids are
measured, and 5705 id and source pairs.

## An error in the earlier Flatpak results, now corrected

In the survey's Docker image, `~/.local/share` belonged to root. An app
allowed to write in the home could therefore create nothing there, nor in
`~/.local/bin`. No Flatpak of the earlier batches could show such a
leftover. The AppImage survey, run the same night, found the fault.

- Only apps with a permission on these places are concerned: 874 of the 3455
  earlier results. All 874 were measured again.
- 64 of them do write in `~/.local/share`, `~/.local/bin` or `~/.local/lib`:
  menu entries (26), icons (12), fonts (6), but also places of their own,
  such as `~/.local/share/Lychee` (89 MB), `~/.local/bin` with Unity Hub
  (31 MB) and `~/.local/share/rosegarden` (3 MB).
- For the 3455 earlier apps, those with something outside `~/.var/app` go
  from 323 (9 %) to 371 (11 %), and those where the app itself wrote it from
  276 to 294. The older numbers in `FINDINGS.md` and the older tables were
  left as published: the rows measured again are in this batch's table.
- The same evening's first results of this batch had the fault too. They were
  thrown away and measured again.

## Findings

1. **Retired apps behave like the others.** Of the 1088 new ids, 113 (10 %)
   leave something outside `~/.var/app`, 93 of them written by the app
   itself, 63 in a place of its own. All the data of the rest is in
   `~/.var/app/<id>`, which plumeau's Flatpak plugin finds.
2. **Who builds the app does not matter.** 1149 apps were measured both on
   Flathub and from another source: 1132 (98.5 %) leave the same places of
   their own outside `~/.var/app` (most often none). A definition written for
   the Flathub app holds for Fedora's, elementary's or PureOS's. The 17
   others differ by their permissions or by the version: Fedora's KeePassXC
   writes `~/.config/keepassxc` in the home and Flathub's does not; the same
   goes for Remmina, and for PureOS's DBeaver (`~/.eclipse`).
3. **Two sources, one folder.** The same id from two sources shares
   `~/.var/app/<id>`. The plugin asks Flatpak for the installed ids whatever
   their source, so this is already right.
4. **One folder name, unrelated apps.** `~/.rdm` belongs to two
   Redis clients (RESP and RDM) and to Devolutions Remote Desktop Manager,
   which has nothing to do with them. `~/.eclipse` is written by
   STM32CubeIDE, 4diac, the TLA+ Toolbox, DBeaver and Portfolio Performance. Again, a name is not a proof (safety rule 4).
5. **More of the user's own things**, never to be offered: synced folders
   (`~/Nutstore Files`, `~/vGrive`, `~/SparkleShare`, `~/MEGA`), tax returns
   (`~/ProgramasRFB`), a password store or settings opened by the app
   (`~/.ssh`, `~/.gnupg`, `~/.gitconfig`, `~/.kube`).
6. **A renamed app is not an uninstalled app.** 189 apps of Flathub are
   retired in favour of another id. `flatpak update` then installs the new
   id and removes the old one, but the data stays in `~/.var/app/<old id>`
   until the new app is started for the first time; only then does Flatpak
   move it. In between, plumeau reported the data of an installed app as
   a certain leftover. Reproduced with `app.devsuite.Manuals`, now
   `org.gnome.Manuals`. The new app's `deploy` file holds the old id under
   `previous-ids`; the Flatpak plugin now reads it (pull request #47).

## Not measured

- 61 COSMIC apps: a file they share, on Pop!_OS's server, does not match its
  checksum, so Flatpak refuses to install them.
- 20 apps whose installer downloads a file that is gone (Skype, Teams, Authy,
  BlueJeans...) or that did not install for another reason.
- 9 of the 1171 repeats: Fedora's and PureOS's development tools need more
  disk than the machine had, or did not finish installing.
- Endless OS's source, refused by the network of the test machine.
- The hundreds of small Flatpak sources that people publish for one app.
  Anyone can publish one, and the survey starts what it downloads.

## Limits

- 97 of the 1088 new apps (9 %) and 49 of the 1162 repeats stopped with an
  error, so their leftovers may be incomplete. 17 of the 18 COSMIC ones did:
  they are panel applets that need a Wayland desktop.
- 23 of these results are old apps that cannot start any more with today's Flatpak ("invalid
  merge-dirs").
- 214 of the new apps wrote nothing at all, not even in their own folder.
  Many small apps write only once used.

## Running it again

```sh
./survey.py run org.gimp.GIMP fedora:org.gnome.Maps \
    gnome-nightly:org.gnome.Maps.Devel//master \
    kde-ark-nightly:org.kde.ark//master
./survey.py report --folder results-flatpak-other
```

Sources are listed in `REMOTES` in `survey.py`. For more than about 20 apps
at once, raise `fs.inotify.max_user_instances` (128 by default) or apps
fail with "Too many open files". Old runtimes weigh 1 to 3 GB each: run the
apps that need one a few at a time.
