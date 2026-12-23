# What apps leave in the home folder after uninstall

Survey of 2026-12-03 to 2026-12-22, **about 7,200 apps** in all: 23 popular apps,
then 15 heavier ones (see [Second batch](#second-batch-heavier-apps-2026-12-06)),
33 more (see [Third batch](#third-batch-33-more-popular-apps-2026-12-07)),
35 games and popular apps (see [Fourth batch](#fourth-batch-games-and-popular-apps-2026-12-15))
412 more Flatpaks with Debian and Fedora packages (see
[Fifth batch](#fifth-batch-412-flatpaks-deb-and-rpm-2026-12-16)) 488
more (see [Sixth batch](#sixth-batch-488-more-apps-2026-12-16)), then nearly
all the apps of Debian 13 and Flathub (see
[Seventh batch](#seventh-batch-all-of-debian-and-flathub-2026-12-22)), of
Fedora and Arch, and about a thousand snaps (see
[Eighth batch](#eighth-batch-fedora-arch-and-snaps-2026-12-22)). The first
batches were each measured twice,
once as a **Flatpak** (`survey.py`) and once as a **system package**
(`survey_native.py`, pacman in an Arch Linux container). Each app was
installed, launched once on a virtual screen for 90 seconds without any user
action, asked to quit (SIGTERM, as when closing its window), then removed
(`flatpak uninstall` or `pacman -Rns`). Only what was **observed** in the
home folder afterwards counts. What a Flatpak only **declares** it may write
is listed apart.

The rest of Arch, 17,397 official and AUR packages, and a second measure of its
apps: see [FINDINGS-arch.md](FINDINGS-arch.md) (2026-12-23).

Debian packages without a window (commands, services, settings): see
[FINDINGS-debian.md](FINDINGS-debian.md) (15,197 packages, 2026-12-23).

Gentoo, whose packages are mostly compiled: see
[FINDINGS-gentoo.md](FINDINGS-gentoo.md) (910 packages, 2026-12-23).

The home folder of a new user, before any app, on Debian, Ubuntu, Mint and
others: see [BASE-FILES-DEBIAN.md](BASE-FILES-DEBIAN.md) (2026-12-23). On
Arch, Alpine, Void, NixOS and others: see
[BASE-FILES-OTHERS.md](BASE-FILES-OTHERS.md) (2026-12-23).

Homebrew packages, which Bazzite users install: see
[FINDINGS-homebrew.md](FINDINGS-homebrew.md) (3139 packages, 2026-12-23). Nix and Guix, which also run on any distribution:
see [FINDINGS-nix-guix.md](FINDINGS-nix-guix.md) (4367 packages, 2026-12-23).

Fedora's commands and services, RPM Fusion, Terra and vendors' repositories:
see [FINDINGS-fedora.md](FINDINGS-fedora.md) (12,216 packages, 2026-12-23).

Nearly all the other snaps with a window: see
[FINDINGS-snap.md](FINDINGS-snap.md) (4824 snaps, 2026-12-23).

GNOME Shell extensions, GSConnect among them: see
[FINDINGS-gnome.md](FINDINGS-gnome.md) (1779 extensions, 2026-12-23).

DevOps and administration tools, and services, after a real use: see
[FINDINGS-devops.md](FINDINGS-devops.md) (254 tools, 2026-12-23), and what server
software leaves in the system, on Debian and Fedora:
[FINDINGS-services.md](FINDINGS-services.md) (318 services, 2026-12-23).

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
2. **Flatpaks mostly stay in `~/.var/app/<id>`**, which plumeau's
   Flatpak plugin already finds. Only 2 of these 23 also write outside (but
   55 of the 447 Flatpaks measured on 2026-12-15/16 do, see the
   [fifth batch](#fifth-batch-412-flatpaks-deb-and-rpm-2026-12-16)): VS Code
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

## Second batch: heavier apps (2026-12-06)

Same method, on 15 larger apps: game launchers, IDEs, photo, video and 3D
tools. Bottles and Heroic are not in Arch's official repositories, so they
were measured as Flatpaks only.

**What this batch adds**

1. **Leftovers outside the hidden folders.** The Steam package writes
   `~/Desktop/steam.desktop` (a shortcut in the user's Desktop folder) and two
   loose files at the top of the home, `~/.steampath` and `~/.steampid`, next
   to `~/.steam` and `~/.local/share/Steam`. Scanning only `~/.config`,
   `~/.cache` and `~/.local/share` would miss them.
2. **Two more Flatpaks write outside `~/.var/app`.** IntelliJ IDEA and
   PyCharm leave `~/.java` (Java's user preferences, 20 KB). Bottles and
   Heroic leave an empty `~/Games`: Flatpak creates it at start because their
   permissions say `:create`, even if the app writes nothing there.
3. **One Flatpak may write into another app's folders.** Heroic declares
   write access to `~/.var/app/com.valvesoftware.Steam`, `~/.steam`,
   `~/.local/share/lutris` and `~/.local/share/applications`. Those belong to
   Steam, Lutris or the desktop, never to Heroic, even if Heroic wrote there.
4. **Shared folders again:** `~/.local/share/pki` (Element),
   `~/.cache/gstreamer-1.0` (HandBrake), `~/.java` (any Java app, so `likely`
   at best for one IDE).
5. **Flatpak runtimes make `~/.var/app` big:** Steam 1.5 GB and Heroic 2 GB
   after one start (downloaded runtimes and the client itself).

| App | Arch package | As a system package: left in the home | As a Flatpak: left outside `~/.var/app` | `~/.var/app/<id>` | Suggested caution |
|---|---|---|---|---|---|
| Steam (`com.valvesoftware.Steam`) | steam (51 %) | `~/.local/share/Steam` (73 MB)<br>`~/.steam`, `~/.steampath`, `~/.steampid`<br>`~/Desktop/steam.desktop` | none | 1.5 GB | high: game installs and saves live in `~/.local/share/Steam` |
| IntelliJ IDEA (`com.jetbrains.IntelliJ-IDEA-Community`) | intellij-idea-oss | `~/.config/JetBrains`, `~/.cache/JetBrains` (empty until settings are saved) | `~/.java` | 235 MB | high for `~/.config/JetBrains` once used (settings, keymaps) |
| PyCharm (`com.jetbrains.PyCharm-Community`) | pycharm-community-edition | `~/.config/JetBrains`, `~/.cache/JetBrains` (shared with IntelliJ) | `~/.java` | 235 MB | same as IntelliJ; the folder is shared by all JetBrains IDEs |
| darktable (`org.darktable.Darktable`) | darktable | `~/.config/darktable` (4 MB: `library.db`, `data.db`)<br>`~/.cache/darktable`, `~/.cache/gmic` | none | 4 MB | high: the photo library database (edits of every photo) |
| digiKam (`org.kde.digikam`) | digikam | none (stopped at its first-run wizard) | none | 315 KB | high once used (photo database) |
| FreeCAD (`org.freecad.FreeCAD`) | freecad | `~/.config/FreeCAD`, `~/.local/share/FreeCAD`, `~/.cache/FreeCAD` | none | 2 MB | normal (high once macros or add-ons exist) |
| Godot (`org.godotengine.Godot`) | godot | `~/.local/share/godot` (1 MB: `projects.cfg`, export templates)<br>`~/.config/godot`, `~/.cache/godot` | none | 3 MB | normal; the projects themselves live elsewhere |
| Audacity (`org.audacityteam.Audacity`) | audacity | `~/.config/audacity` (45 KB)<br>`~/.local/share/audacity` (macros, plug-ins) | none | 1 MB | normal (high once macros are made) |
| HandBrake (`fr.handbrake.ghb`) | handbrake | `~/.config/ghb` (632 KB: presets, logs) | none | 3 MB | normal (high once custom presets exist) |
| Shotcut (`org.shotcut.Shotcut`) | shotcut | `~/.config/Meltytech`, `~/.local/share/Meltytech`, `~/.cache/Meltytech` | none | 2 MB | normal |
| Prism Launcher (`org.prismlauncher.PrismLauncher`) | prismlauncher | `~/.local/share/PrismLauncher` (31 KB, `instances/` inside) | none | 112 KB | high once used: Minecraft worlds live in `instances/` |
| RetroArch (`org.libretro.RetroArch`) | retroarch | `~/.config/retroarch` (112 KB) | none | 2 MB | high once used (saves and states) |
| Element (`im.riot.Riot`) | element-desktop | `~/.config/Element` (1 MB) | none | 5 MB | high: encryption keys of the session |
| Bottles (`com.usebottles.bottles`) | (AUR only) | not measured | `~/Games` (empty, made by Flatpak) | 2 MB | high once bottles exist (Windows prefixes) |
| Heroic (`com.heroicgameslauncher.hgl`) | (AUR only) | not measured | `~/Games` (empty, made by Flatpak; `~/Games/Heroic` inside) | 2 GB | high once games are installed |

The Element Flatpak ignored the request to quit: the scripts now kill an app
10 seconds after SIGTERM, so one app cannot block the survey.

## Third batch: 33 more popular apps (2026-12-07)

Same method, on the next most popular end-user apps of pkgstats (8 % to 53 %
of Arch machines), leaving out small desktop parts (calculators, file
managers, system monitors) that are rarely removed on their own.

**What this batch adds**

1. **Autostart entries.** Nextcloud and Remmina put a launcher in
   `~/.config/autostart/` (`Nextcloud.desktop`, `remmina-applet.desktop`);
   the Remmina Flatpak does too, outside `~/.var/app`. Left behind, such a
   file makes the session try to start a removed app at every login. The
   folder is shared, but each file in it names its app: plumeau can match
   them file by file, and mark them `likely` when the program they start is
   gone.
2. **`~/.gnupg` again.** Kleopatra (package and Flatpak) creates the user's
   GnuPG keyring there, and the Kontact Flatpak creates it empty. It must
   never be offered for removal, whoever created it.
3. **Shared KDE and GNOME places:** `~/.cache/KDE`, `~/.config/kde.org`,
   `~/.local/share/baloo` (file indexer), `~/.local/share/gvfs-metadata`
   (Evince), `~/.cache/favicons`, `~/.local/share/user-places.xbel`. Added
   to the shared list of `survey_native.py`.
4. **Settings only in dconf, or nothing yet.** Seven packages left nothing of
   their own after one start (gedit, GNOME Maps, Flameshot, Konversation,
   Piper, Solaar, pavucontrol): GNOME apps keep their settings in the shared
   dconf database, and the others wait for a first setting or a device.
5. **Flatpaks:** apart from Remmina's autostart entry and `~/.gnupg`, all 33
   stayed in `~/.var/app`, from 42 KB (FontForge) to 536 MB (Tor Browser).

| App (Flathub id) | Arch package | As a system package: left in the home | As a Flatpak: left outside `~/.var/app` | `~/.var/app/<id>` | Suggested caution |
|---|---|---|---|---|---|
| `org.pulseaudio.pavucontrol` | pavucontrol | none | none | 2 MB | normal |
| `org.kde.gwenview` | gwenview | none | none | 313 KB | normal |
| `org.gnome.Evince` | evince | none | none | 47 KB | normal |
| `org.pwmt.zathura` | zathura | `~/.local/share/zathura` | none | 2 MB | normal (bookmarks: high once used) |
| `org.torproject.torbrowser-launcher` | torbrowser-launcher | `~/.cache/torbrowser`<br>`~/.config/torbrowser`<br>`~/.local/share/torbrowser` | none | 536 MB | high once used (Tor Browser profile, bookmarks) |
| `org.remmina.Remmina` | remmina | `~/.cache/remmina`<br>`~/.config/autostart/remmina-applet.desktop`<br>`~/.config/remmina`<br>`~/.local/share/remmina` | `~/.config/autostart/remmina-applet.desktop` | 53 KB | high: saved connections, may hold passwords |
| `org.xfce.mousepad` | mousepad | `~/.config/Mousepad`<br>`~/.local/share/Mousepad` | none | 51 KB | normal |
| `org.fontforge.FontForge` | fontforge | `~/.config/fontforge` | none | 42 KB | normal |
| `org.gnome.TextEditor` | gnome-text-editor | `~/.local/share/org.gnome.TextEditor` | none | 2 MB | normal (unsaved drafts: high) |
| `org.kde.kleopatra` | kleopatra | `~/.local/state/kleopatrastaterc` | `~/.gnupg` (1 KB) | 308 KB | normal; `~/.gnupg` holds the user's keys and must never be offered |
| `org.kde.elisa` | elisa | `~/.cache/elisa`<br>`~/.config/elisarc`<br>`~/.local/share/elisa` | none | 3 MB | normal |
| `org.gnome.Epiphany` | epiphany | `~/.cache/epiphany`<br>`~/.config/epiphany`<br>`~/.local/share/epiphany` | none | 126 MB | high: browser profile |
| `org.kde.ktorrent` | ktorrent | `~/.config/ktorrent_infowidgetrc`<br>`~/.config/ktorrentrc`<br>`~/.local/share/ktorrent`<br>`~/.local/state/ktorrentstaterc` | none | 311 KB | normal (high once torrents are added) |
| `com.github.xournalpp.xournalpp` | xournalpp | `~/.config/xournalpp` | none | 57 KB | normal |
| `dev.zed.Zed` | zed | `~/.cache/zed`<br>`~/.config/zed`<br>`~/.local/share/zed` | none | 76 KB | normal (high once settings are saved) |
| `org.kde.konversation` | konversation | none | none | 304 KB | normal |
| `org.gnome.Maps` | gnome-maps | none | none | 4 MB | normal |
| `org.flameshot.Flameshot` | flameshot | none | none | 304 KB | normal |
| `org.gnome.gedit` | gedit | none | none | 47 KB | normal |
| `io.github.pwr_solaar.solaar` | solaar | none | none | 46 KB | normal |
| `org.kde.akregator` | akregator | `~/.cache/akregator`<br>`~/.config/akregatorrc`<br>`~/.local/share/akregator`<br>`~/.local/share/phishingurl`<br>`~/.local/state/UserFeedback.org.kde.akregator` | none | 5 MB | high: feed archive |
| `org.kde.falkon` | falkon | `~/.cache/falkon`<br>`~/.config/falkon`<br>`~/.local/share/falkon` | none | 6 MB | high: browser profile |
| `org.gnome.Totem` | totem | `~/.cache/totem`<br>`~/.config/totem`<br>`~/.local/share/totem` | none | 3 MB | normal |
| `org.openrgb.OpenRGB` | openrgb | `~/.config/OpenRGB`<br>`~/.config/autostart` (empty) | none | 179 KB | normal (high once lighting profiles exist) |
| `org.kde.haruna` | haruna | `~/.local/share/haruna` | none | 2 MB | normal |
| `org.kde.kdevelop` | kdevelop | `~/.cache/kdevduchain`<br>`~/.config/katevirc`<br>`~/.config/kdeveloprc`<br>`~/.local/share/kdevelop`<br>`~/.local/share/kdevscratchpad`<br>`~/.local/state/kdevelopstaterc` | none | 57 MB | normal; `kdevduchain` is a cache |
| `org.kde.ghostwriter` | ghostwriter | `~/.cache/ghostwriter`<br>`~/.local/share/ghostwriter` | none | 2 MB | normal (high: drafts) |
| `org.kde.neochat` | neochat | `~/.config/neochatrc` | none | 2 MB | high: session and encryption keys once logged in |
| `org.kde.kontact` | kontact | `~/.cache/kontact`<br>`~/.config/kontactrc`<br>`~/.local/state/kontactstaterc` | `~/.gnupg` (0 B), empty, made by Flatpak at start | 4 MB | high once used: mail and calendars live in Akonadi |
| `org.freedesktop.Piper` | piper | none | none | 46 KB | normal |
| `org.kicad.KiCad` | kicad | `~/.cache/kicad`<br>`~/.config/kicad`<br>`~/.local/share/kicad` | none | 93 KB | normal (high once libraries are added) |
| `org.musicbrainz.Picard` | picard | `~/.cache/MusicBrainz`<br>`~/.config/MusicBrainz`<br>`~/.local/share/MusicBrainz` | none | 2 MB | normal |
| `com.nextcloud.desktopclient.nextcloud` | nextcloud-client | `~/.cache/Nextcloud`<br>`~/.config/Nextcloud`<br>`~/.config/autostart/Nextcloud.desktop` | none | 3 MB | high: sync settings; the synced files live elsewhere |

## Fourth batch: games and popular apps (2026-12-15)

35 more apps, picked by two research agents: 15 game launchers and emulators
(the new Epic Games Launcher included) and 20 of the most installed apps on
Flathub and pkgstats that were not covered yet. This is the first batch run
with `--jobs` (4 Flatpaks and 3 packages at a time). Only 15 of these apps are
in Arch's official repositories, so the others were measured as Flatpaks only.

**What this batch adds**

1. **The Epic Games Launcher is the biggest single leftover so far.** Its
   Linux preview (Flathub `com.epicgames.launcher`, a community wrapper of
   Epic's binary, not verified by Epic) filled `~/.var/app` with 1.4 GB
   after one start, without logging in: it downloads its own GE-Proton and
   umu runtime into `data/com.epicgames.eglv2`. It also declares
   `~/.local/share/umu`, shared with Heroic, Lutris and Faugus.
2. **More visible, empty folders in the home.** `~/Games` (Rare),
   `~/GOG Games` (Minigalaxy), `~/stl` (ProtonUp-Qt) and `~/.cert`
   (Proton VPN) are made by Flatpak at start (`:create` permissions);
   `~/Calibre Library` and `~/Postman` are made by the apps themselves. All
   are empty after one start, but they are where the user's games, books and
   collections go: propose them only while empty.
3. **New shared places, never one app's leftover:** `~/.local/share/keyrings`
   (the GNOME keyring, created by the Proton VPN package; treat it like
   `~/.gnupg`), `~/.pki` (NSS certificates: Bitwarden package, Postman
   Flatpak), `~/.eclipse` (any Eclipse-based app, here DBeaver),
   `~/.local/share/applications` and `~/.config/mimeapps.list` (Dolphin
   package), and `~/.cache/flatpak`, which Flatpak itself now creates
   (empty) for every app.
4. **Tools that manage other apps.** ProtonUp-Qt and ProtonPlus declare write
   access to Steam's, Lutris', Heroic's and Bottles' folders; Flatseal writes
   `~/.local/share/flatpak/overrides` (other apps' permissions); Extension
   Manager installs into `~/.local/share/gnome-shell/extensions`; the
   Bitwarden Flatpak may write native-messaging files into every browser's
   folder. What they write there belongs to the other app or to the user,
   never to the tool.
5. **Launchers that download the real app.** The Arch package
   `spotify-launcher` downloads the Spotify client into
   `~/.local/share/spotify-launcher` (410 MB) plus a 141 MB cache: the
   package is small, its leftovers are not.
6. **Every Flatpak of this batch stays in `~/.var/app/<id>`**, apart from
   the empty folders of point 2 and Postman's `~/.pki`.

| App | Arch package | As a system package: left in the home | As a Flatpak: left outside `~/.var/app` | `~/.var/app/<id>` | Suggested caution |
|---|---|---|---|---|---|
| Epic Games Launcher (`com.epicgames.launcher`) | AUR only | not measured | none (declares `~/.local/share/umu`) | 1.4 GB | normal (high once games are installed) |
| Rare (`io.github.dummerle.rare`) | AUR only | not measured | `~/Games` (empty, made by Flatpak) | 145 KB | normal |
| Faugus Launcher (`io.github.Faugus.faugus-launcher`) | AUR only | not measured | none | 2 MB | normal |
| itch (`io.itch.itch`) | AUR only | not measured | none | 4 MB | normal |
| Minigalaxy (`io.github.sharkwouter.Minigalaxy`) | AUR only | not measured | `~/GOG Games` (empty, made by Flatpak) | 94 KB | normal; high for `~/GOG Games` once used |
| Cartridges (`page.kramo.Cartridges`) | cartridges | `~/.cache/cartridges` | none | 2 MB | normal |
| ProtonUp-Qt (`net.davidotek.pupgui2`) | AUR only | not measured | `~/stl` (empty, made by Flatpak) | 76 KB | normal |
| ProtonPlus (`com.vysp3r.ProtonPlus`) | AUR only | not measured | none | 2 MB | normal |
| Sober (`org.vinegarhq.Sober`) | none | not measured | none | 2 MB | normal (stopped at its first-run screen) |
| Dolphin (`org.DolphinEmu.dolphin-emu`) | dolphin-emu | `~/.config/dolphin-emu`<br>`~/.local/share/dolphin-emu`<br>`~/.cache/dolphin-emu` | none | 333 KB | high for `~/.local/share/dolphin-emu` (saves) |
| PPSSPP (`org.ppsspp.PPSSPP`) | ppsspp | none (crashed at start, see Limits) | none | 41 KB | high once used (saves) |
| PCSX2 (`net.pcsx2.PCSX2`) | AUR only | not measured | none | 90 KB | high once used (memory cards) |
| RPCS3 (`net.rpcs3.RPCS3`) | AUR only | not measured | none | 318 KB | high once used (saves, firmware) |
| DuckStation (`org.duckstation.DuckStation`) | AUR only | not measured | none | 51 KB | high once used (memory cards) |
| Ryujinx (`app.ryujinx.Ryujinx`) | AUR only | not measured | none | 3 MB | high once used (keys, saves) |
| Google Chrome (`com.google.Chrome`) | AUR only | not measured | none | 6 MB | high: browser profile |
| Brave (`com.brave.Browser`) | AUR only | not measured | none | 5 MB | high: browser profile |
| Vivaldi (`com.vivaldi.Vivaldi`) | vivaldi | `~/.config/vivaldi` (37 KB, crashed early) | none | 153 MB | high: browser profile |
| LibreWolf (`io.gitlab.librewolf-community`) | librewolf | `~/.config/librewolf` (17 MB)<br>`~/.cache/librewolf` (19 MB) | none | 37 MB | high: browser profile; cache normal |
| Zen Browser (`app.zen_browser.zen`) | AUR only | not measured | none | 44 MB | high: browser profile |
| Spotify (`com.spotify.Client`) | spotify-launcher | `~/.local/share/spotify-launcher` (410 MB)<br>`~/.cache/spotify` (141 MB)<br>`~/.config/spotify` | none | 144 MB | normal (high once songs are downloaded) |
| Flatseal (`com.github.tchx84.Flatseal`) | flatseal | none | none | 2 MB | normal; the overrides it wrote belong to other apps |
| Extension Manager (`com.mattjakeman.ExtensionManager`) | extension-manager | none | none | 2 MB | normal; installed extensions are the user's |
| ONLYOFFICE (`org.onlyoffice.desktopeditors`) | AUR only | not measured | none | 3 MB | normal |
| Zoom (`us.zoom.Zoom`) | AUR only | not measured | none | 14 MB | normal |
| Obsidian (`md.obsidian.Obsidian`) | obsidian | `~/.config/obsidian` (3 MB) | none | 4 MB | normal; vaults live in user folders |
| Bitwarden (`com.bitwarden.desktop`) | bitwarden | `~/.config/Bitwarden` (3 MB)<br>`~/.cache/com.bitwarden.desktop` | none | 6 MB | high: local vault copy |
| Proton VPN (`com.protonvpn.www`) | proton-vpn-gtk-app | `~/.config/Proton`<br>`~/.cache/Proton` | `~/.cert` (empty, made by Flatpak) | 2 MB | normal |
| Mission Center (`io.missioncenter.MissionCenter`) | mission-center | none (settings in shared dconf) | none | 2 MB | normal |
| LocalSend (`org.localsend.localsend_app`) | AUR only | not measured | none | 2 MB | normal |
| Postman (`com.getpostman.Postman`) | AUR only | not measured | `~/Postman` (empty)<br>`~/.pki` (shared) | 6 MB | high once used (collections) |
| Slack (`com.slack.Slack`) | AUR only | not measured | none | 4 MB | normal |
| Calibre (`com.calibre_ebook.calibre`) | calibre | `~/.config/calibre`<br>`~/.cache/calibre`, `~/.cache/calibre-ebook.com` | `~/Calibre Library` (empty) | 132 KB | high for `~/Calibre Library` once used (books) |
| DBeaver (`io.dbeaver.DBeaverCommunity`) | dbeaver | `~/.local/share/DBeaverData`<br>`~/.eclipse` (2 MB, shared) | none | 2 MB | high once used (saved connections) |
| Anki (`net.ankiweb.Anki`) | anki | `~/.local/share/Anki2` | none | 327 KB | high once used (decks, reviews) |

## Fifth batch: 412 Flatpaks, deb and rpm (2026-12-16)

The 412 most installed Flathub apps not covered yet (Flathub's popularity
ranking: all the not yet covered apps among its ~510 most installed), plus, for every app that has one, its **Debian 13
package** (`.deb`, 77 measured) and its **Fedora package** (`.rpm`, 90
measured), and 39 more Arch packages. Debian and Fedora are new: the package
survey now takes `--distro debian` or `--distro fedora`. Debian 13 is
plumeau's target and Bazzite is built on Fedora, so these two columns matter
more than the Arch one. Packages were found by the app id in each
distribution's file lists (Debian's `Contents-amd64`, `dnf repoquery`).
Everything ran with `--jobs` (4 to 6 apps at a time), about 4 hours in all.
Two Flatpaks could not be measured (Wine and QGIS publish several branches).

The full per-app tables are generated in [`tables/`](tables/):
[Flatpak](tables/flatpak.md), [Debian](tables/debian.md),
[Fedora](tables/fedora.md), [Arch](tables/arch.md).

**What this batch adds**

1. **One Flatpak in eight writes outside `~/.var/app`.** 55 of the 447
   Flatpaks measured on 2026-12-15/16 left something outside their own
   folder; for 39 the app wrote it itself (not Flatpak's empty `:create`
   folders). The biggest: XIVLauncher `~/.xlcore` (723 MB), Arduino IDE
   `~/.arduino15` (414 MB) and `~/Arduino`, Zotero `~/Zotero` (41 MB, the
   user's library) and `~/.zotero`, OpenToonz `~/.config/OpenToonz` (26 MB),
   Dropbox `~/.dropbox` (19 MB), Joplin `~/.config/joplin-desktop` (18 MB) and
   `~/JoplinBackup`, Stellarium `~/.stellarium`. Others: VSCodium
   (`~/.vscode-oss`), AnyDesk (`~/.anydesk`), Logseq (`~/.logseq`), Bitwig
   (`~/.BitwigStudio`), Android Studio (`~/.android`), Podman Desktop
   (`~/.redhat`), OpenShot (`~/.openshot_qt`), Avidemux (`~/.avidemux6`).
   The Flatpak plugin alone misses all of them: they need app definitions.
2. **Flatpaks that create other apps' folders.** AB Download Manager makes
   `~/.config/google-chrome`, `~/.config/chromium`, `~/.config/vivaldi`,
   `~/.config/opera`, `~/.config/microsoft-edge`, `~/.config/BraveSoftware`
   and `~/.mozilla` (for its browser integration) even when no browser is
   installed. A scan that finds `~/.config/google-chrome` must not conclude
   that Chrome was installed. Likewise sshpilot creates `~/.ssh`, MangoJuice
   `~/.config/MangoHud`, Ignition `~/.config/autostart`, Fcitx5
   `~/.config/ibus`.
3. **Files that belong to the user, written by an app.** GitHub Desktop
   writes `~/.gitconfig`; KDevelop (Fedora package) writes `~/.bash_history`.
   These are never leftovers, whoever created them (safety rule 8).
4. **More visible folders in the home and in user folders**: `~/Arduino`,
   `~/Zotero`, `~/bruno`, `~/Warpinator`, `~/Bitwig Studio`,
   `~/Jellyfin Server Media`, `~/Applications`, `~/PortProton`,
   `~/Documents/MuseScore4`, `~/Documents/JASP_Sandbox`,
   `~/Pictures/smplayer_screenshots`, `~/Music|Pictures|Videos/OpenBoard`,
   `~/Videos/.openshot-tmp`, and PortProton puts a shortcut in `~/Desktop`.
   User folders hold the user's work: an app definition may point at them,
   but caution must stay `high`, and only an empty folder may be proposed.
5. **Debian and Fedora use the same folder names.** For 71 apps measured in
   both, 35 left exactly the same paths and the others differ by a few files
   (KDE's `UserFeedback` state files on Fedora, a cache written or not, an
   app that started on one and not the other), not by folder names. One clear
   exception: **Thunderbird** uses `~/.thunderbird` on Debian 13 (version
   140 ESR) but `~/.config/thunderbird` on Fedora and Arch. App definitions
   can list paths per app rather than per distribution, with such exceptions.
6. **More shared places**, now in the script's shared list:
   `~/.cache/mesa_shader_cache_db` (newer Mesa), `~/.cache/qtshadercache-*`,
   `~/.local/share/Trash` (created by Dolphin: the desktop's trash!),
   `~/.config/enchant` (spell checker), `~/.config/goa-1.0` (GNOME online
   accounts), `~/.config/libaccounts-glib`, `~/.cache/tracker3`,
   `~/.cache/gtk-4.0`, `~/.java` (seven Java apps), `~/.pki`.
7. **Size after one start**: Mocktail 3.7 GB, LM Studio 2.2 GB, TwintailLauncher
   1.5 GB, Epic 1.4 GB, PortProton 666 MB, Minecraft 559 MB, Fightcade 431 MB,
   IntelliJ Ultimate 413 MB, all inside `~/.var/app`.

### KDE Connect and GSConnect (2026-12-16)

Checked because they were suspected of creating many folders. Measured as
Debian and Fedora packages, starting their background service (the part a
desktop session starts by itself) for 60 seconds:

- **KDE Connect** (`kdeconnect`, `kde-connect`) leaves `~/.config/kdeconnect`
  (its certificate and private key, which identify this computer to paired
  phones) and `~/.cache/kdeconnect.app`. Nothing else.
- **GSConnect as a package** (`gnome-shell-extension-gsconnect`) leaves
  `~/.config/gsconnect` (certificate and key) and an empty
  `~/.cache/gsconnect`.
- **GSConnect installed by the user** (from extensions.gnome.org or Extension
  Manager, common on Bazzite) does much more. Its code
  ([`src/utils/setup.js`](https://github.com/GSConnect/gnome-shell-extension-gsconnect/blob/main/src/utils/setup.js),
  read on 2026-12-16, then measured in a running GNOME Shell on 2026-12-23, see
  [FINDINGS-gnome.md](FINDINGS-gnome.md)) writes
  browser-integration files into **ten browser folders**, creating them if
  needed: `~/.config/chromium`, `google-chrome`, `google-chrome-beta`,
  `google-chrome-unstable`, `BraveSoftware/Brave-Browser` (and `-Beta`,
  `-Nightly`), `microsoft-edge-dev`, `microsoft-edge-beta` (each with a
  `NativeMessagingHosts/` subfolder), and `~/.mozilla` or `~/.config/mozilla`
  (`native-messaging-hosts/`). It also writes a D-Bus service, two menu
  entries and two icons under `~/.local/share`, and links in
  `~/.local/share/nautilus-python/extensions` and
  `~/.local/share/nemo-python/extensions`. Browser integration is on by
  default (setting `create-native-messaging-hosts`).

So, like AB Download Manager above, a user-installed GSConnect makes it look
as if Chrome, Brave or Edge had been installed. For plumeau: a browser folder
that holds nothing but `NativeMessagingHosts/` is not that browser's
leftover; the manifest file inside it (`org.gnome.shell.extensions.gsconnect.json`)
belongs to GSConnect.

## Sixth batch: 488 more apps (2026-12-16)

The next 490 Flathub apps by popularity (488 measured: TeamSpeak and Baidu
NetDisk refused their own downloads), with the same method, plus their
Debian 13 packages (85), Fedora packages (108) and Arch packages (122, all measured).
This brings the survey to 1005 distinct apps. The tables in
[`tables/`](tables/) cover this batch too.

**What this batch adds**

1. **The proportion holds: one Flatpak in eleven to twelve writes outside
   `~/.var/app`** (41 of 488; 30 written by the app itself). Over the 935
   Flatpaks measured on 2026-12-15/16 that is 96, about one in ten.
2. **Java apps leave `~/.java`**: Ghidra, NetBeans, Arduino, Weasis, ZAP,
   jadx, Logisim, Freeplane, TuxGuitar and six JetBrains IDEs (CLion,
   Rider, RustRover, WebStorm, DataGrip, after IntelliJ and PyCharm). It is
   Java's own preferences folder, shared by every Java app: never one app's
   leftover. Next to it, each one has its own folder in the home:
   `~/.netbeans`, `~/.weasis` (115 MB), `~/.ZAP` (192 MB), `~/.swt`,
   `~/.gervill`.
3. **Big own folders in the home**: Synology Drive `~/.SynologyDrive`
   (489 MB), FlightGear `~/.fgfs` (192 MB, Fedora package), Dungeon Crawl
   `~/.crawl`, `~/.mongodb` (Compass), `~/.mmex` (Money Manager Ex),
   `~/.zenmap`, `~/.mempalace`.
4. **Tools that create folders for the whole desktop.** SaveDesktop makes
   `~/.themes`, `~/.icons`, `~/.fonts`, `~/.xfce4` and `~/.cinnamon`
   (Flatpak `:create`); Rewaita and Pantheon Tweaks make `~/.config/gtk-3.0`,
   `~/.config/gtk-4.0` and `~/.icons`; MenuLibre makes `~/.gnome`. Those
   belong to the desktop, not to the tool. Seahorse (Passwords and Keys) and
   Merkuro make `~/.gnupg` and `~/.ssh`: the user's keys, never proposed.
5. **More user folders**: `~/Projects` (GNOME Builder, 9 MB: a sample
   project it creates), `~/Audiobooks` (Cozy), `~/Documents/Notes`
   (Marknote), `~/Music/n-Track`, `~/OnionShare`, `~/Amiberry`, `~/Arduino`.
6. **Autostart entries** again: StreamController, Vorta, Startup
   Configuration, PinApp (`~/.config/autostart`).
7. **Debian and Fedora still agree on folder names** (38 of 67 apps measured
   in both left exactly the same paths, the rest differ by a file or a
   cache, not a folder name).
8. **Biggest in `~/.var/app` after one start**: Wheel Wizard 2.3 GB,
   Bengal Download Manager 502 MB, JetBrains IDEs ~400 MB each, Albion
   Online 407 MB.

## Seventh batch: all of Debian and Flathub (2026-12-22)

Until here the apps were picked by popularity. This batch takes **everything
else**: every Debian 13 package with a menu entry (main, contrib, non-free)
and every Flathub app not measured yet.

| | Candidates | Measured | Not measured |
|---|---|---|---|
| Debian 13 packages | 2679 | 2486 | 186 have no visible menu entry, 7 did not install or finish |
| Flathub apps | 2532 | 2520 | 12: mostly downloads that no longer exist |

With the earlier batches that makes 2647 Debian packages and 3455 Flatpaks,
about 5,400 different apps (an estimate: an app found in both formats is
counted once when its id or name matches).

**What this batch adds**

1. **Half of Debian's apps leave a folder of their own.** After one start and
   a removal, 1399 packages of 2647 (53 %) left something of their own in the
   home, 831 (31 %) only touched shared places (caches, dconf), 417 (16 %)
   left nothing. The first batch found 23 of 23: they were big, popular
   apps. Many small tools write nothing until they are really used, and some
   did not start here (see the limits below).
2. **Hidden folders at the top of the home are still common**: 452 packages
   write one there (`~/.name`), against 671 in `~/.config`, 376 in
   `~/.local/share`, 362 in `~/.cache` and 112 in `~/.local/state`. For
   423 of these 1399 packages, a scan limited to those standard folders would
   find nothing at all.
3. **A folder's name does not tell whose it is.** Of the 2231 own leftovers of
   Debian packages, 49 % are named like the package (case and punctuation
   aside), 25 % share part of the name, and **26 % have a different name**:
   `~/.config/rncbc.org` (Qsynth, QjackCtl...), `~/.local/share/DM3MAT`
   (qdmr), `~/.config/bunkus.org` (MKVToolNix), `~/.parallelrealities` (four
   games), `~/.local/share/VCG` (MeshLab). Guessing from names would be wrong
   one time in four: safety rule 4 holds, definitions are needed.
4. **One Flatpak in eleven writes outside `~/.var/app`**: 322 of 3455 (9 %),
   276 written by the app itself and 244 in a place of its own. About
   the same share as among the popular ones (96 of 935). Biggest:
   `~/.xlcore_cn` (423 MB), `~/.alpineclient` (325 MB), `~/.ftba` (191 MB),
   `~/.stmcufinder` (156 MB), `~/.Scilab` (139 MB).
   *Corrected on 2026-12-23: 371 of 3455 (11 %), 294 written by the app
   itself. A fault in the test image hid what Flatpaks write in
   `~/.local/share`; see
   [FINDINGS-flatpak-2026-12-23.md](FINDINGS-flatpak-2026-12-23.md).*
5. **Visible folders and files**: 98 Debian packages and 84 Flatpaks put
   something visible in the home, sometimes a user's library
   (`~/Calibre Library`, `~/grassdata`, `~/bibledit`), sometimes a plain log
   (`~/weka.log`, `~/davmail.log`). Half of the Debian ones are one folder,
   `~/GNUstep`, shared by the 48 GNUstep apps. Eight Brazilian tax programs
   share `~/ProgramasRFB`, which holds tax returns.
6. **More apps create other apps' folders**: Passy and OneKeePass (password
   managers) make browser folders with only `NativeMessagingHosts` inside, as
   AB Download Manager did; JupyterLab starts Chromium and so creates
   `~/.config/chromium`; Koncentro makes `~/.mitmproxy`.
7. **Families of apps** share one folder: `~/.config/cubocore` (15 apps),
   `~/.sugar` (11), ScummVM's folders (9 games), `~/.config/GottCode`,
   `~/.config/deepin`, `~/.freeciv`, `~/.renpy`. As before, such a folder may
   be offered only when the whole family is gone.
8. **What packages leave in the system, on Debian.** Measured for 2503
   packages, dependencies included, in `/etc`, `/var`, `/opt`, `/srv` and
   `/usr/local`:
   - after `apt remove --autoremove`, 1265 (51 %) leave something. 1145 leave
     configuration files that belong to a package, which plumeau's deb plugin
     finds; 818 also leave files made at install time that no package lists
     (systemd links, `ucf` records, init links, Java's certificate store);
   - after `apt purge` of the app and its dependencies, 271 (11 %) still
     leave something. Most of it is bookkeeping (`/var/lib/ucf`, systemd's
     records); 59 leave real files such as `/etc/mailname`, `/etc/aliases`,
     `/var/lib/gnome-remote-desktop` or, with CQRLOG, `/var/lib/mysql`;
   - 117 leave a system user (`geoclue`, `dnsmasq`, `colord`...).

   The cross-check of 64 system packages (pull request #28) had found the
   same kinds of files.

**What changed in plumeau.** 40 more shared places in the list that app
definitions are checked against (`tests/test_app_definitions.py`, safety rule
8) and in the survey's own list: libraries (`~/.fltk`, `~/.openjfx`,
`~/.mono`, `~/.config/Unknown Organization`, the name Qt uses when an app
gives none), desktops (`~/.config/xfce4`, `~/.config/lxqt`, `~/GNUstep`) and
the user's own files (`~/.password-store`, `~/.viminfo`, `~/.emacs.d`,
`~/.Xauthority`).

**How it could run this fast.** About 15 apps a minute on 4 processors:
common libraries are installed once in the image, Flatpak runtimes are shared,
and 30 apps run at once. To check that this changes nothing, 48 Debian
packages and 36 Flatpaks of the earlier batches were measured again: all 84
left the same places of their own.

**Limits of this batch**

- Some apps did not really run. 302 of the 2327 Debian packages whose end was
  recorded stopped with an error (13 %), as did 141 of 1591 Flatpaks (9 %):
  missing hardware, no sound server, no graphics card, a program shipped in
  another package. They are kept, marked `exit_code` in the raw results, and
  their leftovers may be incomplete.
- Three faults of the script were found and fixed on the way, and the Debian
  packages they touched measured again: games were not found (`/usr/games`),
  text-mode apps had no terminal, and apps that need a sound card or the
  system D-Bus stopped at once.
- The "Ran" column was wrong before this batch: it said "yes" for every
  Flatpak, even one that had crashed. The older runs now read "not known".
- As always: one start, 90 seconds, nobody using the app.

## Eighth batch: Fedora, Arch and snaps (2026-12-22)

The same measure for the other formats: every Fedora 43 package and every
Arch package (core, extra, multilib) with a menu entry, and, for the first
time, snaps.

| | Candidates | Measured | Not measured |
|---|---|---|---|
| Fedora packages | 2020 | 1805 | 195 have no visible menu entry, 11 changed name, 9 did not install or could not be removed |
| Arch packages | 1447 | 1278 | 169 have no visible menu entry |
| Snaps | about 5,800 with a window | 967 | see the limits |

With the earlier batches: 2004 Fedora packages, 1457 Arch packages, 967
snaps, and about 7,200 different apps in all formats (an estimate, by id
and name).

**What this batch adds**

1. **The same share of apps leave a folder, whatever the distribution**:
   1088 of 2004 on Fedora (54 %), 808 of 1457 on Arch (55 %), against 53 % on
   Debian. About a quarter leave nothing (21 % and 25 %).
2. **A definition written for one distribution works on the others.** For the
   packages with the same name that left something of their own in both:

   | | In both | Exactly the same places | Some in common | None |
   |---|---|---|---|---|
   | Debian and Fedora | 589 | 495 (84 %) | 81 | 13 |
   | Debian and Arch | 464 | 341 (73 %) | 105 | 18 |
   | Fedora and Arch | 422 | 350 (83 %) | 68 | 4 |

   The differences are mostly versions, not distributions: newer releases
   move to the standard folders (`~/.qet` then `~/.config/QElectroTech`,
   `~/.sauerbraten` then `~/.config/sauerbraten`), or put the version in the
   name (`~/.config/ardour8`, `~/.config/ardour9`). So a definition needs the
   old places too: a user who upgraded has both.
3. **A name still does not tell whose folder it is.** 24 % of the places on
   Fedora and 23 % on Arch have a name unrelated to the package (26 % on
   Debian).
4. **Old desktops live on in Fedora.** It still ships apps made for KDE 3,
   GNOME 2 and Qt 4: `~/.kde` (27 apps), `~/.config/gconf` (18), `~/.qt` (15),
   `~/.gnome2` (10), and `~/.config/Trolltech.conf` (51), where every Qt 4 app
   writes. For 291 of the 1088 Fedora packages (27 %), everything they leave is
   outside the standard folders; on Arch, 86 of 808 (11 %).
5. **The system folders are much cleaner than on Debian.** After the removal,
   something new was left in `/etc`, `/var`, `/opt`, `/srv` or `/usr/local` by
   256 of 1805 Fedora packages (14 %) and 70 of 1278 Arch packages (5 %),
   against 51 % on Debian. Neither has Debian's "removed but configured" state:
   untouched configuration files go with the package. What stays is mostly made
   at install time and listed by no package (font links, TeX and Java
   indexes, `/var/lib/geoclue`, `/var/lib/lightdm`). One app start left a
   single `.rpmsave` file and no `.pacsave`: those come from files the user
   edited (see `docs/rpm.md`). 101 Fedora and 80 Arch packages leave a system
   user. These numbers miss what comes from the common libraries, which were in
   the image from the start.
6. **Snaps leave almost nothing in the home, and a copy elsewhere.**
   `snap remove` deletes `~/snap/<name>`, and first saves it in
   `/var/lib/snapd/snapshots`, a folder only root can read, where snapd keeps
   it for 31 days (`snap saved` lists the copies, `snap forget` deletes
   one). That happened for all 967 snaps. The empty `~/snap` stays too.
   - Of the 917 snaps with the usual sandbox ("strict"), 35
     (4 %) left something else, nearly always a visible file or folder in
     `~/Documents`, such as `~/Documents/Twine`.
   - Of the 50 without sandbox ("classic"), 32 left folders
     like a normal package: `~/.config/Code`, `~/.config/sublime-text`,
     `~/.vscode-oss`...
   - A snap must ask for each hidden folder it wants to write (the
     `personal-files` permission). Read in the store for all 9807 snaps
     available on a PC: **64 ask for it**
     ([list](data/snap-home-permissions.json)). GIMP does for `~/.config/GIMP`,
     Inkscape for `~/.config/inkscape`, KeePassXC and Bitwarden for the
     folders of the browsers they connect to.

   For a snap plugin, this means: list the saved copies (they can be big,
   328 MB for the biggest), and leave the rest to the app definitions.
7. **Families and shared folders**, new ones: `~/.config/cosmic`,
   `~/.cache/deepin` (19 Arch packages), `~/.config/lumina-desktop`,
   `~/.config/Maui`, and `~/.wine`, 800 MB after one start, which holds the
   Windows programs the user installed.

**What changed in plumeau.** 19 more shared places in the list that app
definitions are checked against (`tests/test_app_definitions.py`, safety rule
8) and in the survey's own list: libraries (`~/.config/Trolltech.conf`,
`~/.qt`, `~/.cache/glycin`), whole desktops (`~/.kde`, `~/.gnome2`,
`~/.config/gconf`, `~/.config/cosmic`), and the user's own
(`~/.subversion`, which holds passwords, `~/.local/share/containers`,
`~/snap`). The numbers above use this longer list.

**Can the fast method be trusted?** Up to 50 apps ran at once on 4
processors, and the disk was full for a few minutes. So 182 Fedora packages
were measured again (the 142 that ended around that time, and 40 drawn at
random) and 36 Arch packages drawn at random: all 218 left the same places
of their own, except one file with a random name (`~/.DCOPserver_...`).

**Limits of this batch**

- Some apps did not really run: 199 of 1805 Fedora packages (11 %), 154 of
  1278 Arch packages (12 %) and 77 of 967 snaps stopped with an error.
  On Arch it is often an optional package that is missing. Their results may be
  incomplete.
- **Snaps are a sample.** The store gives no number of installs: these are
  the first ones it lists in each category, then by letter, plus the
  "classic" ones that look like they have a window.
- **Snaps ran with a partial sandbox.** The container has no AppArmor, which
  on Ubuntu also blocks hidden folders of the home. So a strict snap could
  leave a hidden folder here and not on a real Ubuntu; it was rare
  (`~/.java` for nine, `~/.pki` for three, `~/.config/systemd` for two).
- snapd's own helper, `snap-confine`, was rebuilt for this survey without one
  privilege that the cloud machine does not give (`CAP_SYS_RESOURCE`, needed
  only before Linux 5.11). On a normal machine `survey_snap.py` needs no such
  change.

## Shared places, measured (2026-12-16)

Which places outside `~/.var/app` are written by **more than one app**?
`survey.py shared` counts them over the raw results of the fourth to sixth
batches (934 apps, every format); the full list is in
[`tables/shared.md`](tables/shared.md). 69 places were written by at least
two different apps. Sorted by what they are:

**1. Shared by the desktop or a library: never one app's leftover**
(security rule 8). From the most frequent: `~/.cache/flatpak` (created by
Flatpak for every app), Mesa's shader caches `~/.cache/mesa_shader_cache`
(105 apps) and `~/.cache/mesa_shader_cache_db` (68), `~/.cache/fontconfig`
(43), `~/.config/dconf` (25), `~/.cache/gstreamer-1.0` (21), `~/.java` (20
Java apps), `~/.cache/qtshadercache-*` (19), `~/.pki` (11, Chromium and
Electron apps), `~/.cache/gtk-4.0`, `~/.config/autostart` (the folder; each
file in it names one app), `~/.config/gtk-3.0`, `~/.config/kde.org`,
`~/.cache/KDE`, `~/.config/KDE`, `~/.local/share/KDE`,
`~/.cache/icon-cache.kcache`, `~/.cache/ksycoca*`, `~/.config/enchant`
(spell checker), `~/.local/share/user-places.xbel` (and `.bak`,
`.tbcache`), `~/.config/goa-1.0` and `~/.config/libaccounts-glib` (online
accounts), `~/.cache/thumbnails`, `~/.local/share/gvfs-metadata`,
`~/.cache/tracker3`, `~/.local/share/baloo`, `~/.config/ibus`,
`~/.config/dleyna-server-service.conf`, `~/.cache/fedoraproject.org`.

**2. The user's own, whoever created them: never proposed.** `~/.gnupg`
and `~/.ssh` (keys; created by Seahorse, Kleopatra, Merkuro, sshpilot),
`~/.local/share/keyrings` (passwords), `~/.gitconfig` (GitHub Desktop,
Desktop+), `~/.bash_history` (KDevelop), `~/.cert` (VPN certificates),
`~/.icons`, `~/.themes`, `~/.fonts` (SaveDesktop, Pantheon Tweaks),
`~/.local/share/Trash` (Dolphin), and folders with generic names that the
user may well own: `~/Projects` (GNOME Builder), `~/Applications` (AppImage
Pool), `~/Games`.

**3. Shared by a family of apps.** These belong to a group of apps, not to
the desktop. The rule "a path claimed by two definitions is proposed only
when both apps are gone" ([app definitions](../../docs/app-definitions.md))
would protect them only if every member of the family had a definition: a
KWrite still installed without one would lose `~/.config/katevirc` when
Kate is removed. As Alexis pointed out, KDE keeps everything in the home,
where GNOME keeps most settings in dconf. So the library and service files
below (KDE PIM, KDE's text editor part, GNOME's calendar, contacts and
media services, matplotlib) are in the shared list too, never proposed,
with KDE's desktop-wide `~/.config/kdeglobals` and `~/.config/kioslaverc`.
The game and IDE families (`~/.minecraft`, `~/.arduino15`, `~/.mozilla`,
`~/.vscode-oss-shared`) hold the user's data and stay for the
definitions, with caution `high`:

| Place | Family |
|---|---|
| `~/.cache/evolution`, `~/.config/evolution`, `~/.local/share/evolution` | GNOME's calendar and contacts service: Evolution, GNOME Calendar, Contacts, Geary, Calls, Planify |
| `~/.cache/folks`, `~/.local/share/folks` | GNOME contacts: Geary, Calls, Contacts |
| `~/.local/share/grilo-plugins` | GNOME media: Music, Totem |
| `~/.config/akonadi*`, `~/.local/share/akonadi*`, `~/.local/share/local-mail`, `~/.local/share/contacts`, `~/.local/share/apps`, `~/.config/emaildefaults`, `~/.config/emailidentities`, `~/.config/specialmailcollectionsrc`, `~/.config/phishingurlrc`, `~/.local/share/phishingurl` | KDE's PIM service: Kontact/KMail, Merkuro, Akregator, KMyMoney |
| `~/.config/katevirc` | KDE's text editor part: Kate, KWrite, KDevelop |
| `~/.cache/matplotlib`, `~/.config/matplotlib` | Python's plotting library: Pitivi, Graphs, … |
| `~/.mozilla` | Firefox, Thunderbird, Zotero (and created by AB Download Manager) |
| `~/.minecraft` | every Minecraft launcher (official, LabyMod, XMCL, Prism…) |
| `~/.arduino15`, `~/Arduino` | Arduino IDE 1 and 2 |
| `~/.vscode-oss-shared` | VSCodium and VSCodium Insiders |

**4. One app's folder, created by another.** `~/.config/chromium`,
`~/.config/vivaldi` (and Chrome, Edge, Brave, Opera folders) are created by
AB Download Manager and GSConnect for their browser integration. They
belong to the browser, but **a browser folder that holds nothing but
`NativeMessagingHosts`** is not a sign that the browser was installed.

**What changed in plumeau.** The shared list in
`tests/test_app_definitions.py` (the one app definitions are checked
against, safety rule 8) gains the places of groups 1 and 2 that it did not
have yet (25 entries, from `~/.cache/flatpak` to `~/Projects`), and the
library and service files of group 3 with KDE's desktop settings (32
entries). The survey's own list in `survey_native.py` follows groups 1 and
2, and the package tables are regenerated. The rest of group 3 and group 4
are left to the definitions.

**What declared permissions add.** Of the 935 Flatpaks, 291 (31 %) may
write to the whole home (`home` or `host`), so their metadata names no
path: measuring is the only way to know. The others most often declare
`~/.config/kdeglobals` (228, KDE's look, read only in practice),
`~/.local/share/applications` and `~/.local/share/icons` (menu entries),
`~/.config/dconf`, and **other apps' folders**: Steam (`~/.steam`, 11
apps; `~/.var/app/com.valvesoftware.Steam`, 10), Bottles, Heroic, Lutris,
Wine prefixes. Whatever those tools write there belongs to the other app.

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
- **First-run wizards.** digiKam stops at a setup wizard and writes nothing
  until it is completed; JetBrains IDEs create empty folders until a setting
  is saved. Steam only bootstrapped its client (73 MB) in 90 seconds.
- KDE desktop parts (Dolphin, Konsole…) were not measured.
- **Fifth batch, one start only, 90 seconds**, like the others. Debian and
  Fedora packages were only measured where the distribution ships the app
  in its main repositories (no RPM Fusion, no PPAs, no Debian i386, so
  `steam-installer` could not be installed). The Debian `libreoffice`
  metapackage has no menu entry of its own and was skipped.
- **Fourth batch, network.** It ran in a cloud container whose internet
  access goes through a proxy with its own certificate. The images trusted it;
  inside the Flatpak sandbox it was passed with `flatpak override` (stored in
  the Flatpak volume, outside the measured home). Before that, Epic and
  Sober could not download anything; the table shows the run with network.
  Sober still stopped at its first-run screen.
- **Fourth batch, crashes.** The PPSSPP package crashed at start (an optional
  library, `libjack`, is missing in the container) and the Vivaldi package
  stopped early, so their package columns are incomplete. Obsidian and
  Bitwarden needed `--no-sandbox` as packages. The first Ryujinx id found,
  `io.github.ryubing.Ryujinx`, is no longer installable; `app.ryujinx.Ryujinx`
  was used.

## How the survey stays isolated

Everything runs in `docker run --rm` containers. The Flatpak survey runs as
an ordinary user, never root, with three Docker options that let bubblewrap
(Flatpak's sandbox) start; no `--privileged`. The package survey keeps Docker's
default isolation: root inside the container only for the package manager
(pacman, apt or dnf), the app runs as an ordinary user. Downloads are cached in Docker volumes between runs, one per
app running at the same time (`--jobs`), so two containers never write to the
same cache; `survey.py cleanup` and `survey_native.py cleanup` remove the
images, the base images and all these volumes.

Snaps are the exception: snapd needs systemd and mounts each snap as a disk, so
`survey_snap.py` uses a few long-lived `--privileged` containers. Run it on a
machine you can throw away.

## Running it again

Needs Docker and a few GB of free disk. From this folder:

    ./survey.py apps --top 30          # pick the apps (pkgstats + Flathub)
    ./survey.py run org.gimp.GIMP      # Flatpak, one or more Flathub ids
    ./survey_native.py run gimp        # Arch package, one or more names
    ./survey_native.py --distro debian run gimp   # Debian 13 package (.deb)
    ./survey_native.py --distro fedora run gimp   # Fedora package (.rpm)
    ./survey.py run ID1 ID2 ID3 --jobs 3   # three apps at the same time
    ./survey.py runtimes org.gnome.Platform//51 org.kde.Platform//6.11
                                       # optional: shared by all the jobs
    ./survey_native.py --distro debian run gimp vlc --jobs 30 --skip-done \
        --preinstall data/debian-common-packages.txt \
        --apt-proxy http://172.17.0.1:3142   # a long run, with apt-cacher-ng
    ./survey_native.py --distro fedora run gimp vlc --jobs 30 --skip-done \
        --preinstall data/fedora-common-packages.txt   # same for arch
    ./survey_commands.py --distro debian run htop tig --jobs 32 --skip-done \
        --preinstall data/debian-common-packages.txt \
        --apt-proxy http://172.17.0.1:3142   # packages without a menu entry
    ./survey_snap.py start --containers 7   # snaps: start snapd first
    ./survey_snap.py run gimp code --jobs 21 --skip-done
    ./survey.py report                 # Markdown tables from out/
    ./survey.py shared                 # places written by several apps
    ./survey_native.py report
    ./survey_commands.py --distro debian report
    ./survey_snap.py report
    ./survey_snap_commands.py report   # snaps without a window: SNAP-COMMANDS.md
    ./survey_gnome.py report           # GNOME extensions: FINDINGS-gnome.md
    ./survey.py cleanup && ./survey_native.py cleanup   # add --distro for the others

`--jobs N` runs N apps at once, each in its own container with its own cache
volume. Count about 4 GB of free disk and 1 to 2 GB of memory per job; the
first run of each slot downloads the runtimes again. Measured: 3 Arch packages
in 49 s with `--jobs 3`, 2 min 13 s one after the other, same leftovers.
