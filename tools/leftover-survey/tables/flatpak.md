# Raw results: Flatpak (Flathub), `survey.py report`

Generated from the JSON results of the 2026-12-15/16 runs (fourth and fifth
batches); see FINDINGS.md for the method, the limits and what it means.

| App | Ran | Left outside ~/.var/app (observed) | ~/.var/app/<id> | May write to (declared) | Declared, not observed |
|---|---|---|---|---|---|
| ai.jan.Jan | yes | none | 46 MB | none | none |
| ai.lmstudio.lm-studio | yes | none | 2 GB | ~/.var/app/ai.lmstudio.lm-studio/.lmstudio (persist) | none |
| ai.opencode.opencode | yes | none | 42 KB | whole home (home) | none |
| app.comaps.comaps | yes | none | 77 KB | none | none |
| app.devsuite.Ptyxis | yes | none | 2 MB | whole home (host) | none |
| app.drey.Warp | yes | none | 2 MB | none | none |
| app.fluxer.Fluxer | yes | none | 23 MB | none | none |
| app.grayjay.Grayjay | yes | none | 145 MB | none | none |
| app.organicmaps.desktop | yes | none | 303 KB | none | none |
| app.polychromatic.controller | yes | none | 368 KB | none | none |
| app.rufin.rufin | yes | none | 4 MB | none | none |
| app.ryujinx.Ryujinx | yes | none | 3 MB | none | none |
| app.twintaillauncher.ttl | yes | none | 1 GB | ~/.local/share/applications<br>~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>~/.steam<br>~/.local/share/lutris | ~/.local/share/applications<br>~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>~/.steam<br>~/.local/share/lutris |
| app.xemu.xemu | yes | none | 2 MB | none | none |
| app.xmcl.voxelum | yes | `~/.minecraft` (0 B), empty, made by Flatpak at start<br>`~/.minecraftx` (0 B), empty, made by Flatpak at start | 4 MB | ~/.minecraft<br>~/.minecraftx | none |
| app.ytmdesktop.ytmdesktop | yes | none | 42 KB | none | none |
| app.zen_browser.zen | yes | none | 44 MB | ~/.var/app/app.zen_browser.zen/.zen (persist) | none |
| at.vintagestory.VintageStory | yes | none | 3 MB | none | none |
| be.alexandervanhee.gradia | yes | none | 2 MB | none | none |
| cc.arduino.IDE2 | yes | `~/.arduino15` (395 MB)<br>`~/.arduinoIDE` (208 KB)<br>`~/.pki` (64 KB)<br>`~/Arduino` (0 B) | 6 MB | whole home (home) | none |
| ch.openboard.OpenBoard | yes | `~/Music/OpenBoard` (0 B)<br>`~/Pictures/OpenBoard` (0 B)<br>`~/Videos/OpenBoard` (0 B) | 2 MB | whole home (home) | none |
| ch.threema.threema-desktop | yes | none | 4 MB | none | none |
| ch.tlaun.TL | yes | none | 43 KB | none | none |
| chat.simplex.simplex | yes | `~/.java` (20 KB) | 4 MB | whole home (home) | none |
| com.abdownloadmanager.abdownloadmanager | yes | `~/.config/BraveSoftware` (298 B)<br>`~/.config/chromium` (298 B)<br>`~/.config/google-chrome` (298 B)<br>`~/.config/microsoft-edge` (298 B)<br>`~/.config/opera` (298 B)<br>`~/.config/vivaldi` (298 B)<br>`~/.mozilla` (290 B) | 46 KB | ~/.mozilla/native-messaging-hosts<br>~/.config/chromium/NativeMessagingHosts<br>~/.config/vivaldi/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts<br>~/.config/opera/NativeMessagingHosts<br>~/.config/google-chrome/NativeMessagingHosts<br>~/.config/microsoft-edge/NativeMessagingHosts<br>~/.var/app/com.abdownloadmanager.abdownloadmanager/.abdm (persist) | none |
| com.adamcake.Bolt | yes | none | 6 MB | ~/.local/share/icons | ~/.local/share/icons |
| com.adobe.Reader | yes | none | 258 KB | ~/.var/app/com.adobe.Reader/.adobe (persist) | none |
| com.anydesk.Anydesk | yes | `~/.anydesk` (57 KB) | 41 KB | whole home (home) | none |
| com.bambulab.BambuStudio | yes | none | 219 MB | whole home (home) | none |
| com.belmoussaoui.Authenticator | yes | none | 4 MB | none | none |
| com.bilingify.readest | yes | none | 143 MB | none | none |
| com.bitwarden.desktop | yes | none | 6 MB | ~/.config/BraveSoftware/Brave-Origin/NativeMessagingHosts<br>~/.var/app/com.google.Chrome/config/google-chrome/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts<br>~/.config/chromium/NativeMessagingHosts<br>~/.config/vivaldi/NativeMessagingHosts<br>~/.var/app/org.chromium.Chromium/config/chromium/NativeMessagingHosts<br>~/.config/google-chrome/NativeMessagingHosts<br>~/.var/app/com.microsoft.Edge/config/microsoft-edge/NativeMessagingHosts<br>~/.var/app/org.mozilla.firefox/.mozilla<br>~/.config/microsoft-edge/NativeMessagingHosts<br>~/.mozilla<br>~/.var/app/com.vivaldi.Vivaldi/config/vivaldi/NativeMessagingHosts | ~/.config/BraveSoftware/Brave-Origin/NativeMessagingHosts<br>~/.var/app/com.google.Chrome/config/google-chrome/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts<br>~/.config/chromium/NativeMessagingHosts<br>~/.config/vivaldi/NativeMessagingHosts<br>~/.var/app/org.chromium.Chromium/config/chromium/NativeMessagingHosts<br>~/.config/google-chrome/NativeMessagingHosts<br>~/.var/app/com.microsoft.Edge/config/microsoft-edge/NativeMessagingHosts<br>~/.var/app/org.mozilla.firefox/.mozilla<br>~/.config/microsoft-edge/NativeMessagingHosts<br>~/.mozilla<br>~/.var/app/com.vivaldi.Vivaldi/config/vivaldi/NativeMessagingHosts |
| com.bitwig.BitwigStudio | yes | `~/.BitwigStudio` (60 KB)<br>`~/Bitwig Studio` (0 B) | 2 MB | whole home (host)<br>~/.var/app/com.bitwig.BitwigStudio/.BitwigStudio (persist)<br>~/.var/app/com.bitwig.BitwigStudio/Bitwig Studio (persist)<br>~/.var/app/com.bitwig.BitwigStudio/.java (persist) | none |
| com.brave.Browser | yes | none | 5 MB | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons<br>~/.var/app/com.brave.Browser/.pki (persist) | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons |
| com.calibre_ebook.calibre | yes | `~/Calibre Library` (0 B) | 132 KB | whole home (host)<br>~/.local/share/Trash | ~/.local/share/Trash |
| com.collaboraoffice.Office | yes | none | 4 MB | none | none |
| com.dec05eba.gpu_screen_recorder | yes | none | 2 MB | whole home (host) | none |
| com.dosbox_x.DOSBox-X | yes | none | 161 KB | whole home (home) | none |
| com.dropbox.Client | yes | `~/.dropbox` (18 MB)<br>`~/.dropbox-dist` (0 B) | 46 KB | whole home (home) | none |
| com.epicgames.launcher | yes | none | 1 GB | ~/.local/share/umu | ~/.local/share/umu |
| com.fightcade.Fightcade | yes | none | 411 MB | none | none |
| com.freerdp.FreeRDP | yes | none | 307 KB | none | none |
| com.geeks3d.furmark | yes | none | 2 MB | none | none |
| com.getmailspring.Mailspring | yes | none | 4 MB | none | none |
| com.getpostman.Postman | yes | `~/.pki` (64 KB)<br>`~/Postman` (0 B) | 6 MB | whole home (home) | none |
| com.github.Darazaki.Spedread | yes | none | 2 MB | none | none |
| com.github.IsmaelMartinez.teams_for_linux | yes | none | 6 MB | whole home (home) | none |
| com.github.KRTirtho.Spotube | yes | none | 2 MB | none | none |
| com.github.Matoking.protontricks | yes | none | 82 KB | ~/.var/app/com.valvesoftware.Steam<br>~/.local/share/Steam<br>~/snap/steam<br>~/.snap/data/steam<br>~/.steam | ~/.var/app/com.valvesoftware.Steam<br>~/.local/share/Steam<br>~/snap/steam<br>~/.snap/data/steam<br>~/.steam |
| com.github.PintaProject.Pinta | yes | none | 2 MB | none | none |
| com.github.Rosalie241.RMG | yes | none | 311 KB | none | none |
| com.github.d4nj1.tlpui | yes | none | 45 KB | none | none |
| com.github.dail8859.NotepadNext | yes | none | 47 KB | whole home (home) | none |
| com.github.dynobo.normcap | yes | none | 4 MB | none | none |
| com.github.finefindus.eyedropper | yes | none | 2 MB | none | none |
| com.github.flxzt.rnote | yes | none | 2 MB | none | none |
| com.github.hluk.copyq | yes | none | 79 KB | none | none |
| com.github.iwalton3.jellyfin-mpv-shim | yes | none | 2 MB | none | none |
| com.github.jeromerobert.pdfarranger | yes | none | 45 KB | whole home (host) | none |
| com.github.jkotra.eovpn | yes | `~/.cert` (0 B), empty, made by Flatpak at start | 2 MB | ~/.cert | none |
| com.github.johnfactotum.Foliate | yes | none | 2 MB | none | none |
| com.github.k4zmu2a.spacecadetpinball | yes | none | 41 KB | none | none |
| com.github.libresprite.LibreSprite | yes | none | 2 MB | whole home (home) | none |
| com.github.maoschanz.drawing | yes | none | 45 KB | none | none |
| com.github.marhkb.Pods | yes | none | 2 MB | none | none |
| com.github.marktext.marktext | yes | none | 4 MB | whole home (home) | none |
| com.github.mtkennerly.ludusavi | yes | none | 2 MB | whole home (home)<br>~/.var/app<br>~/.var/app/net.lutris.Lutris<br>~/.var/app/com.heroicgameslauncher.hgl<br>~/.var/app/com.valvesoftware.Steam | ~/.var/app<br>~/.var/app/net.lutris.Lutris<br>~/.var/app/com.heroicgameslauncher.hgl<br>~/.var/app/com.valvesoftware.Steam |
| com.github.neithern.g4music | yes | none | 4 MB | none | none |
| com.github.qarmin.czkawka | yes | none | 2 MB | whole home (host) | none |
| com.github.taiko2k.tauonmb | yes | none | 2 MB | none | none |
| com.github.tchx84.Flatseal | yes | none | 2 MB | ~/.local/share/flatpak/overrides | ~/.local/share/flatpak/overrides |
| com.github.unrud.VideoDownloader | yes | none | 2 MB | none | none |
| com.github.vkohaupt.vokoscreenNG | yes | none | 4 MB | whole home (home) | none |
| com.github.zocker_160.SyncThingy | yes | none | 115 KB | whole home (host) | none |
| com.google.AndroidStudio | yes | `~/.android` (214 B)<br>`~/.java` (20 KB) | 224 MB | whole home (home) | none |
| com.google.Chrome | yes | none | 6 MB | ~/.config/kioslaverc | ~/.config/kioslaverc |
| com.google.ChromeDev | yes | none | 6 MB | ~/.config/kioslaverc | ~/.config/kioslaverc |
| com.google.EarthPro | yes | none | 2 MB | ~/.var/app/com.google.EarthPro/.googleearth (persist) | none |
| com.indomitusgroup.indipdf | yes | none | 113 KB | none | none |
| com.jeffser.Alpaca | yes | none | 4 MB | none | none |
| com.jetbrains.IntelliJ-IDEA-Ultimate | yes | `~/.java` (20 KB) | 394 MB | whole home (home) | none |
| com.jetbrains.PyCharm-Professional | yes | `~/.java` (20 KB) | 394 MB | whole home (home) | none |
| com.jgraph.drawio.desktop | yes | none | 4 MB | whole home (home) | none |
| com.keepsolid.VpnUnlimited | yes | none | 3 MB | none | none |
| com.ktechpit.red | yes | none | 4 MB | none | none |
| com.ktechpit.ultimate-media-downloader | yes | none | 2 MB | none | none |
| com.ktechpit.whatsie | yes | none | 4 MB | none | none |
| com.logseq.Logseq | yes | `~/.logseq` (640 B)<br>`~/.pki` (64 KB) | 4 MB | whole home (home)<br>~/.var/app/com.logseq.Logseq/~/.ssh (persist) | none |
| com.lunarclient.LunarClient | yes | none | 4 MB | ~/.var/app/com.lunarclient.LunarClient/.minecraft (persist)<br>~/.var/app/com.lunarclient.LunarClient/.lunarclient (persist)<br>~/.var/app/com.lunarclient.LunarClient/.java (persist) | none |
| com.makemkv.MakeMKV | yes | `~/.MakeMKV` (2 KB) | 64 KB | ~/.MakeMKV | none |
| com.markopejic.downloader | yes | none | 3 MB | none | none |
| com.mastermindzh.tidal-hifi | yes | none | 46 MB | none | none |
| com.mattjakeman.ExtensionManager | yes | none | 2 MB | ~/.local/share/gnome-shell/extensions | ~/.local/share/gnome-shell/extensions |
| com.microsoft.Edge | yes | none | 39 MB | ~/.local/share/applications<br>~/.local/share/icons<br>~/.config/kioslaverc<br>~/.var/app/com.microsoft.Edge/.pki (persist) | ~/.local/share/applications<br>~/.local/share/icons<br>~/.config/kioslaverc |
| com.mikrotik.WinBox | yes | none | 2 MB | whole home (home) | none |
| com.modrinth.ModrinthApp | yes | none | 6 MB | none | none |
| com.mojang.Minecraft | yes | none | 533 MB | ~/.var/app/com.mojang.Minecraft/.minecraft (persist) | none |
| com.moonlight_stream.Moonlight | yes | none | 2 MB | none | none |
| com.naps2.Naps2 | yes | none | 42 KB | none | none |
| com.notesnook.Notesnook | yes | none | 5 MB | none | none |
| com.nuclearplayer.Nuclear | yes | none | 95 MB | none | none |
| com.onepassword.OnePassword | yes | none | 16 MB | none | none |
| com.opera.Opera | yes | none | 71 MB | ~/.local/share/applications<br>~/.config/kioslaverc<br>~/.local/share/icons<br>~/.var/app/com.opera.Opera/.pki (persist) | ~/.local/share/applications<br>~/.config/kioslaverc<br>~/.local/share/icons |
| com.opera.opera-gx | yes | none | 75 MB | ~/.config/kioslaverc<br>~/.var/app/com.opera.opera-gx/.pki (persist) | ~/.config/kioslaverc |
| com.orama_interactive.Pixelorama | yes | none | 3 MB | whole home (home) | none |
| com.orcaslicer.OrcaSlicer | yes | none | 15 MB | whole home (home) | none |
| com.overwolf.curseforge | yes | none | 5 MB | none | none |
| com.parsecgaming.parsec | yes | none | 40 KB | ~/.var/app/com.parsecgaming.parsec/. (persist) | none |
| com.play0ad.zeroad | yes | none | 2 MB | none | none |
| com.playonlinux.PlayOnLinux4 | yes | none | 47 KB | whole home (host) | none |
| com.pokemmo.PokeMMO | yes | none | 1 MB | none | none |
| com.poweriso.PowerISO | yes | none | 42 KB | whole home (home) | none |
| com.protonvpn.www | yes | `~/.cert` (0 B), empty, made by Flatpak at start | 2 MB | ~/.cert<br>~/.cert/nm-openvpn | ~/.cert/nm-openvpn |
| com.prusa3d.PrusaSlicer | yes | none | 2 MB | whole home (home) | none |
| com.rafaelmardojai.Blanket | yes | none | 4 MB | none | none |
| com.ranfdev.DistroShelf | yes | none | 2 MB | none | none |
| com.rcloneui.RcloneUI | yes | none | 4 MB | none | none |
| com.rtosta.zapzap | yes | none | 7 MB | none | none |
| com.rustdesk.RustDesk | yes | none | 2 MB | whole home (home) | none |
| com.slack.Slack | yes | none | 4 MB | none | none |
| com.snes9x.Snes9x | yes | none | 2 MB | whole home (home) | none |
| com.spotify.Client | yes | none | 144 MB | none | none |
| com.steamgriddb.SGDBoop | yes | none | 40 KB | ~/.var/app/com.valvesoftware.Steam/data/Steam/appcache/librarycache<br>~/.steam/steam/appcache/librarycache<br>~/.steam/steam/userdata<br>~/.var/app/com.valvesoftware.Steam/data/Steam/userdata | ~/.var/app/com.valvesoftware.Steam/data/Steam/appcache/librarycache<br>~/.steam/steam/appcache/librarycache<br>~/.steam/steam/userdata<br>~/.var/app/com.valvesoftware.Steam/data/Steam/userdata |
| com.stremio.Service | yes | none | 268 KB | ~/.var/app/com.stremio.Service/.stremio-server (persist) | none |
| com.stremio.Stremio | yes | none | 35 MB | ~/.var/app/com.stremio.Stremio/.stremio-server (persist) | none |
| com.sublimehq.SublimeText | yes | none | 5 MB | whole home (host) | none |
| com.super_productivity.SuperProductivity | yes | none | 4 MB | none | none |
| com.supermodel3.Supermodel | yes | none | 41 KB | whole home (home)<br>~/.var/app/com.supermodel3.Supermodel/.supermodel (persist) | none |
| com.surfshark.Surfshark | yes | none | 2 MB | none | none |
| com.sweethome3d.Sweethome3d | yes | `~/.java` (16 KB) | 2 MB | whole home (home) | none |
| com.system76.Popsicle | yes | none | 266 KB | none | none |
| com.tencent.WeChat | yes | none | 4 MB | ~/.var/app/com.tencent.WeChat/.xwechat (persist)<br>~/.var/app/com.tencent.WeChat/xwechat_files (persist) | none |
| com.thincast.client | yes | none | 78 KB | none | none |
| com.tomjwatson.Emote | yes | none | 2 MB | none | none |
| com.transmissionbt.Transmission | yes | none | 2 MB | whole home (home) | none |
| com.tutanota.Tutanota | yes | none | 4 MB | none | none |
| com.ultimaker.cura | yes | none | 40 KB | whole home (home) | none |
| com.unity.UnityHub | yes | none | 4 MB | whole home (host) | none |
| com.usebruno.Bruno | yes | `~/.pki` (64 KB)<br>`~/bruno` (453 B) | 4 MB | whole home (home) | none |
| com.valvesoftware.SteamLink | yes | none | 2 MB | none | none |
| com.viber.Viber | yes | none | 2 MB | ~/.ViberPC<br>~/.var/app/com.viber.Viber/.ViberPC (persist) | ~/.ViberPC |
| com.vivaldi.Vivaldi | yes | none | 153 MB | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons<br>~/.var/app/com.vivaldi.Vivaldi/.pki (persist) | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons |
| com.vixalien.sticky | yes | none | 2 MB | none | none |
| com.vscodium.codium | yes | `~/.vscode-oss` (802 B)<br>`~/.vscode-oss-shared` (12 KB) | 20 MB | whole home (host)<br>~/.var/app/com.vscodium.codium/.vscode-oss-shared (persist)<br>~/.var/app/com.vscodium.codium/.vscode-oss (persist) | none |
| com.vysp3r.ProtonPlus | yes | none | 2 MB | ~/.var/app/com.usebottles.bottles/data/bottles<br>~/.var/app/io.github.Faugus.faugus-launcher/data/faugus-launcher<br>~/.var/app/net.lutris.Lutris/data/lutris<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic<br>~/.var/app/io.github.Faugus.faugus-launcher/config/faugus-launcher<br>~/.var/app/io.github.fastrizwaan.WineZGUI/data/winezgui<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>whole home (host)<br>~/.var/app/net.lutris.Lutris/config/lutris | ~/.var/app/com.usebottles.bottles/data/bottles<br>~/.var/app/io.github.Faugus.faugus-launcher/data/faugus-launcher<br>~/.var/app/net.lutris.Lutris/data/lutris<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic<br>~/.var/app/io.github.Faugus.faugus-launcher/config/faugus-launcher<br>~/.var/app/io.github.fastrizwaan.WineZGUI/data/winezgui<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>~/.var/app/net.lutris.Lutris/config/lutris |
| com.warlordsoftwares.media-downloader | yes | none | 12 MB | none | none |
| com.warlordsoftwares.pdf-30-in-1 | yes | none | 2 MB | whole home (home) | none |
| com.warlordsoftwares.wallpaper-app-4kwall | yes | none | 717 KB | none | none |
| com.warlordsoftwares.youtube-downloader-4ktube | yes | none | 12 MB | none | none |
| com.wps.Office | yes | none | 21 MB | ~/.var/app/com.wps.Office/.kingsoft (persist) | none |
| com.xnview.XnViewMP | yes | `~/.config/xnviewmp` (0 B) | 42 KB | whole home (home) | none |
| com.yubico.yubioath | yes | none | 2 MB | ~/.var/app/com.yubico.yubioath/.ykman (persist) | none |
| de.bund.ausweisapp.ausweisapp2 | yes | none | 4 MB | none | none |
| de.haeckerfelix.Fragments | yes | none | 2 MB | whole home (host) | none |
| de.haeckerfelix.Shortwave | yes | none | 4 MB | none | none |
| de.mediathekview.MediathekView | yes | `~/.java` (20 KB) | 46 KB | whole home (home) | none |
| de.schmidhuberj.DieBahn | yes | none | 2 MB | none | none |
| de.schmidhuberj.tubefeeder | yes | none | 4 MB | ~/.local/share/tubefeeder | ~/.local/share/tubefeeder |
| dev.aunetx.deezer | yes | none | 4 MB | none | none |
| dev.deedles.Trayscale | yes | none | 2 MB | none | none |
| dev.eden_emu.eden | yes | none | 373 KB | none | none |
| dev.edfloreshz.CosmicTweaks | yes | none | 3 MB | ~/.config/cosmic | ~/.config/cosmic |
| dev.fredol.open-tv | yes | none | 208 KB | none | none |
| dev.goats.xivlauncher | yes | `~/.xlcore` (689 MB) | 2 MB | whole home (home) | none |
| dev.lizardbyte.app.Sunshine | yes | none | 94 KB | whole home (home) | none |
| dev.vencord.Vesktop | yes | none | 4 MB | ~/.steam | ~/.steam |
| edu.mit.Scratch | yes | none | 4 MB | none | none |
| eu.betterbird.Betterbird | yes | none | 9 MB | ~/.gnupg<br>~/.var/app/eu.betterbird.Betterbird/.thunderbird (persist) | ~/.gnupg |
| fm.reaper.Reaper | yes | none | 97 MB | whole home (home) | none |
| hu.irl.cameractrls | yes | none | 2 MB | none | none |
| info.cemu.Cemu | yes | none | 43 KB | ~/.local/share/applications | ~/.local/share/applications |
| info.febvre.Komikku | yes | none | 2 MB | none | none |
| info.smplayer.SMPlayer | yes | `~/Pictures/smplayer_screenshots` (0 B) | 64 KB | whole home (host) | none |
| io.bassi.Amberol | yes | none | 4 MB | none | none |
| io.dbeaver.DBeaverCommunity | yes | none | 2 MB | whole home (home) | none |
| io.ente.auth | yes | none | 2 MB | none | none |
| io.freetubeapp.FreeTube | yes | none | 0 B | none | none |
| io.gdevelop.ide | yes | none | 4 MB | whole home (home) | none |
| io.github.CyberTimon.RapidRAW | yes | none | 2 MB | none | none |
| io.github.Faugus.faugus-launcher | yes | none | 2 MB | whole home (home) | none |
| io.github.Geocld.XStreamingDesktop | yes | none | 4 MB | none | none |
| io.github.JakubMelka.Pdf4qt | yes | none | 305 KB | whole home (host) | none |
| io.github.OpenToonz | yes | `~/.config/OpenToonz` (24 MB) | 2 MB | whole home (host) | none |
| io.github.aandrew_me.ytdn | yes | none | 4 MB | ~/.var/app/io.github.aandrew_me.ytdn/.ytDownloader (persist) | none |
| io.github.alainm23.planify | yes | none | 2 MB | none | none |
| io.github.alper_han.crossmacro | yes | none | 2 MB | ~/.local/share/gnome-shell/extensions | ~/.local/share/gnome-shell/extensions |
| io.github.amit9838.mousam | yes | none | 2 MB | none | none |
| io.github.antimicrox.antimicrox | yes | none | 76 KB | whole home (home) | none |
| io.github.arunsivaramanneo.GPUViewer | yes | none | 2 MB | none | none |
| io.github.astralvixen.geforce-infinity | yes | none | 4 MB | none | none |
| io.github.benjamimgois.goverlay | yes | `~/.config/lsfg-vk` (0 B), empty, made by Flatpak at start | 18 MB | ~/.config/MangoHud<br>~/.config/vkBasalt<br>~/.config/lsfg-vk<br>~/.var/app/com.valvesoftware.Steam<br>~/.config/vkSumi | ~/.config/MangoHud<br>~/.config/vkBasalt<br>~/.var/app/com.valvesoftware.Steam<br>~/.config/vkSumi |
| io.github.bhack.mini-eq | yes | none | 2 MB | none | none |
| io.github.bitpainter75.ferrumpix | yes | none | 3 MB | none | none |
| io.github.catpieleaf.Stud | yes | none | 304 KB | none | none |
| io.github.cboxdoerfer.FSearch | yes | none | 45 KB | whole home (host) | none |
| io.github.celluloid_player.Celluloid | yes | none | 2 MB | none | none |
| io.github.chidiwilliams.Buzz | yes | none | 6 MB | none | none |
| io.github.cosmic_utils.camera | yes | `~/.config/cosmic` (0 B), empty, made by Flatpak at start | 4 MB | ~/.config/cosmic | none |
| io.github.db_mobile.resonance | yes | none | 2 MB | none | none |
| io.github.debasish_patra_1987.linuxthemestore | yes | none | 2 MB | ~/.local/share/icons<br>~/.local/share/themes<br>~/.local/share/wallpapers | ~/.local/share/icons<br>~/.local/share/themes<br>~/.local/share/wallpapers |
| io.github.diegopvlk.Cine | yes | none | 2 MB | none | none |
| io.github.dummerle.rare | yes | `~/Games` (0 B), empty, made by Flatpak at start | 145 KB | ~/.local/share/applications<br>~/.local/share/Steam<br>~/Games<br>~/.local/share/umu | ~/.local/share/applications<br>~/.local/share/Steam<br>~/.local/share/umu |
| io.github.dvlv.boxbuddyrs | yes | none | 2 MB | whole home (home) | none |
| io.github.edewin.corex | yes | none | 92 KB | none | none |
| io.github.fastrizwaan.WineCharm | yes | none | 343 MB | ~/.local/share/applications<br>~/.wine<br>~/.var/app/io.github.fastrizwaan.WineZGUI/data/winezgui | ~/.local/share/applications<br>~/.wine<br>~/.var/app/io.github.fastrizwaan.WineZGUI/data/winezgui |
| io.github.fastrizwaan.WineZGUI | yes | none | 336 MB | ~/.var/app/com.usebottles.bottles/data/bottles<br>~/.wine<br>~/.var/app/com.playonlinux.PlayOnLinux4/data/PlayOnLinux/wineprefix<br>~/.var/app/org.winehq.Wine/data/wine<br>~/.local/share/applications<br>~/Games<br>~/.var/app/org.phoenicis.playonlinux/.Phoenicis/containers/wineprefix | ~/.var/app/com.usebottles.bottles/data/bottles<br>~/.wine<br>~/.var/app/com.playonlinux.PlayOnLinux4/data/PlayOnLinux/wineprefix<br>~/.var/app/org.winehq.Wine/data/wine<br>~/.local/share/applications<br>~/Games<br>~/.var/app/org.phoenicis.playonlinux/.Phoenicis/containers/wineprefix |
| io.github.flattool.Ignition | yes | `~/.config/autostart` (0 B), empty, made by Flatpak at start | 2 MB | ~/.config/autostart | none |
| io.github.flattool.Warehouse | yes | none | 2 MB | ~/.var/app | ~/.var/app |
| io.github.giantpinkrobots.bootqt | yes | none | 73 KB | whole home (host) | none |
| io.github.giantpinkrobots.flatsweep | yes | none | 2 MB | ~/.var/app | ~/.var/app |
| io.github.giantpinkrobots.varia | yes | none | 2 MB | none | none |
| io.github.gopher64.gopher64 | yes | none | 41 KB | none | none |
| io.github.hakandundar34coding.system-monitoring-center | yes | none | 47 KB | none | none |
| io.github.heathcliff26.turbo-clicker | yes | none | 77 KB | none | none |
| io.github.hmlendea.geforcenow-electron | yes | none | 2 MB | none | none |
| io.github.ilya_zlobintsev.LACT | yes | none | 46 KB | none | none |
| io.github.jeffshee.Hidamari | yes | none | 47 KB | none | none |
| io.github.jonmagon.kdiskmark | yes | none | 76 KB | whole home (host) | none |
| io.github.kolunmi.Bazaar | yes | none | 53 MB | ~/.var/app<br>~/.local/share/flatpak | ~/.var/app<br>~/.local/share/flatpak |
| io.github.linx_systems.ClamUI | yes | none | 2 MB | whole home (host) | none |
| io.github.maniacx.BudsLink | yes | none | 2 MB | none | none |
| io.github.mfat.sshpilot | yes | `~/.ssh` (0 B), empty, made by Flatpak at start | 2 MB | ~/.ssh | none |
| io.github.mpc_qt.mpc-qt | yes | none | 2 MB | none | none |
| io.github.nozwock.Packet | yes | none | 2 MB | ~/.local/share/nautilus-python/extensions | ~/.local/share/nautilus-python/extensions |
| io.github.peazip.PeaZip | yes | none | 90 KB | whole home (host) | none |
| io.github.phase1geo.minder | yes | none | 2 MB | none | none |
| io.github.prateekmedia.appimagepool | yes | `~/Applications` (0 B), empty, made by Flatpak at start | 2 MB | ~/.local/share/icons<br>~/Applications<br>~/.local/share/applications | ~/.local/share/icons<br>~/.local/share/applications |
| io.github.qwersyk.Newelle | yes | none | 45 MB | none | none |
| io.github.radiolamp.mangojuice | yes | `~/.config/.mangojuice` (0 B)<br>`~/.config/MangoHud` (0 B), empty, made by Flatpak at start<br>`~/.config/vkBasalt` (260 B) | 2 MB | whole home (home)<br>~/.config/MangoHud | none |
| io.github.realmazharhussain.GdmSettings | yes | none | 2 MB | none | none |
| io.github.revisto.drum-machine | yes | none | 2 MB | none | none |
| io.github.seadve.Kooha | yes | none | 4 MB | none | none |
| io.github.sharkwouter.Minigalaxy | yes | `~/GOG Games` (0 B), empty, made by Flatpak at start | 94 KB | ~/GOG Games<br>~/.var/app/io.github.sharkwouter.Minigalaxy/. (persist) | none |
| io.github.shiftey.Desktop | yes | `~/.gitconfig` (126 B)<br>`~/.pki` (64 KB) | 4 MB | whole home (host) | none |
| io.github.shiiion.primehack | yes | none | 98 KB | none | none |
| io.github.streetpea.Chiaki4deck | yes | none | 80 KB | ~/.steam/steam | ~/.steam/steam |
| io.github.thetumultuousunicornofdarkness.cpu-x | yes | none | 41 KB | none | none |
| io.github.tobagin.karere | yes | none | 71 MB | none | none |
| io.github.totoshko88.RustConn | yes | none | 2 MB | ~/.aws | ~/.aws |
| io.github.tuner_labs.tuner | yes | none | 3 MB | none | none |
| io.github.ungoogled_software.ungoogled_chromium | yes | none | 5 MB | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons<br>~/.var/app/io.github.ungoogled_software.ungoogled_chromium/.pki (persist) | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons |
| io.github.unknownskl.greenlight | yes | none | 2 MB | none | none |
| io.github.wiiznokes.fan-control | yes | none | 2 MB | none | none |
| io.github.wivrn.wivrn | yes | `~/.config/openvr` (0 B), empty, made by Flatpak at start<br>`~/.config/openxr` (0 B), empty, made by Flatpak at start | 305 KB | ~/.config/openxr<br>~/.config/openvr<br>~/.local/share/dev.slimevr.SlimeVR | ~/.local/share/dev.slimevr.SlimeVR |
| io.github.zarestia_dev.rclone-manager | yes | none | 2 MB | none | none |
| io.gitlab.adhami3310.Converter | yes | none | 2 MB | none | none |
| io.gitlab.adhami3310.Impression | yes | none | 3 MB | none | none |
| io.gitlab.librewolf-community | yes | none | 37 MB | ~/.var/app/io.gitlab.librewolf-community/.librewolf (persist) | none |
| io.gitlab.liferooter.TextPieces | yes | none | 2 MB | ~/.local/share/textpieces | ~/.local/share/textpieces |
| io.gitlab.metadatacleaner.metadatacleaner | yes | none | 2 MB | none | none |
| io.gitlab.news_flash.NewsFlash | yes | none | 4 MB | none | none |
| io.gitlab.secu_design.usb-imager | yes | none | 77 KB | none | none |
| io.gitlab.theevilskeleton.Upscaler | yes | none | 2 MB | none | none |
| io.itch.itch | yes | none | 4 MB | ~/.var/app/io.itch.itch/.wine (persist)<br>~/.var/app/io.itch.itch/.wine64 (persist) | none |
| io.lmms.LMMS | yes | none | 64 KB | whole home (home) | none |
| io.mgba.mGBA | yes | none | 3 MB | whole home (host) | none |
| io.missioncenter.MissionCenter | yes | none | 2 MB | none | none |
| io.moonfin.moonfin | yes | none | 2 MB | none | none |
| io.mpv.Mpv | yes | none | 44 KB | ~/.var/app/io.mpv.Mpv/config/mpv/scripts | none |
| io.mrarm.mcpelauncher | yes | none | 2 MB | none | none |
| io.podman_desktop.PodmanDesktop | yes | `~/.redhat` (36 B) | 3 MB | whole home (home) | none |
| it.mijorus.gearlever | yes | none | 0 B | whole home (host) | none |
| jp.nonbili.noutube | yes | none | 6 MB | none | none |
| md.obsidian.Obsidian | yes | none | 4 MB | whole home (home)<br>~/.var/app/md.obsidian.Obsidian/~/.ssh (persist) | none |
| me.kozec.syncthingtk | yes | none | 47 KB | whole home (host) | none |
| me.proton.Authenticator | yes | none | 2 MB | none | none |
| me.proton.Lumo | yes | none | 2 MB | none | none |
| me.proton.Mail | yes | none | 5 MB | none | none |
| me.proton.Pass | yes | none | 4 MB | none | none |
| me.timschneeberger.jdsp4linux | yes | none | 77 KB | none | none |
| moe.launcher.an-anime-game-launcher | yes | none | 2 MB | none | none |
| net.agalwood.Motrix | yes | none | 4 MB | none | none |
| net.ankiweb.Anki | yes | none | 327 KB | none | none |
| net.blip.Blip | yes | none | 741 KB | none | none |
| net.blockbench.Blockbench | yes | none | 4 MB | none | none |
| net.code_industry.MasterPDFEditor | yes | none | 86 KB | none | none |
| net.codelogistics.clicker | yes | none | 2 MB | none | none |
| net.cozic.joplin_desktop | yes | `~/.config/joplin-desktop` (17 MB)<br>`~/JoplinBackup` (483 KB) | 4 MB | ~/.config/joplin-desktop<br>~/JoplinBackup | none |
| net.davidotek.pupgui2 | yes | `~/stl` (0 B), empty, made by Flatpak at start | 76 KB | ~/.var/app/com.heroicgameslauncher.hgl/config/heroic/gog_store<br>~/.var/app/net.lutris.Lutris/data/lutris/runners<br>~/.kshrc<br>~/.local/share/lutris/runners<br>~/.var/app/net.lutris.Lutris/data/lutris/runtime/dxvk<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/sideload_apps<br>~/.config/fish/fish_variables<br>~/snap/steam<br>~/.var/app/com.usebottles.bottles/data/bottles/runners<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>~/stl<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/GamesConfig<br>~/.zshrc<br>~/.config/lutris<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/tools<br>~/.var/app/com.heroicgameslauncher.hgl/config/legendary<br>~/.config/heroic<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/store_cache<br>~/.local/share/lutris/runtime/vkd3d<br>~/.local/share/Steam<br>~/.var/app/net.lutris.Lutris/data/lutris/runtime/vkd3d<br>~/.config/steamtinkerlaunch<br>~/.bashrc<br>~/.local/share/lutris/runtime/dxvk<br>~/.steam | ~/.var/app/com.heroicgameslauncher.hgl/config/heroic/gog_store<br>~/.var/app/net.lutris.Lutris/data/lutris/runners<br>~/.kshrc<br>~/.local/share/lutris/runners<br>~/.var/app/net.lutris.Lutris/data/lutris/runtime/dxvk<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/sideload_apps<br>~/.config/fish/fish_variables<br>~/snap/steam<br>~/.var/app/com.usebottles.bottles/data/bottles/runners<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/GamesConfig<br>~/.zshrc<br>~/.config/lutris<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/tools<br>~/.var/app/com.heroicgameslauncher.hgl/config/legendary<br>~/.config/heroic<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/store_cache<br>~/.local/share/lutris/runtime/vkd3d<br>~/.local/share/Steam<br>~/.var/app/net.lutris.Lutris/data/lutris/runtime/vkd3d<br>~/.config/steamtinkerlaunch<br>~/.bashrc<br>~/.local/share/lutris/runtime/dxvk<br>~/.steam |
| net.donnybeelo.Convey | yes | none | 2 MB | none | none |
| net.epson.epsonscan2 | yes | none | 64 KB | ~/.var/app/net.epson.epsonscan2/.epsonscan2 (persist) | none |
| net.kuribo64.melonDS | yes | none | 304 KB | whole home (home) | none |
| net.mkiol.SpeechNote | yes | none | 178 MB | none | none |
| net.mullvad.MullvadBrowser | yes | none | 81 MB | ~/.var/app/net.mullvad.MullvadBrowser/.mullvad-browser (persist)<br>~/.var/app/net.mullvad.MullvadBrowser/.mullvad (persist) | none |
| net.newpipe.NewPipe | yes | none | 3 MB | none | none |
| net.nokyan.Resources | yes | none | 2 MB | none | none |
| net.nymtech.NymVPN | yes | none | 2 MB | none | none |
| net.pcsx2.PCSX2 | yes | none | 90 KB | none | none |
| net.retrodeck.retrodeck | yes | none | 309 KB | ~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>whole home (host) | ~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam |
| net.rpcs3.RPCS3 | yes | none | 318 KB | none | none |
| net.scribus.Scribus | yes | none | 76 KB | whole home (host) | none |
| net.shadps4.shadPS4 | yes | none | 309 KB | whole home (home) | none |
| net.supertuxkart.SuperTuxKart | yes | none | 83 MB | none | none |
| net.waterfox.waterfox | yes | none | 62 MB | ~/.var/app/net.waterfox.waterfox/.waterfox (persist) | none |
| network.loki.Session | yes | `~/.pki` (64 KB) | 6 MB | whole home (home) | none |
| no.bragefuglseth.Keypunch | yes | none | 2 MB | none | none |
| no.mifi.losslesscut | yes | none | 4 MB | none | none |
| one.ablaze.floorp | yes | none | 43 MB | ~/.local/share/applications<br>~/.local/share/icons<br>~/.var/app/one.ablaze.floorp/.floorp (persist) | ~/.local/share/applications<br>~/.local/share/icons |
| org.DolphinEmu.dolphin-emu | yes | none | 333 KB | none | none |
| org.angryip.ipscan | yes | none | 1 MB | ~/.var/app/org.angryip.ipscan/.swt (persist)<br>~/.var/app/org.angryip.ipscan/.java (persist) | none |
| org.ardour.Ardour | yes | none | 44 KB | whole home (home) | none |
| org.atheme.audacious | yes | none | 323 KB | none | none |
| org.avidemux.Avidemux | yes | `~/.avidemux6` (2 KB) | 66 KB | whole home (host)<br>~/.var/app/org.avidemux.Avidemux/.avidemux6 (persist) | none |
| org.azahar_emu.Azahar | yes | none | 2 MB | ~/.local/share/applications | ~/.local/share/applications |
| org.bleachbit.BleachBit | yes | `~/.config/bleachbit` (660 B) | 45 KB | whole home (home)<br>~/.var/app | ~/.var/app |
| org.bunkus.mkvtoolnix-gui | yes | none | 2 MB | whole home (host) | none |
| org.clementine_player.Clementine | yes | none | 5 MB | none | none |
| org.cryptomator.Cryptomator | yes | `~/.config/Cryptomator` (790 B) | 2 MB | whole home (home) | none |
| org.cubocore.CoreKeyboard | yes | `~/.config/cubocore` (344 B) | 76 KB | whole home (home) | none |
| org.cutwire.Drift | yes | none | 2 MB | none | none |
| org.deskflow.deskflow | yes | none | 307 KB | none | none |
| org.duckstation.DuckStation | yes | none | 51 KB | none | none |
| org.dupot.easyflatpak | yes | none | 46 MB | none | none |
| org.eclipse.Java | yes | none | 3 MB | whole home (host)<br>~/.var/app/org.eclipse.Java/.eclipse (persist) | none |
| org.equicord.equibop | yes | none | 4 MB | ~/.steam | ~/.steam |
| org.fcitx.Fcitx5 | yes | `~/.cache/ibus` (0 B), empty, made by Flatpak at start<br>`~/.config/fcitx` (0 B), empty, made by Flatpak at start<br>`~/.config/ibus` (64 B) | 391 KB | ~/.config/ibus<br>~/.cache/ibus<br>~/.config/kxkbrc<br>~/.config/fcitx | ~/.config/kxkbrc |
| org.fedoraproject.MediaWriter | yes | none | 2 MB | whole home (host) | none |
| org.filezillaproject.Filezilla | yes | none | 94 KB | whole home (host) | none |
| org.fkoehler.KTailctl | yes | none | 2 MB | none | none |
| org.flycast.Flycast | yes | none | 2 MB | none | none |
| org.fooyin.fooyin | yes | none | 493 KB | none | none |
| org.freac.freac | yes | none | 43 KB | whole home (host) | none |
| org.freedownloadmanager.Manager | yes | none | 5 MB | none | none |
| org.freefilesync.FreeFileSync | yes | none | 53 KB | ~/.var/app<br>whole home (host) | ~/.var/app |
| org.geogebra.GeoGebra | yes | `~/.pki` (64 KB) | 3 MB | whole home (home) | none |
| org.gnome.Aisleriot | yes | none | 45 KB | none | none |
| org.gnome.Boxes | yes | none | 2 MB | whole home (host) | none |
| org.gnome.Brasero | yes | none | 3 MB | whole home (home) | none |
| org.gnome.Calendar | yes | none | 2 MB | none | none |
| org.gnome.Characters | yes | none | 2 MB | none | none |
| org.gnome.Chess | yes | none | 2 MB | none | none |
| org.gnome.Connections | yes | none | 47 KB | none | none |
| org.gnome.Contacts | yes | none | 4 MB | ~/.local/share/pixmaps/faces | ~/.local/share/pixmaps/faces |
| org.gnome.Decibels | yes | none | 4 MB | none | none |
| org.gnome.DejaDup | yes | none | 2 MB | ~/.var/app<br>whole home (host) | ~/.var/app |
| org.gnome.Evolution | yes | none | 2 MB | ~/.config/gnupg<br>~/.gnupg<br>~/.pki<br>~/.config/pki | ~/.config/gnupg<br>~/.gnupg<br>~/.pki<br>~/.config/pki |
| org.gnome.Extensions | yes | none | 2 MB | none | none |
| org.gnome.FileRoller | yes | none | 2 MB | whole home (home) | none |
| org.gnome.Firmware | yes | none | 2 MB | none | none |
| org.gnome.Logs | yes | none | 2 MB | none | none |
| org.gnome.Loupe | yes | none | 2 MB | whole home (host) | none |
| org.gnome.Mahjongg | yes | none | 2 MB | none | none |
| org.gnome.NetworkDisplays | yes | none | 4 MB | none | none |
| org.gnome.Papers | yes | none | 2 MB | none | none |
| org.gnome.Podcasts | yes | none | 4 MB | none | none |
| org.gnome.Shotwell | yes | none | 4 MB | none | none |
| org.gnome.Showtime | yes | none | 4 MB | none | none |
| org.gnome.SimpleScan | yes | none | 2 MB | none | none |
| org.gnome.Snapshot | yes | none | 4 MB | none | none |
| org.gnome.Solanum | yes | none | 4 MB | none | none |
| org.gnome.SoundRecorder | yes | none | 4 MB | ~/Recordings | ~/Recordings |
| org.gnome.Weather | yes | none | 2 MB | none | none |
| org.gnome.World.PikaBackup | yes | none | 2 MB | ~/.var/app<br>whole home (host) | ~/.var/app |
| org.gnome.World.Secrets | yes | none | 2 MB | none | none |
| org.gnome.baobab | yes | none | 2 MB | ~/.var/app<br>whole home (host) | ~/.var/app |
| org.gnome.clocks | yes | none | 2 MB | none | none |
| org.gnome.font-viewer | yes | none | 2 MB | ~/.local/share/fonts | ~/.local/share/fonts |
| org.gnome.gitlab.YaLTeR.VideoTrimmer | yes | none | 4 MB | none | none |
| org.gnome.gitlab.somas.Apostrophe | yes | none | 2 MB | whole home (host) | none |
| org.gnome.gitlab.wwarner.Solitaire | yes | none | 2 MB | none | none |
| org.jamovi.jamovi | yes | `~/.jamovi` (0 B)<br>`~/.pki` (64 KB) | 8 MB | whole home (home) | none |
| org.jaspstats.JASP | yes | `~/.pki` (64 KB)<br>`~/Documents/JASP_Sandbox` (0 B) | 4 MB | whole home (home) | none |
| org.jdownloader.JDownloader | yes | none | 78 MB | none | none |
| org.jeffvli.feishin | yes | none | 4 MB | none | none |
| org.jellyfin.JellyfinDesktop | yes | none | 4 MB | none | none |
| org.jellyfin.JellyfinServer | yes | `~/Jellyfin Server Media` (0 B) | 633 KB | ~/Jellyfin Server Media | none |
| org.kde.ark | yes | none | 304 KB | whole home (host) | none |
| org.kde.audiotube | yes | none | 4 MB | none | none |
| org.kde.dolphin | yes | none | 583 KB | whole home (home)<br>~/.var/app | ~/.var/app |
| org.kde.filelight | yes | none | 2 MB | none | none |
| org.kde.gcompris | yes | none | 5 MB | none | none |
| org.kde.isoimagewriter | yes | none | 303 KB | whole home (host) | none |
| org.kde.kcalc | yes | none | 304 KB | none | none |
| org.kde.kclock | yes | none | 18 MB | none | none |
| org.kde.kmahjongg | yes | none | 304 KB | none | none |
| org.kde.kolourpaint | yes | none | 305 KB | whole home (home) | none |
| org.kde.konsole | yes | none | 304 KB | none | none |
| org.kde.kpat | yes | none | 304 KB | none | none |
| org.kde.kwalletmanager | yes | none | 304 KB | none | none |
| org.kde.kweather | yes | none | 2 MB | none | none |
| org.kde.kwi | yes | none | 2 MB | none | none |
| org.kde.skanpage | yes | none | 3 MB | none | none |
| org.kiwix.desktop | yes | none | 1 MB | none | none |
| org.learningequality.Kolibri | yes | none | 2 MB | none | none |
| org.librecad.librecad | yes | none | 63 KB | whole home (home) | none |
| org.localsend.localsend_app | yes | none | 2 MB | none | none |
| org.luanti.luanti | yes | none | 2 MB | none | none |
| org.mamedev.MAME | yes | none | 2 MB | whole home (home)<br>~/.var/app/org.mamedev.MAME/.mame (persist) | none |
| org.mixxx.Mixxx | yes | none | 544 KB | ~/.var/app/org.mixxx.Mixxx/.mixxx (persist) | none |
| org.mozilla.thunderbird_esr | yes | none | 15 MB | ~/.gnupg<br>~/.var/app/org.mozilla.thunderbird_esr/.thunderbird (persist) | ~/.gnupg |
| org.mozilla.vpn | yes | none | 3 MB | none | none |
| org.musescore.MuseScore | yes | `~/Documents/MuseScore4` (0 B) | 2 MB | whole home (home) | none |
| org.nickvision.tubeconverter | yes | none | 2 MB | none | none |
| org.nicotine_plus.Nicotine | yes | none | 2 MB | whole home (home) | none |
| org.onlyoffice.desktopeditors | yes | none | 3 MB | ~/.local/share/gtk-3.0<br>whole home (host) | ~/.local/share/gtk-3.0 |
| org.opencpn.OpenCPN | yes | none | 115 KB | whole home (home) | none |
| org.openmw.OpenMW | yes | none | 306 KB | whole home (host) | none |
| org.openscad.OpenSCAD | yes | none | 65 KB | whole home (home) | none |
| org.openshot.OpenShot | yes | `~/.openshot_qt` (44 KB)<br>`~/Videos/.openshot-tmp` (0 B) | 2 MB | whole home (host) | none |
| org.pgadmin.pgadmin4 | yes | none | 21 MB | none | none |
| org.polymc.PolyMC | yes | none | 79 KB | none | none |
| org.ppsspp.PPSSPP | yes | none | 41 KB | none | none |
| org.pvermeer.WebAppHub | yes | none | 2 MB | ~/.var/app<br>~/.local/share/applications | ~/.var/app<br>~/.local/share/applications |
| org.quadrahq.Quadra | yes | none | 3 MB | none | none |
| org.raspberrypi.rpi-imager | yes | none | 2 MB | none | none |
| org.rncbc.qpwgraph | yes | none | 303 KB | none | none |
| org.scummvm.ScummVM | yes | none | 2 MB | whole home (home) | none |
| org.sqlitebrowser.sqlitebrowser | yes | none | 64 KB | whole home (home) | none |
| org.srb2.SRB2 | yes | none | 2 MB | ~/.var/app/org.srb2.SRB2/.srb2 (persist) | none |
| org.stellarium.Stellarium | yes | `~/.stellarium` (6 MB) | 3 MB | whole home (home) | none |
| org.strawberrymusicplayer.strawberry | yes | none | 4 MB | none | none |
| org.supertuxproject.SuperTux | yes | none | 2 MB | none | none |
| org.tenacityaudio.Tenacity | yes | none | 141 KB | none | none |
| org.thonny.Thonny | yes | none | 77 KB | whole home (home) | none |
| org.triliumnotes.Trilium | yes | none | 6 MB | none | none |
| org.turbowarp.TurboWarp | yes | none | 4 MB | none | none |
| org.upscayl.Upscayl | yes | `~/.pki` (64 KB) | 3 MB | whole home (home) | none |
| org.vinegarhq.Sober | yes | none | 2 MB | none | none |
| org.vinegarhq.Vinegar | yes | none | 2 MB | none | none |
| org.virt_manager.virt-manager | yes | none | 45 KB | ~/.ssh | ~/.ssh |
| org.waywallen.waywallen | yes | none | 3 MB | ~/snap/steam<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>~/.steam<br>~/.local/share/Steam | ~/snap/steam<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>~/.steam<br>~/.local/share/Steam |
| org.x.Warpinator | yes | `~/Warpinator` (0 B) | 44 KB | whole home (home) | none |
| org.xonotic.Xonotic | yes | none | 2 MB | ~/.var/app/org.xonotic.Xonotic/.xonotic (persist) | none |
| org.zotero.Zotero | yes | `~/.mozilla` (0 B)<br>`~/.zotero` (1 MB)<br>`~/Zotero` (39 MB) | 2 MB | whole home (home)<br>~/.var/app/org.zotero.Zotero/Zotero (persist)<br>~/.var/app/org.zotero.Zotero/.zotero (persist) | none |
| page.codeberg.impromptux.ytdl-gui | yes | none | 303 KB | none | none |
| page.kramo.Cartridges | yes | none | 2 MB | whole home (host) | none |
| page.tesk.Refine | yes | none | 2 MB | ~/.config/dconf | ~/.config/dconf |
| re.fossplant.vmlinux-to-elf | yes | none | 2 MB | none | none |
| rocks.shy.VacuumTube | yes | none | 4 MB | none | none |
| rs.ruffle.Ruffle | yes | none | 2 MB | whole home (home) | none |
| ru.linux_gaming.PortProton | yes | `~/Desktop/PortProton.desktop` (481 B)<br>`~/PortProton` (0 B) | 635 MB | whole home (host) | none |
| ru.yandex.Browser | yes | none | 12 MB | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons<br>~/.var/app/ru.yandex.Browser/.pki (persist) | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons |
| sh.cider.Cider | yes | none | 57 MB | none | none |
| sh.ppy.osu | yes | none | 49 MB | none | none |
| space.bigrat.mocktail | yes | none | 3 GB | none | none |
| top.akizip.akizip | yes | none | 2 MB | none | none |
| tv.kodi.Kodi | yes | none | 9 MB | none | none |
| tv.plex.PlexDesktop | yes | none | 4 MB | none | none |
| tv.plex.PlexHTPC | yes | none | 2 MB | none | none |
| ua.org.brezblock.q4wine | yes | none | 160 KB | ~/.var/app/ua.org.brezblock.q4wine/.wine (persist) | none |
| us.materialio.Materialious | yes | none | 4 MB | none | none |
| us.zoom.Zoom | yes | none | 14 MB | ~/.var/app/us.zoom.Zoom/.zoom (persist) | none |
| xyz.ketok.Speedtest | yes | none | 2 MB | none | none |
| xyz.xclicker.xclicker | yes | none | 40 KB | none | none |
| xyz.z3ntu.razergenie | yes | none | 304 KB | none | none |
