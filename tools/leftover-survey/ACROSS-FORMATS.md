# Does an app leave the same places whatever its package format?

Asked by Alexis on 2026-12-23, first for deb, rpm and Arch, then for every
format, once the surveys of the night were done. Each survey had measured one
format on its own ([FINDINGS.md](FINDINGS.md) and the `FINDINGS-*.md` files).
Here the same apps are put side by side: 3588 apps with a window and 6053
command-line tools, each measured in at least two formats.

**Yes. At the same version, two packages of an app leave exactly the same
places in 92 % of the cases. What changes the places is the version of the app,
then, much less, the way it was packaged. One app definition serves every
format, if it lists the places of the old and the new versions.** Flatpak uses
the same names too, inside its own folder.

## Apps with a window

14 formats, Flatpak set apart (see below). Two packages of the same app, both
of which ran, at least one leaving something of its own:

| | Pairs of packages | Exactly the same places |
|---|---|---|
| Same version of the app | 7914 | **92 %** |
| Different versions | 16720 | **69 %** |

Counted by app: 1383 apps leave something and exist at one same version in two
formats or more. 1163 of them (84 %) leave the same places in all of these.

**No distribution stands out, except AerynOS.** Take the apps that at least
three formats have at the same version, when most of these agree. How often is
one format the exception?

| Format | Apps | It differs | | Format | Apps | It differs |
|---|---|---|---|---|---|---|
| Debian | 238 | 3 % | | Gentoo | 203 | 3 % |
| Fedora | 333 | 5 % | | Nix | 510 | 3 % |
| Arch | 424 | 2 % | | Guix | 158 | 3 % |
| AUR | 76 | 1 % | | Solus | 310 | 1 % |
| openSUSE | 438 | 4 % | | Slackware | 162 | 2 % |
| Alpine | 249 | 4 % | | AppImage | 63 | 10 % |
| Void | 393 | 2 % | | **AerynOS** | 103 | **26 %** |

AerynOS differs by one KDE file, see point 2 below.

The table of all pairs shows two families, and they are ages, not package
formats. The systems that follow new versions (Arch, openSUSE, Alpine, Void,
Gentoo, Nix, Solus) agree at 84 to 91 %. Slackware 15.0 (2022) is the furthest
from them. Debian, Fedora and Guix agree at 83 to 87 %, for the reason in point 2.
Each cell: pairs with exactly the same places, and how many pairs.

| | debian | fedora | arch | aur | opensuse | alpine | void | gentoo | nix | guix | solus | slackware | aerynos | appimage |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **debian** |  | 83 % (698) | 68 % (551) | 82 % (93) | 66 % (564) | 67 % (340) | 77 % (497) | 64 % (336) | 68 % (705) | 85 % (433) | 72 % (355) | 70 % (538) | 54 % (98) | 71 % (51) |
| **fedora** | 83 % (698) |  | 75 % (512) | 88 % (104) | 73 % (558) | 69 % (324) | 83 % (495) | 64 % (308) | 74 % (659) | 87 % (419) | 82 % (348) | 65 % (531) | 65 % (99) | 75 % (52) |
| **arch** | 68 % (551) | 75 % (512) |  | 91 % (57) | 91 % (446) | 91 % (300) | 88 % (431) | 87 % (264) | 89 % (585) | 69 % (373) | 91 % (329) | 59 % (404) | 68 % (106) | 85 % (48) |
| **aur** | 82 % (93) | 88 % (104) | 91 % (57) |  | 90 % (111) | 92 % (66) | 87 % (120) | 92 % (40) | 89 % (322) | 86 % (83) | 89 % (98) | 74 % (127) | 91 % (35) | 84 % (62) |
| **opensuse** | 66 % (564) | 73 % (558) | 91 % (446) | 90 % (111) |  | 88 % (281) | 87 % (415) | 84 % (253) | 86 % (568) | 69 % (363) | 90 % (309) | 60 % (426) | 67 % (97) | 77 % (57) |
| **alpine** | 67 % (340) | 69 % (324) | 91 % (300) | 92 % (66) | 88 % (281) |  | 90 % (279) | 90 % (177) | 89 % (346) | 69 % (254) | 89 % (206) | 55 % (260) | 62 % (82) | 89 % (28) |
| **void** | 77 % (497) | 83 % (495) | 88 % (431) | 87 % (120) | 87 % (415) | 90 % (279) |  | 87 % (225) | 85 % (548) | 78 % (363) | 87 % (339) | 71 % (412) | 64 % (90) | 82 % (49) |
| **gentoo** | 64 % (336) | 64 % (308) | 87 % (264) | 92 % (40) | 84 % (253) | 90 % (177) | 87 % (225) |  | 87 % (300) | 64 % (223) | 85 % (174) | 55 % (287) | 47 % (76) | 79 % (14) |
| **nix** | 68 % (705) | 74 % (659) | 89 % (585) | 89 % (322) | 86 % (568) | 89 % (346) | 85 % (548) | 87 % (300) |  | 73 % (483) | 87 % (401) | 65 % (576) | 66 % (120) | 81 % (162) |
| **guix** | 85 % (433) | 87 % (419) | 69 % (373) | 86 % (83) | 69 % (363) | 69 % (254) | 78 % (363) | 64 % (223) | 73 % (483) |  | 76 % (259) | 62 % (337) | 56 % (80) | 74 % (39) |
| **solus** | 72 % (355) | 82 % (348) | 91 % (329) | 89 % (98) | 90 % (309) | 89 % (206) | 87 % (339) | 85 % (174) | 87 % (401) | 76 % (259) |  | 69 % (306) | 73 % (106) | 87 % (39) |
| **slackware** | 70 % (538) | 65 % (531) | 59 % (404) | 74 % (127) | 60 % (426) | 55 % (260) | 71 % (412) | 55 % (287) | 65 % (576) | 62 % (337) | 69 % (306) |  | 32 % (85) | 66 % (67) |
| **aerynos** | 54 % (98) | 65 % (99) | 68 % (106) | 91 % (35) | 67 % (97) | 62 % (82) | 64 % (90) | 47 % (76) | 66 % (120) | 56 % (80) | 73 % (106) | 32 % (85) |  | 86 % (7) |
| **appimage** | 71 % (51) | 75 % (52) | 85 % (48) | 84 % (62) | 77 % (57) | 89 % (28) | 82 % (49) | 79 % (14) | 81 % (162) | 74 % (39) | 87 % (39) | 66 % (67) | 86 % (7) |  |

## Why places differ

**1. A new version moves its folder.** 52 apps use a folder right in the home at
one version, and the standard folders (`~/.config`, `~/.local`, `~/.cache`) at
another: Bluefish, ClamTk, Hugin, LibreWolf, Praat, QElectroTech, Simutrans,
Tor Browser, Workrave, XCA... Others change a name (`RSS Guard 4`, `rssguard5`) or a
kind of folder (KeePassXC: `~/.cache` in 2.7, `~/.local/state` in 2.8). Someone
who upgrades keeps both, so a definition lists both.

**2. The version of a library changes, not the app.** KDE apps write a small
file with the size of their window, `~/.local/state/<app>staterc`. 56 apps
differ only by files of `~/.local/state`, mostly this one. The first comparison
could not say why. With more systems, it follows the version of KDE's libraries
(KDE Frameworks):

| KDE Frameworks | Systems | KDE apps that write the file |
|---|---|---|
| 5.90 | Slackware | 0 of 101 |
| 6.13 to 6.30 | Debian, Guix, Fedora | 296 of 340 (87 %) |
| 6.32 and 6.33 | Arch, openSUSE, Alpine, Void, Gentoo, Nix, Solus | 175 of 730 (24 %) |
| 6.33 | AerynOS | 43 of 56 (77 %) |

This is a match between two lists, not a cause found in the code: KDE's release
notes do not mention it, and AerynOS does not fit. The file is harmless, and
belongs in the definition.

**3. Same version, other places: 220 apps.**

| What differs | Apps |
|---|---|
| Nothing at all in one format, something in another | 54 |
| Another place is used | 43 |
| One place more in one format | 42 |
| Only files of `~/.local/state` | 41 |
| Only caches | 40 |

The 43 are the real effect of packaging. The causes below are read from the
names, the packages were not opened:

- the packager chose another name: Marker (`marker`, or
  `com.github.fabiocolacio.marker` on Arch), ATLauncher and Brogue (capital
  letters), Neverball (`.neverball-dev` on openSUSE), Pingus, projectM and
  gtkam (`~/.config` on openSUSE, the home elsewhere);
- **Nix and Guix start some apps through a small script, and the app takes the
  name of the hidden file behind it**: `~/.cache/.setzer-wrapped`,
  `~/.local/share/.cambalache-real`, `~/.phd2-wrapped.1`. Seen for Setzer,
  Cambalache, Formiko, pyTrainer and PHD2. No other format has these names;
- the two packages do not start the same program (Quassel and its client).

For the 54, one start proves little: the app may not have got as far.

## Flatpak: the same names, inside its folder

A Flatpak keeps its data in `~/.var/app/<id>`, with `config`, `data` and `cache`
instead of `~/.config`, `~/.local/share` and `~/.cache`. Are the names inside the
same? 828 apps could be compared; 187 leave nothing on either side. For the
641 others:

| Names inside the sandbox | Apps | |
|---|---|---|
| The same as in at least one other format | 534 | 83 % |
| Some in common | 31 | 5 % |
| Others, or something in the sandbox only | 53 | 8 % |
| Nothing kept, when the other formats leave something | 23 | 4 % |

- 82 of these apps write only right in the home, outside the standard folders.
  For 17 of them, the Flatpak keeps nothing: what the app writes there is not
  saved, unless the Flatpak asks for it.
- Some apps move to the standard folders only in Flatpak, which announces them
  to the app: Armagetron Advanced, Chromium B.S.U., Linux Show Player.

plumeau finds `~/.var/app/<id>` without a definition. A definition can help to
*explain* what is inside, with the same names.

## Command-line tools

Most leave nothing: 4294 of 6053. For the 626 that do and can be compared, only
Debian, Fedora, Arch and the AUR were measured by the same script. Between
these four: 81 % the same places at the same version (220 pairs), 71 % at
different versions (499 pairs).

The other tools (Homebrew, cargo, go, npm, pipx) were started in more ways, some
inside a sample project, and so left more. Their lower figures below measure the
method, not the format. They are useful for another reason: they show what a
tool writes once it is really used.

| | debian | fedora | arch | aur | homebrew | cargo | go | npm | pipx |
|---|---|---|---|---|---|---|---|---|---|
| **debian** |  | 76 % (244) | 70 % (193) | 74 % (31) | 38 % (156) | 70 % (10) | 65 % (17) | 0 % (3) | 28 % (18) |
| **fedora** | 76 % (244) |  | 73 % (202) | 81 % (31) | 43 % (157) | 50 % (8) | 69 % (26) | 33 % (3) | 27 % (22) |
| **arch** | 70 % (193) | 73 % (202) |  | 89 % (18) | 53 % (177) | 69 % (32) | 54 % (68) | 17 % (6) | 32 % (25) |
| **aur** | 74 % (31) | 81 % (31) | 89 % (18) |  | 60 % (30) |  | 100 % (1) | 0 % (1) | 50 % (2) |
| **homebrew** | 38 % (156) | 43 % (157) | 53 % (177) | 60 % (30) |  | 55 % (20) | 46 % (46) | 36 % (14) | 16 % (25) |
| **cargo** | 70 % (10) | 50 % (8) | 69 % (32) |  | 55 % (20) |  |  |  | 100 % (1) |
| **go** | 65 % (17) | 69 % (26) | 54 % (68) | 100 % (1) | 46 % (46) |  |  |  |  |
| **npm** | 0 % (3) | 33 % (3) | 17 % (6) | 0 % (1) | 36 % (14) |  |  |  |  |
| **pipx** | 28 % (18) | 27 % (22) | 32 % (25) | 50 % (2) | 16 % (25) | 100 % (1) |  |  |  |

## Snaps

Not compared: `snap remove` deletes `~/snap/<name>`, and the surveys did not
record the names inside. See [FINDINGS-snap.md](FINDINGS-snap.md).

## For the app definitions

- **One definition per app, for all formats.** Package names do differ:
  [data/apps-across-formats.json](data/apps-across-formats.json) has them.
- **Read old and new versions, not many distributions.** For the apps measured
  in three formats or more, a definition made from Debian alone has 78 % of the
  places seen, from Arch alone 75 %, from Debian, Fedora and Arch 87 %. A
  fourth recent system (Nix) brings this to 89 %, an old one (Slackware) to 92 %.
- `./compare.py --places` gives, for each app, its places and the formats where
  each was seen: the start of a draft for its definition.
- **One folder, several apps.** 80 more places were added to the list that no
  definition may claim (safety rule 8, `tests/test_app_definitions.py`): saves of
  the games made with Godot, Unity or LÖVE, `~/.wine`, the folders of cargo, go,
  npm and pip, the settings of AI assistants that many tools edit...
- **Families** share a folder without it being everyone's: JetBrains (15 apps),
  ScummVM and its games (12), Neovim and its windows (12), CuboCore (17),
  Chrome's folder, where password managers and download managers also write (19).
  The rule of the specification covers them, if each app of the family has a
  definition: the place is offered only when all are gone.

## Method

- **Which packages are the same app?** Each package was linked to its source with
  the index of its distribution, then to its project with
  [Repology](https://repology.org/) (read on 2026-12-23: 139,000 projects). When a
  project has several apps, the command that was started tells them apart, then
  the name of the package. An AppImage or a Flatpak was linked by its home page
  or its GitHub address; failing that, and always for npm and pipx, by the same name
  *and* a version known to Repology.
- **Check of the links.** The 90 links with the most different names, of 267
  such ones, were read: all join packages of one project. A few join two
  programs of it (asusctl and ROG Control Center, Czkawka and Krokiet).
- **Versions** are those of the packages measured, not Repology's, wherever the
  survey or the index of the distribution gives them. This matters: with
  Repology's, Slackware and Guix looked different at the same version, when
  their packages were simply older.
- **Which places count?** The app's own: without those shared by many apps
  (safety rule 8).
- **Measured again.** 418 Debian and Fedora packages of the first survey did
  not say how the app ended, or had crashed. After a new measure, 96 %
  leave the same places. A place seen in either measure counts.
- An app that stopped with an error proves nothing about the places it lacks:
  this format is left out for this app. With fewer than two formats left
  (Flatpak not counted), the app is "not known": 688 apps with a window, 1133 tools.
  The first comparison counted 63 apps that stopped everywhere as "the same".

## Limits

- One start, nobody using the app: "the same places" means at first start.
- Most AppImages (4311 of 4760) and Flatpaks (1536 of 3465) could not be linked:
  no distribution has the app, or nothing proves it is the same.
- For a Flatpak, the survey kept the first 15 names of the folder, and did not
  look inside `.local/state`: the apps with a longer list, often the biggest, are
  left out, and `~/.local/state` is not compared.
- `~/.local/bin` and `~/.local/lib` are not compared: on 2026-12-22 the test user
  could not write there.
- This is about the home folder. What stays in `/etc` and `/var` does depend on
  the format: see the findings of each one.

## Running it again

```sh
mkdir -p out
for name in 2026-12-22 again-2026-12-23 {alpine,arch,debian,fedora,flatpak}-2026-12-23 \
            {gentoo,homebrew,lang,nix-guix,opensuse,small-distros,void}-2026-12-23; do
    tar -xf data/raw-results-$name.tar.* -C out
done
tar -xf data/appimage-raw-results-2026-12-23.tar.xz -C out
./compare.py            # the figures of this page
./compare.py --table    # tables/across-formats.md: the apps that differ
./compare.py --places   # every app and its places, as JSON
```
