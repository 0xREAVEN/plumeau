# What AppImages leave behind (2026-12-23)

Same measure as [FINDINGS.md](FINDINGS.md), for AppImages, with
`survey_appimage.py`. An AppImage is a single file that the user downloads,
runs and deletes. Nothing records that it was there, so no plugin can list
what was "uninstalled": this survey asks what is left, and whether anything
in it proves that an AppImage was there.

**4760 AppImages measured**, out of 4801 that could be downloaded from the
[AppImage catalogue](https://appimage.github.io/) (nearly all from GitHub
releases; 177 apps come from other sites). Per-app table:
[tables/appimage.md](tables/appimage.md).

## Main results

1. **Deleting the file removes nothing else.** 4109 of the 4760 apps (86 %)
   left a file or folder of their own, 460 only wrote in places shared with
   other apps, and 191 left nothing. Half of the apps that left something
   left about 2 MB or more, and 197 left more than 100 MB (AI models and game
   data downloaded at the first start; the largest, FireVoice, 7 GB).
2. **351 apps (7 %) leave something that starts the deleted file.** They
   install themselves in the user's desktop at the first start, without the
   user doing anything:

   | What still points to the deleted AppImage | Apps |
   |---|---|
   | A menu entry, `~/.local/share/applications/*.desktop` | 273 |
   | A program started with the session, `~/.config/autostart/*.desktop` | 96 |
   | A user service, `~/.config/systemd/user/*.service` | 6 |
   | An icon on the desktop, `~/Desktop/*.desktop` | 4 |

   (An app can be in several lines.) **This is the only trace that names the
   AppImage**: the `Exec=` line holds its full path. A menu entry whose
   program no longer exists is something plumeau could find without any app
   definition.
3. **Otherwise the folders are the usual ones**: `~/.config/<name>` (2997
   paths), `~/.local/share/<name>` (1851), `~/.cache/<name>` (760) and
   hidden folders at the top of the home (755).
4. **Most apps use the same folders as their package.** Matched by name,
   against the surveys of 2026-12-22:

   | Compared with | Apps in both | Exactly the same places | At least one in common |
   |---|---|---|---|
   | Debian | 70 | 45 (64 %) | 62 (89 %) |
   | Fedora | 75 | 52 (69 %) | 64 (85 %) |
   | Arch | 63 | 44 (70 %) | 54 (86 %) |

   So an app definition written for a package is worth trying on the AppImage.
   The differences seen are mostly newer versions (Audacity 4, FBReader 2,
   RSS Guard 5) and different apps with the same name (Emerald, Kitty).
5. **One place in five (18 %) has a name unrelated to the app**, close to the
   26 % measured on Debian. Guessing from the name would still be wrong too
   often.

## Things to be careful about

- **Files next to the AppImage.** 45 apps write in the folder that holds
  their file (`~/Applications/logs`, `data`, `mods`...). In real life that
  folder is often `~/Downloads`. Names like these say nothing about the app.
- **Copies of the AppImage.** 12 apps leave another `.AppImage`: moved to a
  new name or folder, or an update already downloaded in
  `~/.cache/<name>-updater/pending`.
- **Folders of other apps.** AI tools write in the folders of Claude Code
  (`~/.claude`, 46 apps), Codex (`~/.codex`, 19), OpenCode, Gemini and others;
  Android tools in `~/.android` (16); five apps create
  `~/.config/google-chrome` for a browser add-on. None of these is a
  leftover of the AppImage that wrote there.
- **Files of the user.** `~/.zshrc`, `~/.bash_profile`, `~/.gitconfig` and
  `~/.ssh` were created by a few apps (Yachiyo, nocx, GitHubDesktop, EmuDeck,
  Lanyard, NM). Never to be offered (safety rule 8).
- **Shared by unrelated apps**, not yet in `SHARED` of `survey_native.py`:
  `~/.config/glib-2.0` (49 apps), `~/.cache/JNA` (30),
  `~/.cache/AppImage-Cache` (29), `~/.fontconfig` (17), `~/.cache/Microsoft`
  (14), `~/.bun` (10), `~/.config/Electron` (9), `~/.config/fyne` and
  `~/.cache/fyne`, `~/.skiko`, `~/.config/anylinux-ca`, `~/.cache/ezdxf`,
  `~/.npm`, `~/.local/bin`. They are counted as the app's own above, so the
  86 % is slightly high.

## What it means for plumeau

- An AppImage plugin cannot say that a folder is `certain`: nothing records
  what was deleted (safety rule 4).
- It could report **menu, autostart and service entries whose program is
  gone**. Not `certain` either: the file may be on a disk that is not plugged
  in. It would cover 7 % of the apps.
- The folders themselves need app definitions, the same as for packages.

## How it was measured

Each AppImage was placed in `~/Applications` of a fresh Debian 13 container,
launched on a virtual screen for 90 seconds without any user action, asked to
quit, then deleted. The home was compared before and after.

GitHub's releases could not be downloaded from the usual machine, so the
survey ran in GitHub Actions, on 20 machines (12 apps at a time each), from a
temporary workflow. To run it again on one machine:

```sh
export GITHUB_TOKEN=...   # reads public releases, 10 minutes
./survey_appimage.py list data/appimage-other-sites.json
./survey_appimage.py run --jobs 12 --skip-done    # about 15 hours
./survey_appimage.py report > tables/appimage.md
```

**Checked by measuring 397 of them twice**: 383 (96 %) gave exactly the same
places.

## Limits

- **`~/.local/bin` is undercounted.** Until 2026-12-23 the test home had a
  `~/.local` that belonged to root, so no app could create anything directly
  in it. Fixed in `survey_native.py` and `survey.py`; of the 397 apps measured
  again after the fix, 5 (1.3 %) then wrote in `~/.local/bin`. The other
  AppImages were not measured again, so about 50 more probably do. The
  Debian, Fedora, Arch and Flatpak results of 2026-12-22 have the same
  defect, and for Flatpak it also covered `~/.local/share`.
- 205 apps stopped on an error, some for a library that the container or
  Debian 13 does not have: they may have written less than they would. 41 could not be measured
  (30 downloads failed, 11 files were not usable AppImages).
- The AppImages were unpacked, not mounted. An app that names its folder after
  its own program may use another name when mounted: 12 left a folder called
  `AppRun` or `AppRun.wrapped`.
- No user action: accounts, documents and settings would add files. An app
  that asks before installing itself in the menu did not do it here.
- No integration tool (AppImageLauncher, Gear Lever, `appimaged`) was
  installed. They add menu entries of their own.
- Chromium-based apps ran with `--no-sandbox`, which a container needs.
- The catalogue holds many small and recent projects, some with a handful of
  users: these are shares of apps, not of installations. About 6200 more
  GitHub projects are listed by [AM](https://github.com/ivan-hc/AM) and were
  not measured.

## Data

- `data/appimage-raw-results-2026-12-23.tar.xz`: `results-appimage/` (one JSON
  file per app; `points_to_the_appimage` lists the files of point 2),
  `failures-appimage/` (why 41 failed) and `appimages.json` (addresses).
- `data/appimage-other-sites.json`: the apps hosted elsewhere than GitHub, input
  of `list`. The links were collected from the pages that AM's catalogue names.
