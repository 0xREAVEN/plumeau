# What apps leave in the home folder after uninstall

Survey of 2026-12-03 to 2026-12-05: 23 popular apps, each measured twice,
once as a **Flatpak** (`survey.py`) and once as a **system package**
(`survey_native.py`, pacman in an Arch Linux container). Each app was
installed, launched once on a virtual screen for 90 seconds without any user
action, asked to quit (SIGTERM, as when closing its window), then removed
(`flatpak uninstall` or `pacman -Rns`). Only what was **observed** in the
home folder afterwards counts. What a Flatpak only **declares** it may write
is listed apart.

> **Measured on Arch Linux packages, not Debian.** plumeau targets Debian 13
> and Bazzite; Debian paths are expected to match in most cases but were not
> checked (see [Limits](#limits)).

Apps were picked from the most installed Arch packages on
[pkgstats](https://pkgstats.archlinux.de/) (share of Arch machines in
brackets), keeping end-user apps that also exist on Flathub.

## Main results

1. **System packages leave everything in the home folder.** Removing a package
   never touches the home, so every app that ran left its folders behind: 23
   of 23, from a few bytes (Wireshark) to 482 MB (Lutris) and 462 MB
   (Discord). This is plumeau's main target for phase 3.
2. **Flatpaks almost always stay in `~/.var/app/<id>`**, which plumeau's
   Flatpak plugin already finds. Only 2 of 23 also write outside: VS Code
   (`~/.vscode`, `~/.vscode-shared`, `~/.copilot`) and GIMP
   (`~/.config/GIMP`).
3. **The same app does not use the same folders in both forms.** GIMP uses
   `~/.config/GIMP` in both, but Firefox uses `~/.config/mozilla` as a package
   and `~/.var/app/org.mozilla.firefox/.mozilla` as a Flatpak, and VS Code is
   `~/.vscode` (Microsoft build, Flatpak) but `~/.vscode-oss` and
   `~/.config/Code - OSS` (open-source build, Arch package `code`). An app
   definition must list paths per packaging.
4. **Folder names often differ from the package name**: `firefox` writes
   `mozilla`, `telegram-desktop` writes `TelegramDesktop`, `code` writes
   `Code - OSS` and `.vscode-oss`, VS Code also writes `.copilot`. Guessing
   the owner of a folder from its name would be wrong too often; this is why
   the definitions are needed, and why unknown folders stay `uncertain`.
5. **Many apps write into shared places** that are never one app's leftover:
   `~/.config/dconf` (settings of all GNOME apps, Meld), `~/.config/gtk-3.0`,
   `~/.config/mimeapps.list` (Telegram), `~/.local/share/pki` (certificates
   of Chromium-based apps: Signal, VS Code), `~/.cache/mesa_shader_cache`,
   `~/.cache/fontconfig`. As Flatpaks, Thunderbird declares `~/.gnupg` and
   Inkscape `~/.config/gtk-3.0`. All of these belong in plumeau's exclusion
   list (security rule 8).
6. **Declared Flatpak permissions are not enough.** 16 Flatpaks of 23 may
   write to the whole home (`host` or `home`), so their metadata names no
   path. VS Code's folders were only found by running it.

## Side by side

Caution follows plumeau's model: `high` when the folder holds something the
user would lose (profiles, mail, messages, own presets). It was suggested by
hand from the folder contents and is to be reviewed. Shared places (point 5)
are left out of this table.

| App | Arch package | As a system package: left in the home | As a Flatpak: left outside `~/.var/app` | `~/.var/app/<id>` | Suggested caution |
|---|---|---|---|---|---|
| Firefox (`org.mozilla.firefox`) | firefox (70 %) | `~/.config/mozilla` (51 MB)<br>`~/.cache/mozilla` (53 MB) | none | 149 MB | high: browser profile; cache normal |
| VLC (`org.videolan.VLC`) | vlc (52 %) | `~/.config/vlc`<br>`~/.local/share/vlc` | none | 70 KB | normal |
| GIMP (`org.gimp.GIMP`) | gimp (50 %) | `~/.config/GIMP` (294 KB)<br>`~/.cache/gimp`, `~/.cache/babl`, `~/.cache/gegl-0.4`<br>`~/.local/share/gegl-0.4` | `~/.config/GIMP` (306 KB) | 53 KB | high for `~/.config/GIMP` (brushes, presets); caches normal |
| LibreOffice (`org.libreoffice.LibreOffice`) | libreoffice-fresh (47 %) | `~/.config/libreoffice` (182 KB) | none | 465 KB | normal (high once templates or autocorrect are customised) |
| Chromium (`org.chromium.Chromium`) | chromium (40 %) | `~/.config/chromium` (4 MB) | none | 139 MB | high: browser profile |
| Okular (`org.kde.okular`) | okular (37 %) | `~/.config/okularpartrc`, `~/.config/okularrc`<br>`~/.local/state/okularstaterc` | none | 306 KB | normal |
| Kate (`org.kde.kate`) | kate (36 %) | `~/.config/kate`, `katerc`, `katevirc`, `kate-externaltoolspluginrc`<br>`~/.local/share/kate`<br>`~/.local/state/katestaterc`, `UserFeedback.org.kde.kate` | none | 314 KB | normal (high for `~/.local/share/kate`: sessions) |
| OBS Studio (`com.obsproject.Studio`) | obs-studio (34 %) | `~/.config/obs-studio` (151 KB) | none | 2 MB | high: scenes and profiles |
| Inkscape (`org.inkscape.Inkscape`) | inkscape (32 %) | `~/.config/inkscape` (20 KB) | none | 68 KB | normal |
| Thunderbird (`org.mozilla.thunderbird`) | thunderbird (31 %) | `~/.config/thunderbird` (20 MB)<br>`~/.config/.thunderbird` (empty)<br>`~/.cache/thunderbird` | none | 30 MB | high: mail profile |
| Discord (`com.discordapp.Discord`) | discord (31 %) | `~/.config/discord` (462 MB, mostly the downloaded app update) | none | 17 MB | normal |
| qBittorrent (`org.qbittorrent.qBittorrent`) | qbittorrent (28 %) | `~/.config/qBittorrent`<br>`~/.local/share/qBittorrent`<br>`~/.cache/qBittorrent` | none | 78 KB | normal (high once torrents are added: resume data) |
| Meld (`org.gnome.meld`) | meld (27 %) | `~/.local/share/meld` (settings go to shared dconf) | none | 46 KB | normal |
| Kdenlive (`org.kde.kdenlive`) | kdenlive (26 %) | `~/.config/kdenliverc`<br>`~/.cache/kdenlive`, `~/.cache/audioCache.kcache`<br>`~/.local/share/kdenlive` (first run only) | none | 4 MB | normal |
| Wireshark (`org.wireshark.Wireshark`) | wireshark-qt (25 %) | `~/.config/wireshark` | none | 306 KB | normal |
| KeePassXC (`org.keepassxc.KeePassXC`) | keepassxc (25 %) | `~/.config/keepassxc`<br>`~/.local/state/keepassxc` | none | 305 KB | normal: settings only, databases live in user folders |
| Lutris (`net.lutris.Lutris`) | lutris (23 %) | `~/.local/share/lutris` (482 MB)<br>`~/.cache/lutris` | none (declares `~/Games`, `~/.local/share/umu`) | 483 MB | high once games are installed (prefixes, saves) |
| Krita (`org.kde.krita`) | krita (22 %) | `~/.local/share/krita` (55 MB), `krita.log`, `krita-sysinfo.log`<br>`~/.config/kritarc`, `kritadisplayrc` | none | 84 MB | high for `~/.local/share/krita` (user resources) |
| Telegram (`org.telegram.desktop`) | telegram-desktop (21 %) | `~/.local/share/TelegramDesktop` (15 MB)<br>`~/.cache/TelegramDesktop` | none | 17 MB | high: session and downloaded media |
| Signal (`org.signal.Signal`) | signal-desktop (20 %) | `~/.config/Signal` (4 MB) | none | 43 KB (did not fully start) | high: message history |
| VS Code (`com.visualstudio.code`) | code (Arch, open-source build); visual-studio-code-bin (AUR, 19 %) for the Flatpak's Microsoft build | `~/.config/Code - OSS` (17 MB)<br>`~/.vscode-oss`, `~/.vscode-oss-shared`<br>`~/.copilot`, `~/.cache/Microsoft` | `~/.vscode`, `~/.vscode-shared`, `~/.copilot` | 23 MB | high for the settings folder (`Code - OSS`, or `config/Code` in the Flatpak); the rest normal |
| Blender (`org.blender.Blender`) | blender (19 %) | `~/.config/blender` (empty until settings are saved)<br>`~/.cache/blender` | none | 4 MB | normal (high once add-ons or startup files exist) |
| EasyEffects (`com.github.wwmm.easyeffects`) | easyeffects (19 %) | `~/.config/easyeffects` | none | 79 KB | normal (high once presets are made) |

The scripts write their raw results (one JSON file per app, with a sample
of the files) to `out/results/` (Flatpak) and `out/results-native/` (system
packages), which are not kept in the repository; `survey.py report` and
`survey_native.py report` rebuild the observed columns from them.

## Limits

- **One launch, no use.** No login, no file opened, no extension or game
  installed. Folders that come with real use (Lutris' `~/Games`, VS Code
  extensions) are missing or only "declared".
- **Arch packages, not Debian.** Debian builds are usually the same upstream
  code and use the same folders, but this was not measured. VS Code differs:
  the Arch package `code` is the open-source build (`.vscode-oss`), Microsoft's
  `.deb` is expected to use `~/.vscode` like the Flatpak.
- **No graphics card.** Apps run on Xvfb. The Signal Flatpak never got past
  its first window. As packages, Signal and VS Code needed `--no-sandbox`
  (Electron's own sandbox cannot start under Docker's default isolation); this
  does not change where they write.
- **Results vary a little between runs.** Okular wrote `okularrc` in one
  run and not in the next; Kdenlive created `~/.local/share/kdenlive` on its
  first run only. A definition should list a path once it has been seen.
- Steam and KDE desktop parts (Dolphin, Konsole…) were not measured.

## How the survey stays isolated

Everything runs in `docker run --rm` containers. The Flatpak survey runs as
an ordinary user, never root, with three Docker options that let bubblewrap
(Flatpak's sandbox) start; no `--privileged`. The package survey keeps Docker's
default isolation: root inside the container only for pacman, the app runs as
an ordinary user. Downloads are cached in two Docker volumes between runs;
`survey.py cleanup` and `survey_native.py cleanup` remove the images, the
base images and the volumes.

## Running it again

Needs Docker and a few GB of free disk. From this folder:

    ./survey.py apps --top 30          # pick the apps (pkgstats + Flathub)
    ./survey.py run org.gimp.GIMP      # Flatpak, one or more Flathub ids
    ./survey_native.py run gimp        # Arch package, one or more names
    ./survey.py report                 # Markdown tables from out/
    ./survey_native.py report
    ./survey.py cleanup && ./survey_native.py cleanup
