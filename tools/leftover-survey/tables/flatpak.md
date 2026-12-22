# Raw results: Flatpak (Flathub), `survey.py report`

Generated from the JSON results in `data/` (fourth to seventh batches); see
FINDINGS.md for the method, the limits and what it means. "Ran" says "not
known" for the runs before 2026-12-22, which did not record it properly.

| App | Ran | Left outside ~/.var/app (observed) | ~/.var/app/<id> | May write to (declared) | Declared, not observed |
|---|---|---|---|---|---|
| ai.jan.Jan | not known | none | 46 MB | none | none |
| ai.lmstudio.lm-studio | not known | none | 2 GB | ~/.var/app/ai.lmstudio.lm-studio/.lmstudio (persist) | none |
| ai.loomfy.Loomfy | not known | none | 2 MB | none | none |
| ai.opencode.opencode | not known | none | 42 KB | whole home (home) | none |
| app.authpass.AuthPass | yes | none | 2 MB | whole home (home) | none |
| app.bluebubbles.BlueBubbles | not known | none | 3 MB | none | none |
| app.cantara.Cantara | yes | none | 76 KB | none | none |
| app.chunker.chunker | not known | none | 2 MB | none | none |
| app.comaps.comaps | not known | none | 77 KB | none | none |
| app.crankboy.crankboy-manager | yes | none | 77 KB | none | none |
| app.curocalc.calculator | not known | none | 2 MB | none | none |
| app.devsuite.Ptyxis | not known | none | 2 MB | whole home (host) | none |
| app.devsuite.Schemes | yes | none | 2 MB | none | none |
| app.drey.Biblioteca | not known | none | 2 MB | none | none |
| app.drey.Blurble | yes | none | 2 MB | none | none |
| app.drey.Damask | not known | none | 0 B | none | none |
| app.drey.Dialect | not known | none | 4 MB | none | none |
| app.drey.EarTag | not known | none | 2 MB | none | none |
| app.drey.Elastic | not known | none | 2 MB | none | none |
| app.drey.Haystack | yes | none | 2 MB | none | none |
| app.drey.KeyRack | not known | none | 2 MB | ~/.var/app | ~/.var/app |
| app.drey.MultiplicationPuzzle | yes | none | 2 MB | none | none |
| app.drey.Warp | not known | none | 2 MB | none | none |
| app.eduroam.geteduroam | not known | none | 2 MB | none | none |
| app.feeddeck.feeddeck | yes | none | 2 MB | none | none |
| app.fluxer.Fluxer | not known | none | 23 MB | none | none |
| app.fotema.Fotema | not known | none | 2 MB | none | none |
| app.freelens.Freelens | not known | none | 39 MB | ~/.kube | ~/.kube |
| app.getspace.Space | yes | none | 3 MB | ~/.var/app/app.getspace.Space/. (persist) | none |
| app.gmtp.gMTP | yes | none | 46 KB | none | none |
| app.go2tv.go2tv | not known | none | 2 MB | none | none |
| app.grayjay.Grayjay | not known | none | 145 MB | none | none |
| app.gummi.gummi | exited | none | 52 KB | none | none |
| app.inkdrop.Inkdrop | not known | none | 2 MB | none | none |
| app.katvan.Katvan | yes | none | 77 KB | none | none |
| app.kreya.Kreya | yes | none | 3 MB | none | none |
| app.lepse.Lepse | yes | none | 69 MB | none | none |
| app.lith.Lith | yes | none | 2 MB | none | none |
| app.moosync.moosync | not known | none | 2 MB | none | none |
| app.nestful.Nestful | yes | none | 2 MB | none | none |
| app.openbubbles.OpenBubbles | not known | none | 4 MB | none | none |
| app.opencomic.OpenComic | not known | none | 4 MB | whole home (home) | none |
| app.organicmaps.desktop | not known | none | 303 KB | none | none |
| app.paperjungle.paperjungle | yes | none | 2 MB | none | none |
| app.polychromatic.controller | not known | none | 368 KB | none | none |
| app.prelora.Prelora | yes | none | 470 KB | none | none |
| app.rednotebook.RedNotebook | not known | `~/.rednotebook` (22 KB) | 2 MB | whole home (home) | none |
| app.rewamp.Rewamp | yes | none | 14 MB | none | none |
| app.risuko.Risuko | not known | none | 2 MB | none | none |
| app.rufin.rufin | not known | none | 4 MB | none | none |
| app.ryujinx.Ryujinx | not known | none | 3 MB | none | none |
| app.sharefi.Sharefi | yes | none | 4 MB | none | none |
| app.shaz.pianocheetah | yes | none | 922 MB | none | none |
| app.shizumu.Shizumu | not known | none | 3 MB | none | none |
| app.tintero.Tintero | not known | none | 120 KB | none | none |
| app.towdow.TowDow | yes | none | 2 MB | none | none |
| app.tsumiru.Tsumiru | not known | none | 2 MB | none | none |
| app.tuneline.Tuneline | yes | none | 2 MB | none | none |
| app.twintaillauncher.ttl | not known | none | 1 GB | ~/.local/share/applications<br>~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>~/.steam<br>~/.local/share/lutris | ~/.local/share/applications<br>~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>~/.steam<br>~/.local/share/lutris |
| app.vger.voyager | yes | none | 2 MB | none | none |
| app.xemu.xemu | not known | none | 2 MB | none | none |
| app.xmcl.voxelum | not known | `~/.minecraft` (0 B), empty, made by Flatpak at start<br>`~/.minecraftx` (0 B), empty, made by Flatpak at start | 4 MB | ~/.minecraft<br>~/.minecraftx | none |
| app.ytmdesktop.ytmdesktop | not known | none | 42 KB | none | none |
| app.ywallet.Ywallet | yes | none | 3 MB | none | none |
| app.zen_browser.zen | not known | none | 44 MB | ~/.var/app/app.zen_browser.zen/.zen (persist) | none |
| ar.com.pilas_engine.App | yes | `~/.pki` (64 KB) | 3 MB | whole home (home) | none |
| ar.com.softwareperonista.Rockarrolla | yes | none | 4 MB | none | none |
| ar.com.tuxguitar.TuxGuitar | not known | `~/.config/tuxguitar` (3 KB)<br>`~/.gervill` (2 MB)<br>`~/.java` (0 B)<br>`~/.swt` (1 MB) | 41 KB | whole home (home) | none |
| ar.net.covacha.spelloff | yes | none | 6 MB | none | none |
| ar.xjuan.Cambalache | not known | none | 2 MB | whole home (home) | none |
| art.darkly.Darkly | not known | none | 4 MB | none | none |
| art.fatdawlf.Piccolo | not known | none | 2 MB | none | none |
| art.taunoerik.tauno-monitor | yes | none | 2 MB | whole home (home) | none |
| art.taunoerik.tauno-serial-plotter | yes | none | 77 KB | none | none |
| as.may.moat | not known | none | 17 MB | none | none |
| at.priv.toastfreeware.ConfClerk | yes | none | 131 KB | none | none |
| at.ssh_mitm.server | exited | none | 40 KB | none | none |
| at.vintagestory.VintageStory | not known | none | 3 MB | none | none |
| au.edu.uq.esys.escript | yes | none | 44 KB | whole home (home) | none |
| au.stevetech.yafi | yes | none | 2 MB | none | none |
| bd.com.zihad.BengalDownloadManager | not known | none | 479 MB | none | none |
| be.alexandervanhee.gradia | not known | none | 2 MB | none | none |
| best.ellie.StartupConfiguration | not known | `~/.config/autostart` (0 B), empty, made by Flatpak at start | 2 MB | ~/.config/autostart | none |
| br.eng.silas.qpdftools | not known | none | 304 KB | whole home (home) | none |
| br.gov.fazenda.receita.gcap2024 | yes | `~/ProgramasRFB` (199 B) | 60 KB | ~/ProgramasRFB<br>~/.var/app/br.gov.fazenda.receita.gcap2024/.receitanet (persist)<br>~/.var/app/br.gov.fazenda.receita.gcap2024/.rfb (persist)<br>~/.var/app/br.gov.fazenda.receita.gcap2024/.java (persist) | none |
| br.gov.fazenda.receita.gcap2025 | yes | `~/ProgramasRFB` (199 B) | 60 KB | ~/ProgramasRFB<br>~/.var/app/br.gov.fazenda.receita.gcap2025/.receitanet (persist)<br>~/.var/app/br.gov.fazenda.receita.gcap2025/.rfb (persist)<br>~/.var/app/br.gov.fazenda.receita.gcap2025/.java (persist) | none |
| br.gov.fazenda.receita.gcap2026 | yes | `~/ProgramasRFB` (12 KB) | 61 KB | ~/ProgramasRFB<br>~/.var/app/br.gov.fazenda.receita.gcap2026/.receitanet (persist)<br>~/.var/app/br.gov.fazenda.receita.gcap2026/.rfb (persist)<br>~/.var/app/br.gov.fazenda.receita.gcap2026/.java (persist) | none |
| br.gov.fazenda.receita.irpf2022 | yes | `~/ProgramasRFB` (12 KB) | 60 KB | ~/ProgramasRFB<br>~/.var/app/br.gov.fazenda.receita.irpf2022/.receitanet (persist)<br>~/.var/app/br.gov.fazenda.receita.irpf2022/.rfb (persist)<br>~/.var/app/br.gov.fazenda.receita.irpf2022/.java (persist) | none |
| br.gov.fazenda.receita.irpf2023 | yes | `~/ProgramasRFB` (5 KB) | 60 KB | ~/ProgramasRFB<br>~/.var/app/br.gov.fazenda.receita.irpf2023/.receitanet (persist)<br>~/.var/app/br.gov.fazenda.receita.irpf2023/.rfb (persist)<br>~/.var/app/br.gov.fazenda.receita.irpf2023/.java (persist) | none |
| br.gov.fazenda.receita.irpf2024 | yes | `~/ProgramasRFB` (6 KB) | 60 KB | ~/ProgramasRFB<br>~/.var/app/br.gov.fazenda.receita.irpf2024/.receitanet (persist)<br>~/.var/app/br.gov.fazenda.receita.irpf2024/.rfb (persist)<br>~/.var/app/br.gov.fazenda.receita.irpf2024/.java (persist) | none |
| br.gov.fazenda.receita.irpf2025 | yes | `~/ProgramasRFB` (10 KB) | 60 KB | ~/ProgramasRFB<br>~/.var/app/br.gov.fazenda.receita.irpf2025/.receitanet (persist)<br>~/.var/app/br.gov.fazenda.receita.irpf2025/.rfb (persist)<br>~/.var/app/br.gov.fazenda.receita.irpf2025/.java (persist) | none |
| br.gov.fazenda.receita.irpf2026 | yes | `~/ProgramasRFB` (10 KB) | 61 KB | ~/ProgramasRFB<br>~/.var/app/br.gov.fazenda.receita.irpf2026/.receitanet (persist)<br>~/.var/app/br.gov.fazenda.receita.irpf2026/.rfb (persist)<br>~/.var/app/br.gov.fazenda.receita.irpf2026/.java (persist) | none |
| ca._0ldsk00l.Nestopia | not known | none | 40 KB | none | none |
| ca.desrt.dconf-editor | not known | none | 45 KB | none | none |
| ca.edestcroix.Recordbox | not known | none | 4 MB | none | none |
| ca.hamaluik.Timecop | yes | none | 2 MB | none | none |
| ca.littlesvr.asunder | not known | none | 42 KB | whole home (home) | none |
| ca.parallel_launcher.ParallelLauncher | not known | none | 672 KB | whole home (host) | none |
| ca.uwaterloo.Raven | exited | none | 29 KB | whole home (home) | none |
| ca.victorz.acr.AssaultCubeReloaded | not known | none | 2 MB | ~/.var/app/ca.victorz.acr.AssaultCubeReloaded/.assaultcube-reloaded (persist) | none |
| ca.vlacroix.Tally | not known | none | 2 MB | none | none |
| ca.vtrlx.Parchment | yes | none | 2 MB | none | none |
| ca.vtrlx.Telepipe | yes | none | 2 MB | none | none |
| ca.wiilink.Patcher | not known | none | 76 KB | none | none |
| cafe.avery.Delfin | not known | none | 2 MB | none | none |
| camp.nook.nookdesktop | not known | none | 1 MB | none | none |
| cat.xtec.clic.JClic | yes | `~/.java` (19 KB) | 40 KB | whole home (home) | none |
| cc.arduino.IDE2 | not known | `~/.arduino15` (395 MB)<br>`~/.arduinoIDE` (208 KB)<br>`~/.pki` (64 KB)<br>`~/Arduino` (0 B) | 6 MB | whole home (home) | none |
| cc.arduino.arduinoide | not known | `~/.arduino15` (2 KB)<br>`~/.java` (18 KB)<br>`~/Arduino` (87 B) | 40 KB | whole home (home) | none |
| cc.craftos_pc.CraftOS-PC-Accelerated | yes | none | 41 KB | none | none |
| cc.craftos_pc.CraftOS-PC | yes | none | 41 KB | none | none |
| cc.cubocore.CoreGarage | yes | `~/.config/cubocore` (2 KB) | 76 KB | ~/.config/cubocore<br>~/.config/mimeapps.list | ~/.config/mimeapps.list |
| cc.nift.nsm | exited | none | 40 KB | whole home (host) | none |
| cc.retroshare.retroshare-gui | yes | `~/.retroshare` (1 B) | 63 KB | whole home (host) | none |
| cc.spek.Spek | not known | none | 42 KB | none | none |
| cern.root.ROOT | exited | none | 83 KB | ~/.var/app/cern.root.ROOT/. (persist) | none |
| ch.bailu.aat | yes | none | 2 MB | none | none |
| ch.bailu.gtk_meteo | yes | none | 2 MB | none | none |
| ch.dragondreams.deigde | exited | `~/deprojects` (0 B), empty, made by Flatpak at start | 40 KB | ~/deprojects | none |
| ch.dragondreams.delauncher | yes | none | 72 KB | none | none |
| ch.imatt.ClipQR | not known | none | 40 KB | none | none |
| ch.openboard.OpenBoard | not known | `~/Music/OpenBoard` (0 B)<br>`~/Pictures/OpenBoard` (0 B)<br>`~/Videos/OpenBoard` (0 B) | 2 MB | whole home (home) | none |
| ch.protonmail.protonmail-bridge | not known | none | 3 MB | none | none |
| ch.theologeek.Manuskript | not known | none | 2 MB | whole home (home) | none |
| ch.threema.threema-desktop | not known | none | 4 MB | none | none |
| ch.threema.threema-work-desktop | not known | none | 4 MB | none | none |
| ch.tigerjython.TigerJython2 | yes | none | 40 KB | none | none |
| ch.tlaun.TL | not known | none | 43 KB | none | none |
| ch.x29a.playitslowly | yes | none | 574 KB | none | none |
| chat.delta.desktop | not known | none | 6 MB | none | none |
| chat.iamb.iamb | exited | none | 41 KB | whole home (home) | none |
| chat.moin.moin | yes | none | 3 MB | none | none |
| chat.quadrix.Quadrix | yes | none | 3 MB | none | none |
| chat.revolt.RevoltDesktop | yes | none | 4 MB | none | none |
| chat.rocket.RocketChat | not known | none | 4 MB | none | none |
| chat.simplex.simplex | not known | `~/.java` (20 KB) | 4 MB | whole home (home) | none |
| chat.tandem.Client | yes | none | 4 MB | none | none |
| ci.not.Rune | yes | none | 2 MB | none | none |
| club.haroohie.SerialLoops | yes | none | 2 MB | ~/.var/app/club.haroohie.SerialLoops/SerialLoops (persist) | none |
| club.zbridge.zbridge | yes | none | 3 MB | none | none |
| cn.apipost.apipost | yes | `~/.pki` (64 KB) | 4 MB | whole home (home) | none |
| cn.eeo.ClassIn | yes | `~/.pki` (64 KB)<br>`~/Documents/ClassIn Files` (0 B) | 9 MB | whole home (home) | none |
| cn.feishu.Feishu | not known | none | 11 MB | none | none |
| cn.ottercorp.xivlaunchercn | yes | `~/.xlcore_cn` (423 MB) | 2 MB | whole home (home) | none |
| cn.toside.lxmusic.lx-music-desktop | not known | none | 2 MB | none | none |
| cn.wps.wps_365 | not known | none | 17 MB | none | none |
| cn.xfangfang.wiliwili | not known | none | 2 MB | ~/.steam | ~/.steam |
| co.logonoff.awakeonlan | not known | none | 2 MB | none | none |
| codes.loers.Karlender | yes | none | 2 MB | whole home (home) | none |
| codes.merritt.FeelingFinder | yes | none | 2 MB | none | none |
| codes.merritt.Nyrna | yes | none | 2 MB | none | none |
| codes.merritt.adventurelist | yes | none | 2 MB | none | none |
| codes.merritt.bargain | yes | none | 2 MB | none | none |
| com.VK.Messenger | yes | none | 4 MB | none | none |
| com._2ksbox._2ksbox | not known | none | 2 MB | none | none |
| com.a_chacon.chaski | yes | none | 2 MB | none | none |
| com.abagames.noiz2sa | yes | none | 42 KB | none | none |
| com.abagames.rRootage | yes | none | 2 MB | none | none |
| com.abdownloadmanager.abdownloadmanager | not known | `~/.config/BraveSoftware` (298 B)<br>`~/.config/chromium` (298 B)<br>`~/.config/google-chrome` (298 B)<br>`~/.config/microsoft-edge` (298 B)<br>`~/.config/opera` (298 B)<br>`~/.config/vivaldi` (298 B)<br>`~/.mozilla` (290 B) | 46 KB | ~/.mozilla/native-messaging-hosts<br>~/.config/chromium/NativeMessagingHosts<br>~/.config/vivaldi/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts<br>~/.config/opera/NativeMessagingHosts<br>~/.config/google-chrome/NativeMessagingHosts<br>~/.config/microsoft-edge/NativeMessagingHosts<br>~/.var/app/com.abdownloadmanager.abdownloadmanager/.abdm (persist) | none |
| com.abisource.AbiWord | not known | none | 58 KB | whole home (home) | none |
| com.actualbudget.actual | not known | none | 4 MB | none | none |
| com.adamcake.Bolt | not known | none | 6 MB | ~/.local/share/icons | ~/.local/share/icons |
| com.adilhanney.no_more_background | not known | none | 2 MB | none | none |
| com.adilhanney.ricochlime | yes | none | 2 MB | none | none |
| com.adilhanney.saber | not known | none | 2 MB | none | none |
| com.adilhanney.super_nonogram | yes | none | 2 MB | none | none |
| com.adilhanney.timing | yes | none | 2 MB | none | none |
| com.adobe.Flash-Player-Projector | not known | none | 42 KB | none | none |
| com.adobe.Reader | not known | none | 258 KB | ~/.var/app/com.adobe.Reader/.adobe (persist) | none |
| com.adrienplazas.Metronome | not known | none | 4 MB | none | none |
| com.agatanawrot.karambola | yes | none | 3 MB | none | none |
| com.agateau.PixelWheels | not known | none | 2 MB | ~/.var/app/com.agateau.PixelWheels/.local/share/pixelwheels (persist) | none |
| com.agateau.nanonote | yes | none | 77 KB | none | none |
| com.airtame.Client | yes | none | 3 MB | none | none |
| com.albiononline.AlbionOnline | not known | none | 388 MB | ~/.var/app/com.albiononline.AlbionOnline/.albiononline (persist) | none |
| com.alientrap.nexuiz-classic | yes | none | 2 MB | ~/.var/app/com.alientrap.nexuiz-classic/.nexuiz (persist) | none |
| com.alliedbits.ABCalcPlus | yes | none | 2 MB | none | none |
| com.almaarijstudios.pxjr | yes | none | 2 MB | none | none |
| com.almaarijstudios.pxjrprof | yes | none | 2 MB | none | none |
| com.aloxbook.AloxBook | not known | none | 2 MB | none | none |
| com.alpineclient.AlpineClient | yes | `~/.alpineclient` (325 MB) | 2 MB | ~/.alpineclient<br>~/.var/app/com.alpineclient.AlpineClient/.alpineclient (persist) | none |
| com.ampl.ide | yes | none | 45 KB | none | none |
| com.andr2i.scrolex | not known | none | 2 MB | none | none |
| com.anydesk.Anydesk | not known | `~/.anydesk` (57 KB) | 41 KB | whole home (home) | none |
| com.aresvalley.artemis | not known | none | 522 KB | none | none |
| com.artemchep.keyguard | not known | none | 2 MB | ~/.config/BraveSoftware/Brave-Origin/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser-Nightly/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts<br>~/.var/app/com.microsoft.Edge/config/microsoft-edge/NativeMessagingHosts<br>~/.var/app/org.chromium.Chromium/config/chromium/NativeMessagingHosts<br>~/.config/microsoft-edge-dev/NativeMessagingHosts<br>~/.config/chromium/NativeMessagingHosts<br>~/.config/microsoft-edge/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser-Beta/NativeMessagingHosts<br>~/.config/google-chrome/NativeMessagingHosts<br>~/.config/google-chrome-canary/NativeMessagingHosts<br>~/.var/app/org.mozilla.firefox/.mozilla/native-messaging-hosts<br>~/.config/google-chrome-unstable/NativeMessagingHosts<br>~/.config/google-chrome-beta/NativeMessagingHosts<br>~/.config/microsoft-edge-beta/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Origin-Beta/NativeMessagingHosts<br>~/.config/vivaldi/NativeMessagingHosts<br>~/.var/app/com.google.Chrome/config/google-chrome/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Origin-Nightly/NativeMessagingHosts<br>~/.mozilla/native-messaging-hosts<br>~/.var/app/com.brave.Browser/config/BraveSoftware/Brave-Browser/NativeMessagingHosts | ~/.config/BraveSoftware/Brave-Origin/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser-Nightly/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts<br>~/.var/app/com.microsoft.Edge/config/microsoft-edge/NativeMessagingHosts<br>~/.var/app/org.chromium.Chromium/config/chromium/NativeMessagingHosts<br>~/.config/microsoft-edge-dev/NativeMessagingHosts<br>~/.config/chromium/NativeMessagingHosts<br>~/.config/microsoft-edge/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser-Beta/NativeMessagingHosts<br>~/.config/google-chrome/NativeMessagingHosts<br>~/.config/google-chrome-canary/NativeMessagingHosts<br>~/.var/app/org.mozilla.firefox/.mozilla/native-messaging-hosts<br>~/.config/google-chrome-unstable/NativeMessagingHosts<br>~/.config/google-chrome-beta/NativeMessagingHosts<br>~/.config/microsoft-edge-beta/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Origin-Beta/NativeMessagingHosts<br>~/.config/vivaldi/NativeMessagingHosts<br>~/.var/app/com.google.Chrome/config/google-chrome/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Origin-Nightly/NativeMessagingHosts<br>~/.mozilla/native-messaging-hosts<br>~/.var/app/com.brave.Browser/config/BraveSoftware/Brave-Browser/NativeMessagingHosts |
| com.arviceblot.eso-addon-manager | yes | none | 4 MB | ~/.var/app/com.valvesoftware.Steam<br>~/Games<br>~/.steam<br>~/.local/share/Steam | ~/.var/app/com.valvesoftware.Steam<br>~/Games<br>~/.steam<br>~/.local/share/Steam |
| com.atlauncher.ATLauncher | not known | none | 42 KB | none | none |
| com.authormore.penpotdesktop | not known | none | 6 MB | none | none |
| com.axantum.xecrets.ez | yes | `~/.net` (33 MB) | 2 MB | whole home (home) | none |
| com.axosoft.GitKraken | not known | none | 76 KB | whole home (home) | none |
| com.bambulab.BambuStudio | not known | none | 219 MB | whole home (home) | none |
| com.bandbinder.BandBinder | yes | none | 3 MB | none | none |
| com.bandpassrecords.dpm | not known | none | 2 MB | none | none |
| com.basemark.BasemarkGPU | not known | none | 3 MB | none | none |
| com.beavernotes.beavernotes | not known | none | 4 MB | none | none |
| com.behringer.XAirEdit | not known | `~/.config/.X-AIR-Edit` (22 KB) | 40 KB | whole home (home) | none |
| com.belmoussaoui.Authenticator | not known | none | 4 MB | none | none |
| com.belmoussaoui.Decoder | not known | none | 4 MB | none | none |
| com.belmoussaoui.Obfuscate | not known | none | 2 MB | none | none |
| com.belmoussaoui.ReadItLater | yes | none | 2 MB | none | none |
| com.belmoussaoui.ashpd.demo | yes | none | 4 MB | none | none |
| com.belmoussaoui.snowglobe | exited | none | 39 KB | whole home (home) | none |
| com.besoeasy.gupt | yes | none | 4 MB | none | none |
| com.bespokesynth.BespokeSynth | not known | `~/Documents/BespokeSynth` (30 MB) | 2 MB | whole home (home) | none |
| com.bestaticpy.bestatic | exited | none | 39 KB | whole home (home) | none |
| com.betterstickies.BetterStickies | not known | none | 63 KB | none | none |
| com.biglybt.BiglyBT | not known | none | 234 KB | ~/.var/app/com.biglybt.BiglyBT/.biglybt (persist) | none |
| com.bilingify.readest | not known | none | 143 MB | none | none |
| com.binarynonsense.acbr | not known | none | 4 MB | whole home (home) | none |
| com.bishwasaha.Koncentro | yes | `~/.config/environment.d` (0 B)<br>`~/.mitmproxy` (0 B) | 73 KB | ~/.config/environment.d<br>~/.mitmproxy | none |
| com.bitwarden.desktop | not known | none | 6 MB | ~/.config/BraveSoftware/Brave-Origin/NativeMessagingHosts<br>~/.var/app/com.google.Chrome/config/google-chrome/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts<br>~/.config/chromium/NativeMessagingHosts<br>~/.config/vivaldi/NativeMessagingHosts<br>~/.var/app/org.chromium.Chromium/config/chromium/NativeMessagingHosts<br>~/.config/google-chrome/NativeMessagingHosts<br>~/.var/app/com.microsoft.Edge/config/microsoft-edge/NativeMessagingHosts<br>~/.var/app/org.mozilla.firefox/.mozilla<br>~/.config/microsoft-edge/NativeMessagingHosts<br>~/.mozilla<br>~/.var/app/com.vivaldi.Vivaldi/config/vivaldi/NativeMessagingHosts | ~/.config/BraveSoftware/Brave-Origin/NativeMessagingHosts<br>~/.var/app/com.google.Chrome/config/google-chrome/NativeMessagingHosts<br>~/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts<br>~/.config/chromium/NativeMessagingHosts<br>~/.config/vivaldi/NativeMessagingHosts<br>~/.var/app/org.chromium.Chromium/config/chromium/NativeMessagingHosts<br>~/.config/google-chrome/NativeMessagingHosts<br>~/.var/app/com.microsoft.Edge/config/microsoft-edge/NativeMessagingHosts<br>~/.var/app/org.mozilla.firefox/.mozilla<br>~/.config/microsoft-edge/NativeMessagingHosts<br>~/.mozilla<br>~/.var/app/com.vivaldi.Vivaldi/config/vivaldi/NativeMessagingHosts |
| com.bitwig.BitwigStudio | not known | `~/.BitwigStudio` (60 KB)<br>`~/Bitwig Studio` (0 B) | 2 MB | whole home (host)<br>~/.var/app/com.bitwig.BitwigStudio/.BitwigStudio (persist)<br>~/.var/app/com.bitwig.BitwigStudio/Bitwig Studio (persist)<br>~/.var/app/com.bitwig.BitwigStudio/.java (persist) | none |
| com.bjareholt.johan.SimpleDiary | yes | none | 2 MB | none | none |
| com.bktus.gpgfrontend | not known | `~/.gnupg` (1 KB) | 84 KB | ~/.gnupg | none |
| com.bladecoder.adventure-editor | yes | `~/.AdventureEditor` (0 B) | 2 MB | whole home (home) | none |
| com.blitterstudio.amiberry | not known | `~/Amiberry` (1 MB) | 7 MB | whole home (host) | none |
| com.blockstream.Green | yes | none | 3 MB | none | none |
| com.blunix.currency_converter | yes | none | 2 MB | none | none |
| com.bolwarratechnologies.this_note | not known | none | 2 MB | none | none |
| com.borgbase.Vorta | not known | `~/.config/autostart` (0 B) | 816 KB | ~/.var/app<br>whole home (host) | ~/.var/app |
| com.boxy_svg.BoxySVG | not known | none | 4 MB | none | none |
| com.brainscanmedia.SafeScript | yes | none | 101 KB | none | none |
| com.brave.Browser | not known | none | 5 MB | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons<br>~/.var/app/com.brave.Browser/.pki (persist) | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons |
| com.budgetwithbuckets.Buckets | yes | none | 1 MB | none | none |
| com.calibre_ebook.calibre | not known | `~/Calibre Library` (0 B) | 132 KB | whole home (host)<br>~/.local/share/Trash | ~/.local/share/Trash |
| com.carpeludum.KegaFusion | not known | none | 2 MB | none | none |
| com.cassidyjames.butler | not known | none | 2 MB | none | none |
| com.cassidyjames.clairvoyant | not known | none | 2 MB | none | none |
| com.cassidyjames.dippi | yes | none | 2 MB | none | none |
| com.cassidyjames.plausible | yes | none | 2 MB | none | none |
| com.cburch.Logisim | not known | `~/.java` (20 KB) | 40 KB | whole home (home) | none |
| com.cerebralnomad.recipescribe | yes | `~/.config/recipe_scribe_qt.conf` (746 B) | 77 KB | whole home (home) | none |
| com.chatterino.chatterino | not known | none | 320 KB | none | none |
| com.cherry_ai.CherryStudio | not known | none | 214 MB | ~/.var/app/com.cherry_ai.CherryStudio/.cherrystudio (persist) | none |
| com.chez.GrafX2 | yes | none | 2 MB | whole home (home) | none |
| com.chirpmyradio.chirp | not known | none | 42 KB | none | none |
| com.chowdsp.BYOD | yes | none | 42 KB | none | none |
| com.chroniclogic.Zatikon | yes | none | 266 KB | none | none |
| com.cinecred.cinecred | yes | `~/.java` (20 KB) | 41 KB | whole home (host) | none |
| com.ckardaris.Klisi | yes | none | 2 MB | none | none |
| com.claudiocambra.brickbuster | yes | none | 2 MB | none | none |
| com.cloudchewie.cloudotp | yes | none | 3 MB | none | none |
| com.clustta.clustta | exited | none | 46 KB | whole home (home) | none |
| com.codedead.deadhash | yes | none | 2 MB | none | none |
| com.coeck_studios.Dinonuggys-Journey | yes | none | 2 MB | none | none |
| com.collaboraoffice.Office | not known | none | 4 MB | none | none |
| com.commandprompt.audax_data_manager | yes | none | 8 MB | none | none |
| com.connorcode.mslicer | not known | none | 2 MB | none | none |
| com.core447.StreamController | not known | `~/.config/autostart` (194 B) | 25 MB | whole home (home) | none |
| com.corsixth.corsixth | not known | none | 61 KB | none | none |
| com.cuperino.qprompt | not known | none | 2 MB | none | none |
| com.cyberbotics.webots | yes | none | 75 KB | none | none |
| com.daidouji.oneko | not known | none | 40 KB | none | none |
| com.daniel15.wcc | not known | none | 2 MB | none | none |
| com.danklinux.dankcalendar | not known | none | 2 MB | none | none |
| com.darhon.syncbackup | not known | none | 2 MB | whole home (host) | none |
| com.dec05eba.gpu_screen_recorder | not known | none | 2 MB | whole home (host) | none |
| com.deepvariations.DeepVariations | not known | none | 3 MB | none | none |
| com.dekomote.vermouth | not known | none | 2 MB | whole home (home) | none |
| com.diffingo.fwbackups | yes | `~/.fwbackups` (227 B) | 2 MB | whole home (host) | none |
| com.digitalgex.RustDiff | yes | none | 2 MB | none | none |
| com.dingtalk.DingTalk | not known | none | 2 MB | none | none |
| com.discordapp.Discord | not known | none | 4 MB | none | none |
| com.diy_fever.DIYLayoutCreator | not known | `~/.java` (20 KB)<br>`~/diylc` (315 KB) | 41 KB | whole home (home)<br>~/.var/app/com.diy_fever.DIYLayoutCreator/diylc (persist) | none |
| com.djoffe.gnukem | yes | none | 2 MB | ~/.var/app/com.djoffe.gnukem/.gnukem (persist) | none |
| com.donhopkins.Micropolis | exited | none | 41 KB | none | none |
| com.dosbox.DOSBox | not known | none | 41 KB | ~/.var/app/com.dosbox.DOSBox/.dosbox (persist) | none |
| com.dosbox_x.DOSBox-X | not known | none | 161 KB | whole home (home) | none |
| com.doycho.euterpe.gtk | yes | none | 3 MB | none | none |
| com.dreamsourcelab.DSView | yes | none | 68 KB | none | none |
| com.dropbox.Client | not known | `~/.dropbox` (18 MB)<br>`~/.dropbox-dist` (0 B) | 46 KB | whole home (home) | none |
| com.dygma.bazecor | yes | `~/Dygma` (0 B), empty, made by Flatpak at start | 4 MB | ~/Dygma | none |
| com.easyeda.EasyEDAPro | not known | none | 2 MB | none | none |
| com.eduke32.EDuke32 | not known | none | 2 MB | ~/.var/app/com.valvesoftware.Steam<br>~/GOG Games<br>~/.local/share/Steam<br>~/.steam<br>~/.var/app/com.eduke32.EDuke32/.config/eduke32 (persist)<br>~/.var/app/com.eduke32.EDuke32/.config/voidsw (persist) | ~/.var/app/com.valvesoftware.Steam<br>~/GOG Games<br>~/.local/share/Steam<br>~/.steam |
| com.ekonomikas.merkato | yes | none | 2 MB | none | none |
| com.elasticvue.Elasticvue | yes | none | 2 MB | none | none |
| com.empesol.timetracker | yes | none | 2 MB | none | none |
| com.emqx.MQTTX | not known | none | 4 MB | ~/.var/app/com.emqx.MQTTX/.config/MQTTX (persist) | none |
| com.endlessnetwork.MidnightmareTeddy | yes | none | 2 MB | none | none |
| com.endlessnetwork.dragonsapprentice | yes | none | 3 MB | none | none |
| com.endlessnetwork.fablemaker | yes | none | 2 MB | none | none |
| com.endlessnetwork.frogsquash | not known | none | 2 MB | none | none |
| com.endlessnetwork.missilemath | yes | none | 2 MB | none | none |
| com.endlessnetwork.passage | yes | none | 3 MB | none | none |
| com.endlessnetwork.tankwarriors | exited | none | 41 KB | none | none |
| com.endlessnetwork.whitehouse | yes | none | 3 MB | none | none |
| com.enjoyingfoss.Parlera | yes | none | 2 MB | none | none |
| com.enjoyingfoss.feeel | yes | none | 2 MB | none | none |
| com.epicgames.launcher | not known | none | 1 GB | ~/.local/share/umu | ~/.local/share/umu |
| com.epicgames.ut2004 | not known | none | 41 KB | ~/.var/app/com.epicgames.ut2004/.ut2004 (persist) | none |
| com.epicgames.ut99 | not known | none | 41 KB | ~/.var/app/com.epicgames.ut99/.utpg (persist) | none |
| com.esrille.furiganapad | yes | none | 45 KB | none | none |
| com.etlegacy.ETLegacy | not known | none | 3 MB | ~/.var/app/com.etlegacy.ETLegacy/.etlegacy (persist) | none |
| com.evepreview.manager | yes | none | 2 MB | none | none |
| com.exok.Celeste64 | not known | none | 41 KB | none | none |
| com.expidusos.calculator | not known | none | 2 MB | none | none |
| com.expidusos.file_manager | not known | none | 2 MB | whole home (home) | none |
| com.fafarunner.FaFaRunner | yes | none | 4 MB | none | none |
| com.fanuriotimetracking.fanurio | yes | none | 41 KB | ~/.var/app/com.fanuriotimetracking.fanurio/.fanurio (persist) | none |
| com.fastmail.Fastmail | not known | none | 4 MB | none | none |
| com.feaneron.Boatswain | not known | none | 2 MB | none | none |
| com.felipekinoshita.Kana | not known | none | 4 MB | none | none |
| com.fightcade.Fightcade | not known | none | 411 MB | none | none |
| com.flashforge.FlashPrint | not known | `~/.FlashPrint5` (2 KB)<br>`~/Documents/FlashPrint` (0 B) | 2 MB | whole home (home) | none |
| com.flow_browser.flow | not known | none | 4 MB | none | none |
| com.fogpanther.FogPanther | not known | none | 2 MB | none | none |
| com.francescogaglione.chronos | yes | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| com.francescogaglione.cosmicmoney | yes | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| com.freerdp.FreeRDP | not known | none | 307 KB | none | none |
| com.frogatto.Frogatto | not known | none | 2 MB | ~/.var/app/com.frogatto.Frogatto/.frogatto (persist) | none |
| com.geekbench.Geekbench6 | not known | none | 40 KB | none | none |
| com.geekbench.Geekbench7 | yes | none | 41 KB | none | none |
| com.geeks3d.furmark | not known | none | 2 MB | none | none |
| com.georgefb.mangareader | yes | none | 77 KB | whole home (home) | none |
| com.georgefb.quickaccess | yes | none | 76 KB | whole home (host) | none |
| com.gesturedevelop.AirSQLiteManager | yes | none | 41 KB | none | none |
| com.getmailspring.Mailspring | not known | none | 4 MB | none | none |
| com.getpostman.Postman | not known | `~/.pki` (64 KB)<br>`~/Postman` (0 B) | 6 MB | whole home (home) | none |
| com.giadamusic.Giada | not known | none | 355 KB | whole home (home) | none |
| com.gitbutler.gitbutler | not known | none | 2 MB | whole home (host) | none |
| com.gitfiend.GitFiend | yes | `~/.pki` (64 KB) | 3 MB | whole home (home) | none |
| com.github.ADBeveridge.Raider | not known | none | 2 MB | none | none |
| com.github.Alcaro.Flips | not known | none | 44 KB | whole home (home) | none |
| com.github.AlizaMedicalImaging.AlizaMS | not known | none | 2 MB | whole home (home) | none |
| com.github.AmatCoder.mednaffe | not known | `~/.mednafen` (637 KB) | 266 KB | whole home (home) | none |
| com.github.Anuken.Mindustry | not known | none | 30 MB | none | none |
| com.github.Bleuzen.FFaudioConverter | not known | none | 304 KB | whole home (host) | none |
| com.github.Darazaki.Spedread | not known | none | 2 MB | none | none |
| com.github.Flacon | not known | none | 77 KB | whole home (home) | none |
| com.github.IsmaelMartinez.teams_for_linux | not known | none | 6 MB | whole home (home) | none |
| com.github.KRTirtho.Spotube | not known | none | 2 MB | none | none |
| com.github.LongSoft.UEFITool | not known | none | 76 KB | none | none |
| com.github.Matoking.protontricks | not known | none | 82 KB | ~/.var/app/com.valvesoftware.Steam<br>~/.local/share/Steam<br>~/snap/steam<br>~/.snap/data/steam<br>~/.steam | ~/.var/app/com.valvesoftware.Steam<br>~/.local/share/Steam<br>~/snap/steam<br>~/.snap/data/steam<br>~/.steam |
| com.github.Murmele.Gittyup | not known | none | 76 KB | whole home (home) | none |
| com.github.PintaProject.Pinta | not known | none | 2 MB | none | none |
| com.github.PopoutApps.popout3d | not known | none | 2 MB | whole home (home) | none |
| com.github.Rosalie241.RMG | not known | none | 311 KB | none | none |
| com.github.Xenoveritas.abuse | not known | none | 40 KB | ~/.var/app/com.github.Xenoveritas.abuse/.abuse (persist) | none |
| com.github._0negal.Viper | yes | `~/.pki` (64 KB) | 9 MB | ~/.var/app/com.valvesoftware.Steam<br>whole home (home) | ~/.var/app/com.valvesoftware.Steam |
| com.github._4lex4.ScanTailor-Advanced | not known | none | 64 KB | whole home (host) | none |
| com.github.afrantzis.Bless | not known | none | 47 KB | whole home (home) | none |
| com.github.aharotias2.parapara | yes | none | 45 KB | whole home (home) | none |
| com.github.ahrm.sioyek | not known | none | 2 MB | ~/.config/sioyek | ~/.config/sioyek |
| com.github.alainm23.byte | not known | none | 3 MB | whole home (home) | none |
| com.github.arminstraub.krop | yes | none | 77 KB | none | none |
| com.github.artemanufrij.playmymusic | not known | none | 4 MB | whole home (host) | none |
| com.github.artemanufrij.playmyvideos | not known | none | 4 MB | none | none |
| com.github.artemanufrij.regextester | yes | none | 42 KB | none | none |
| com.github.avojak.paint-spill | yes | none | 44 KB | none | none |
| com.github.avojak.warble | yes | none | 2 MB | none | none |
| com.github.birros.WebArchives | yes | none | 2 MB | whole home (home) | none |
| com.github.buddhi1980.mandelbulber2 | not known | `~/.mandelbulber` (366 KB)<br>`~/.mandelbulber_log.txt` (6 KB)<br>`~/mandelbulber` (0 B) | 64 KB | whole home (home)<br>~/.var/app/com.github.buddhi1980.mandelbulber2/.mandelbulber (persist) | none |
| com.github.bvschaik.julius | exited | none | 40 KB | whole home (home) | none |
| com.github.childishgiant.mixer | not known | none | 42 KB | none | none |
| com.github.christianrauch.Jahresarbeit-2003 | yes | none | 2 MB | none | none |
| com.github.cubitect.cubiomes-viewer | not known | none | 63 KB | none | none |
| com.github.d4nj1.tlpui | not known | none | 45 KB | none | none |
| com.github.dahenson.agenda | yes | none | 42 KB | none | none |
| com.github.dail8859.NotepadNext | not known | none | 47 KB | whole home (home) | none |
| com.github.debauchee.barrier | not known | none | 65 KB | none | none |
| com.github.dimkr.gplaces | exited | none | 41 KB | none | none |
| com.github.donadigo.appeditor | not known | none | 41 KB | ~/.local/share/applications | ~/.local/share/applications |
| com.github.dynobo.normcap | not known | none | 4 MB | none | none |
| com.github.edenalencar.identifications | yes | none | 45 KB | none | none |
| com.github.emmanueltouzery.cigale | yes | `~/.cigale` (0 B) | 41 KB | whole home (home) | none |
| com.github.emmanueltouzery.projectpad | yes | none | 2 MB | none | none |
| com.github.fabiocolacio.marker | not known | none | 2 MB | whole home (home) | none |
| com.github.finefindus.eyedropper | not known | none | 2 MB | none | none |
| com.github.flxzt.rnote | not known | none | 2 MB | none | none |
| com.github.fontmatrix.Fontmatrix | not known | `~/.config/fontconfig` (0 B), empty, made by Flatpak at start | 493 KB | ~/.local/share/fonts<br>~/.config/fontconfig<br>~/.var/app/com.github.fontmatrix.Fontmatrix/.Fontmatrix (persist) | ~/.local/share/fonts |
| com.github.gabutakut.gabutdm | not known | none | 2 MB | none | none |
| com.github.geigi.cozy | not known | `~/Audiobooks` (0 B) | 4 MB | whole home (host) | none |
| com.github.gijsgoudzwaard.image-optimizer | not known | none | 2 MB | none | none |
| com.github.git_cola.git-cola | not known | none | 77 KB | whole home (home) | none |
| com.github.gmg137.netease-cloud-music-gtk | not known | none | 6 MB | ~/.lyrics | ~/.lyrics |
| com.github.gpuvis.Gpuvis | yes | none | 2 MB | none | none |
| com.github.gyunaev.spivak | yes | none | 88 KB | none | none |
| com.github.hluk.copyq | not known | none | 79 KB | none | none |
| com.github.hopsan.Hopsan | yes | `~/Documents/Hopsan` (0 B) | 63 KB | whole home (home) | none |
| com.github.hugolabe.Wike | not known | none | 2 MB | none | none |
| com.github.huluti.Coulr | not known | none | 2 MB | none | none |
| com.github.huluti.Curtail | not known | none | 2 MB | whole home (home) | none |
| com.github.ilai_deutel.kibi | exited | none | 40 KB | whole home (host) | none |
| com.github.iortcw.iortcw | not known | none | 41 KB | none | none |
| com.github.iwalton3.jellyfin-mpv-shim | not known | none | 2 MB | none | none |
| com.github.jeromerobert.pdfarranger | not known | none | 45 KB | whole home (host) | none |
| com.github.jkotra.eovpn | not known | `~/.cert` (0 B), empty, made by Flatpak at start | 2 MB | ~/.cert | none |
| com.github.jkotra.unlockr | yes | none | 2 MB | none | none |
| com.github.jmlich.geotagging | yes | `~/.pki` (64 KB) | 2 MB | whole home (home) | none |
| com.github.jms55.Sandbox | not known | none | 2 MB | none | none |
| com.github.johnfactotum.Foliate | not known | none | 2 MB | none | none |
| com.github.johnfactotum.QuickLookup | not known | none | 2 MB | none | none |
| com.github.joseexposito.touche | not known | none | 2 MB | ~/.config | ~/.config |
| com.github.juzzlin.DustRacing2D | not known | none | 2 MB | none | none |
| com.github.k4zmu2a.spacecadetpinball | not known | none | 41 KB | none | none |
| com.github.kalibari.audok | yes | none | 4 MB | none | none |
| com.github.keriew.augustus | not known | none | 40 KB | none | none |
| com.github.kmwallio.thiefmd | yes | none | 2 MB | whole home (home) | none |
| com.github.lachhebo.Gabtag | yes | none | 2 MB | whole home (home) | none |
| com.github.libresprite.LibreSprite | not known | none | 2 MB | whole home (home) | none |
| com.github.lxgr_linux.pokete | exited | none | 40 KB | none | none |
| com.github.makhber.Makhber | yes | none | 64 KB | whole home (home) | none |
| com.github.maoschanz.DynamicWallpaperEditor | not known | none | 46 KB | none | none |
| com.github.maoschanz.drawing | not known | none | 45 KB | none | none |
| com.github.marhkb.Pods | not known | none | 2 MB | none | none |
| com.github.marktext.marktext | not known | none | 4 MB | whole home (home) | none |
| com.github.mgropp.PdfJumbler | not known | `~/.java` (20 KB) | 41 KB | whole home (home)<br>~/.var/app/com.github.mgropp.PdfJumbler/.java (persist) | none |
| com.github.mikacousin.olc | yes | none | 46 KB | none | none |
| com.github.mtkennerly.ludusavi | not known | none | 2 MB | whole home (home)<br>~/.var/app<br>~/.var/app/net.lutris.Lutris<br>~/.var/app/com.heroicgameslauncher.hgl<br>~/.var/app/com.valvesoftware.Steam | ~/.var/app<br>~/.var/app/net.lutris.Lutris<br>~/.var/app/com.heroicgameslauncher.hgl<br>~/.var/app/com.valvesoftware.Steam |
| com.github.muriloventuroso.givemelyrics | yes | none | 42 KB | none | none |
| com.github.muriloventuroso.pdftricks | not known | none | 42 KB | none | none |
| com.github.naaando.lyrics | yes | none | 40 KB | none | none |
| com.github.neithern.g4music | not known | none | 4 MB | none | none |
| com.github.nihui.waifu2x-ncnn-vulkan | exited | none | 40 KB | whole home (host) | none |
| com.github.nrittsti.NTag | not known | none | 2 MB | none | none |
| com.github.ojubaorg.Othman | yes | none | 56 KB | none | none |
| com.github.opentyrian.OpenTyrian | not known | none | 2 MB | ~/.var/app/com.github.opentyrian.OpenTyrian/.opentyrian (persist) | none |
| com.github.optyfr.JRomManager | exited | none | 40 KB | ~/.var/app/com.github.optyfr.JRomManager/.jrommanager (persist) | none |
| com.github.paolostivanin.OTPClient | not known | none | 2 MB | none | none |
| com.github.philip_scott.spice-up | yes | none | 42 KB | whole home (home) | none |
| com.github.polymeilex.neothesia | not known | none | 2 MB | none | none |
| com.github.powertab.powertabeditor | yes | none | 77 KB | none | none |
| com.github.qarmin.czkawka | not known | none | 2 MB | whole home (host) | none |
| com.github.qarmin.szyszka | yes | none | 2 MB | whole home (home) | none |
| com.github.rafostar.Clapper | not known | none | 4 MB | none | none |
| com.github.raibtoffoletto.litteris | yes | none | 70 KB | none | none |
| com.github.ransome1.sleek | yes | none | 4 MB | none | none |
| com.github.reds.LogisimEvolution | not known | `~/.java` (20 KB) | 40 KB | whole home (home)<br>~/.var/app/com.github.reds.LogisimEvolution/.java (persist) | none |
| com.github.reduz.ChibiTracker | exited | `~/.chibi` (0 B) | 2 MB | whole home (home) | none |
| com.github.rkoesters.xkcd-gtk | not known | none | 3 MB | none | none |
| com.github.robertsanseries.ciano | not known | none | 42 KB | whole home (home) | none |
| com.github.rogercrocker.badabib | yes | none | 2 MB | whole home (home) | none |
| com.github.ryanakca.slingshot | yes | none | 2 MB | none | none |
| com.github.ryonakano.konbucase | yes | none | 2 MB | none | none |
| com.github.ryonakano.pinit | not known | none | 2 MB | whole home (home) | none |
| com.github.ryonakano.reco | not known | none | 4 MB | whole home (home) | none |
| com.github.sakya.corechess | not known | none | 2 MB | none | none |
| com.github.scrivanolabs.scrivano | not known | none | 2 MB | none | none |
| com.github.sdv43.whaler | not known | none | 46 KB | none | none |
| com.github.shonumi.gbe-plus | not known | none | 3 MB | whole home (home) | none |
| com.github.sixpounder.GameOfLife | not known | none | 2 MB | none | none |
| com.github.skylot.jadx | not known | `~/.java` (20 KB) | 41 KB | whole home (home) | none |
| com.github.subhadeepjasu.pebbles | yes | none | 2 MB | none | none |
| com.github.taiko2k.avvie | not known | none | 2 MB | none | none |
| com.github.taiko2k.tauonmb | not known | none | 2 MB | none | none |
| com.github.tchx84.Flatseal | not known | none | 2 MB | ~/.local/share/flatpak/overrides | ~/.local/share/flatpak/overrides |
| com.github.tenderowl.frog | not known | none | 18 MB | none | none |
| com.github.tenderowl.norka | yes | none | 88 KB | whole home (home) | none |
| com.github.tmewett.BrogueCE | yes | none | 2 MB | none | none |
| com.github.unrud.RemoteTouchpad | not known | none | 41 KB | none | none |
| com.github.unrud.VideoDownloader | not known | none | 2 MB | none | none |
| com.github.unrud.djpdf | not known | none | 78 KB | none | none |
| com.github.utsushi.Utsushi | not known | none | 43 KB | none | none |
| com.github.varnholt.dynablaster_revenge | yes | none | 2 MB | none | none |
| com.github.vikdevelop.timer | not known | none | 2 MB | none | none |
| com.github.vkohaupt.vokoscreenNG | not known | none | 4 MB | whole home (home) | none |
| com.github.vladimiry.ElectronMail | not known | none | 2 MB | none | none |
| com.github.weclaw1.ImageRoll | yes | none | 2 MB | whole home (home) | none |
| com.github.wwmm.easyeffects | not known | none | 78 KB | none | none |
| com.github.wwmm.pulseeffects | not known | none | 42 KB | none | none |
| com.github.xournalpp.xournalpp | not known | none | 57 KB | whole home (host)<br>~/.var/app/com.github.xournalpp.xournalpp/.xournalpp (persist) | none |
| com.github.yucefsourani.albasheer-electronic-quran-browser | yes | none | 4 MB | none | none |
| com.github.z.Cumulonimbus | yes | none | 4 MB | none | none |
| com.github.zocker_160.SyncThingy | not known | none | 115 KB | whole home (host) | none |
| com.github.ztefn.haguichi | not known | none | 2 MB | none | none |
| com.gitlab.ColinDuquesnoy.MellowPlayer | yes | none | 3 MB | none | none |
| com.gitlab.adnan338.Nixwriter | not known | none | 41 KB | none | none |
| com.gitlab.azymohliad.Qwertone | not known | none | 40 KB | none | none |
| com.gitlab.bitseater.meteo | not known | none | 2 MB | none | none |
| com.gitlab.coringao.JAG | exited | none | 63 KB | ~/.var/app/com.gitlab.coringao.JAG/.jag (persist) | none |
| com.gitlab.coringao.cavestory-nx | not known | none | 41 KB | none | none |
| com.gitlab.cutecom.cutecom | not known | none | 64 KB | whole home (home) | none |
| com.gitlab.guillermop.MasterKey | yes | none | 2 MB | none | none |
| com.gitlab.j0chn.nextcloud_password_client | yes | none | 2 MB | none | none |
| com.gitlab.tipp10.tipp10 | not known | none | 8 MB | none | none |
| com.glitchedpolygons.Argon2GUI | yes | none | 77 KB | none | none |
| com.glitchedpolygons.l8w8jwtgui | yes | none | 77 KB | none | none |
| com.gluonhq.SceneBuilder | not known | `~/.java` (2 KB)<br>`~/.scenebuilder` (241 B) | 2 MB | whole home (home)<br>~/.var/app/com.gluonhq.SceneBuilder/.scenebuilder (persist) | none |
| com.google.AndroidStudio | not known | `~/.android` (214 B)<br>`~/.java` (20 KB) | 224 MB | whole home (home) | none |
| com.google.Chrome | not known | none | 6 MB | ~/.config/kioslaverc | ~/.config/kioslaverc |
| com.google.ChromeDev | not known | none | 6 MB | ~/.config/kioslaverc | ~/.config/kioslaverc |
| com.google.EarthPro | not known | none | 2 MB | ~/.var/app/com.google.EarthPro/.googleearth (persist) | none |
| com.gooseberrydevelopment.pinepods | yes | none | 2 MB | none | none |
| com.gopeed.Gopeed | not known | none | 11 MB | none | none |
| com.gtask_for_desktop.GTaskForDesktop | yes | none | 2 MB | none | none |
| com.hamrick.VueScan | not known | none | 50 KB | ~/.var/app/com.hamrick.VueScan/. (persist)<br>~/.var/app/com.hamrick.VueScan/.vuescan (persist) | none |
| com.hannes_campidell.MelodicMix | not known | none | 78 KB | none | none |
| com.helix_editor.Helix | not known | none | 74 KB | whole home (host) | none |
| com.heroicgameslauncher.hgl | not known | `~/Games` (0 B), empty, made by Flatpak at start | 11 MB | ~/.local/share/applications<br>~/.local/share/lutris<br>~/.steam/steam<br>~/Games/Heroic<br>~/.var/app/com.valvesoftware.Steam<br>~/.local/share/umu<br>~/.steam<br>~/.var/app/com.heroicgameslauncher.hgl/. (persist) | ~/.local/share/applications<br>~/.local/share/lutris<br>~/.steam/steam<br>~/.var/app/com.valvesoftware.Steam<br>~/.local/share/umu<br>~/.steam |
| com.holypangolin.Animatch | exited | none | 43 KB | none | none |
| com.hoptodesk.HopToDesk | not known | none | 2 MB | whole home (home) | none |
| com.hostbuf.FinalShell | yes | `~/.finalshell` (675 KB)<br>`~/.java` (21 KB) | 97 KB | whole home (home) | none |
| com.howlingmoonsoftware.CrayonBall | exited | none | 2 MB | none | none |
| com.hperrin.StreamOverlay | yes | none | 4 MB | none | none |
| com.hylianmodding.modloader64 | yes | none | 172 MB | none | none |
| com.icanblink.blink | yes | none | 2 MB | ~/.var/app/com.icanblink.blink/.blink (persist) | none |
| com.iche2.fileshows | yes | none | 2 MB | none | none |
| com.iche2.gai | not known | none | 2 MB | none | none |
| com.icons8.Lunacy | not known | none | 3 MB | ~/.local/share/Icons8<br>~/.var/app/com.icons8.Lunacy/.local/share/Icons8 (persist) | ~/.local/share/Icons8 |
| com.identicalsoftware.anagramarama | exited | none | 42 KB | none | none |
| com.indomitusgroup.indiaccounting | yes | none | 8 MB | none | none |
| com.indomitusgroup.indidatabase | not known | none | 3 MB | none | none |
| com.indomitusgroup.indipdf | not known | none | 113 KB | none | none |
| com.infinipaint.infinipaint | not known | none | 2 MB | none | none |
| com.infochunk.OpenMadoola | yes | none | 40 KB | none | none |
| com.inform7.IDE | yes | `~/Inform` (2 MB) | 46 KB | whole home (home)<br>~/Inform | none |
| com.inklestudios.Inky | yes | none | 4 MB | whole home (home) | none |
| com.inochi2d.inochi-creator | not known | none | 2 MB | whole home (host) | none |
| com.inochi2d.inochi-session | not known | none | 2 MB | whole home (home) | none |
| com.interversehq.qView | not known | none | 303 KB | whole home (host) | none |
| com.inventwithpython.flippy | yes | none | 2 MB | none | none |
| com.invoiceninja.InvoiceNinja | not known | none | 2 MB | none | none |
| com.irealpro.irealpro | yes | none | 4 MB | none | none |
| com.itextpdf.RUPS | yes | none | 60 KB | ~/Projects<br>~/.var/app/com.itextpdf.RUPS/.java (persist) | ~/Projects |
| com.jaquadro.NBTExplorer | not known | none | 42 KB | whole home (home) | none |
| com.jeffser.Alpaca | not known | none | 4 MB | none | none |
| com.jeffser.Nocturne | not known | none | 4 MB | none | none |
| com.jeffser.Pigment | not known | none | 2 MB | none | none |
| com.jeffser.Popcorn | not known | none | 4 MB | none | none |
| com.jetbrains.CLion | not known | `~/.java` (20 KB) | 371 MB | whole home (host) | none |
| com.jetbrains.DataGrip | not known | `~/.java` (20 KB) | 390 MB | whole home (host) | none |
| com.jetbrains.GoLand | not known | `~/.java` (20 KB) | 394 MB | whole home (host) | none |
| com.jetbrains.IntelliJ-IDEA-Community | not known | `~/.java` (20 KB) | 235 MB | whole home (home) | none |
| com.jetbrains.IntelliJ-IDEA-Ultimate | not known | `~/.java` (20 KB) | 394 MB | whole home (home) | none |
| com.jetbrains.PhpStorm | not known | `~/.java` (20 KB) | 395 MB | whole home (home) | none |
| com.jetbrains.PyCharm-Community | not known | `~/.java` (20 KB) | 236 MB | whole home (home) | none |
| com.jetbrains.PyCharm-Professional | not known | `~/.java` (20 KB) | 394 MB | whole home (home) | none |
| com.jetbrains.Rider | not known | `~/.java` (21 KB) | 263 MB | whole home (host) | none |
| com.jetbrains.RubyMine | yes | `~/.java` (20 KB) | 394 MB | whole home (host) | none |
| com.jetbrains.RustRover | not known | `~/.java` (20 KB) | 394 MB | whole home (host) | none |
| com.jetbrains.WebStorm | not known | `~/.java` (20 KB) | 394 MB | whole home (home) | none |
| com.jetpackduba.Gitnuro | not known | `~/.skiko` (19 MB) | 7 MB | whole home (host) | none |
| com.jgraph.drawio.desktop | not known | none | 4 MB | whole home (home) | none |
| com.jiosphere.JioSphere | yes | none | 5 MB | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons<br>~/.var/app/com.jiosphere.JioSphere/.pki (persist) | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons |
| com.jovial.jrpn15 | yes | none | 2 MB | none | none |
| com.jovial.jrpn16 | yes | none | 2 MB | none | none |
| com.jpexs.decompiler.flash | not known | `~/.java` (18 KB) | 266 KB | whole home (home) | none |
| com.js8call.JS8Call | yes | none | 64 KB | none | none |
| com.jwestall.Forecast | not known | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| com.k0vcz.Artemis | yes | none | 2 MB | none | none |
| com.kalbareader.Kalba | yes | none | 2 MB | none | none |
| com.kaniansky.Tunneler | yes | none | 3 MB | none | none |
| com.kavilgroup.gelectrical | yes | none | 107 KB | whole home (host) | none |
| com.kavilgroup.gestimator | yes | none | 2 MB | none | none |
| com.keepsolid.VpnUnlimited | not known | none | 3 MB | none | none |
| com.kgurgul.cpuinfo | not known | none | 40 KB | none | none |
| com.kjxbyz.PicGuard | yes | none | 2 MB | none | none |
| com.kjxbyz.PicGuardPro | yes | none | 2 MB | none | none |
| com.konstantintutsch.Lock | yes | `~/.gnupg` (0 B), empty, made by Flatpak at start | 2 MB | ~/.gnupg | none |
| com.krioltech.fnmap | not known | none | 2 MB | none | none |
| com.kristianduske.TrenchBroom | yes | `~/.TrenchBroom` (0 B) | 2 MB | whole home (host) | none |
| com.ktechpit.colorsmith | not known | none | 76 KB | none | none |
| com.ktechpit.colorwall | not known | none | 0 B | none | none |
| com.ktechpit.formatfactory | not known | none | 78 KB | none | none |
| com.ktechpit.glate | not known | none | 2 MB | none | none |
| com.ktechpit.hungrysnake | not known | none | 2 MB | none | none |
| com.ktechpit.omnidict | not known | none | 377 KB | none | none |
| com.ktechpit.orion | not known | none | 4 MB | none | none |
| com.ktechpit.pixelbatch | yes | none | 63 KB | none | none |
| com.ktechpit.pixelfx | not known | none | 307 KB | none | none |
| com.ktechpit.red | not known | none | 4 MB | none | none |
| com.ktechpit.torrhunt | not known | none | 306 KB | none | none |
| com.ktechpit.typingtutor | not known | none | 3 MB | none | none |
| com.ktechpit.ultimate-media-downloader | not known | none | 2 MB | none | none |
| com.ktechpit.whatsie | not known | none | 4 MB | none | none |
| com.ktechpit.wonderwall | not known | none | 4 MB | none | none |
| com.kymorphia.Daphne | yes | none | 4 MB | none | none |
| com.lablicate.OpenChrom | yes | none | 45 KB | ~/.var/app/com.lablicate.OpenChrom/.openchrom (persist)<br>~/.var/app/com.lablicate.OpenChrom/.eclipse/org.eclipse.swtchart.extensions (persist) | none |
| com.leinardi.gst | not known | none | 58 KB | none | none |
| com.leinardi.gx52 | yes | none | 2 MB | none | none |
| com.lixgame.Lix | yes | none | 2 MB | none | none |
| com.locomalito.abbayedesmorts | yes | none | 2 MB | none | none |
| com.logseq.Logseq | not known | `~/.logseq` (640 B)<br>`~/.pki` (64 KB) | 4 MB | whole home (home)<br>~/.var/app/com.logseq.Logseq/~/.ssh (persist) | none |
| com.longbridgeapp.LongbridgePro | yes | none | 2 MB | none | none |
| com.lowfuelmotorsport.LFMApp | exited | none | 4 MB | ~/.var/app/com.valvesoftware.Steam<br>~/.steam<br>~/.local/share/Steam | ~/.var/app/com.valvesoftware.Steam<br>~/.steam<br>~/.local/share/Steam |
| com.luigi311.fitness-tracker | yes | none | 2 MB | none | none |
| com.lumarcgames.miniball | yes | none | 3 MB | none | none |
| com.lunarclient.LunarClient | not known | none | 4 MB | ~/.var/app/com.lunarclient.LunarClient/.minecraft (persist)<br>~/.var/app/com.lunarclient.LunarClient/.lunarclient (persist)<br>~/.var/app/com.lunarclient.LunarClient/.java (persist) | none |
| com.lynnmichaelmartin.TimeTracker | yes | none | 2 MB | whole home (home) | none |
| com.makemkv.MakeMKV | not known | `~/.MakeMKV` (2 KB) | 64 KB | ~/.MakeMKV | none |
| com.maplerain.telsis_translator_flutter | yes | none | 2 MB | none | none |
| com.mardojai.DiccionarioLengua | yes | none | 2 MB | none | none |
| com.mardojai.ForgeSparks | yes | none | 2 MB | none | none |
| com.markdeepwell.GitY | yes | none | 2 MB | none | none |
| com.markopejic.downloader | not known | none | 3 MB | none | none |
| com.markwyner.ratio | yes | none | 2 MB | none | none |
| com.mastermindzh.tidal-hifi | not known | none | 46 MB | none | none |
| com.mastropaolo.www.tabela | yes | none | 2 MB | none | none |
| com.mattermost.Desktop | not known | none | 42 KB | whole home (home) | none |
| com.matthiasn.lotti | not known | none | 6 MB | none | none |
| com.mattjakeman.ExtensionManager | not known | none | 2 MB | ~/.local/share/gnome-shell/extensions | ~/.local/share/gnome-shell/extensions |
| com.maxint.maxint | yes | none | 2 MB | none | none |
| com.maxint.work | yes | none | 142 MB | none | none |
| com.mediahuman.LyricsFinder | yes | none | 2 MB | none | none |
| com.meetfranz.Franz | not known | none | 4 MB | none | none |
| com.microsoft.AzureStorageExplorer | not known | none | 4 MB | ~/.var/app/com.microsoft.AzureStorageExplorer/.IdentityService (persist)<br>~/.var/app/com.microsoft.AzureStorageExplorer/ScriptedHost (persist) | none |
| com.microsoft.Edge | not known | none | 39 MB | ~/.local/share/applications<br>~/.local/share/icons<br>~/.config/kioslaverc<br>~/.var/app/com.microsoft.Edge/.pki (persist) | ~/.local/share/applications<br>~/.local/share/icons<br>~/.config/kioslaverc |
| com.mikrotik.WinBox | not known | none | 2 MB | whole home (home) | none |
| com.mind_elixir.MindElixir | yes | none | 3 MB | none | none |
| com.moddb.TotalChaos | not known | none | 4 MB | none | none |
| com.moddb.TotalChaosRetro | not known | none | 3 MB | none | none |
| com.modrinth.ModrinthApp | not known | none | 6 MB | none | none |
| com.mojang.Minecraft | not known | none | 533 MB | ~/.var/app/com.mojang.Minecraft/.minecraft (persist) | none |
| com.mongodb.Compass | not known | `~/.mongodb` (3 KB) | 4 MB | whole home (home) | none |
| com.moonlight_stream.Moonlight | not known | none | 2 MB | none | none |
| com.moulberry.PandoraLauncher | not known | none | 2 MB | none | none |
| com.mtkennerly.madamiru | yes | none | 2 MB | whole home (home) | none |
| com.musixmatch.Musixmatch | yes | none | 3 MB | none | none |
| com.naps2.Naps2 | not known | none | 42 KB | none | none |
| com.narroria.Narroria | yes | none | 4 MB | none | none |
| com.neatdecisions.Detwinner | not known | none | 43 KB | whole home (host) | none |
| com.nedrichards.octopusagile | yes | none | 2 MB | none | none |
| com.neosubhamoy.neodlp | not known | none | 35 MB | none | none |
| com.neoutils.NeoRegex | exited | `~/.java` (0 B) | 39 KB | whole home (home) | none |
| com.netxms.NetXMSClient | yes | none | 1 MB | ~/.var/app/com.netxms.NetXMSClient/.nxmc4 (persist)<br>~/.var/app/com.netxms.NetXMSClient/.swt (persist) | none |
| com.netxms.NetXMSClient50 | yes | none | 90 KB | ~/.var/app/com.netxms.NetXMSClient50/.nxmc4 (persist) | none |
| com.netxms.NetXMSClient51 | yes | none | 62 KB | ~/.var/app/com.netxms.NetXMSClient51/.nxmc4 (persist) | none |
| com.netxms.NetXMSClient52 | yes | none | 62 KB | ~/.var/app/com.netxms.NetXMSClient52/.nxmc4 (persist) | none |
| com.netxms.NetXMSClient60 | yes | none | 1 MB | ~/.var/app/com.netxms.NetXMSClient60/.nxmc4 (persist)<br>~/.var/app/com.netxms.NetXMSClient60/.swt (persist) | none |
| com.netxms.NetXMSClient61 | yes | none | 1 MB | ~/.var/app/com.netxms.NetXMSClient61/.nxmc4 (persist)<br>~/.var/app/com.netxms.NetXMSClient61/.swt (persist) | none |
| com.netxms.NetXMSClient62 | yes | none | 1 MB | ~/.var/app/com.netxms.NetXMSClient62/.nxmc4 (persist)<br>~/.var/app/com.netxms.NetXMSClient62/.swt (persist) | none |
| com.nextcloud.desktopclient.nextcloud | not known | none | 2 MB | whole home (host) | none |
| com.nickgirga.webready | yes | none | 44 KB | whole home (home) | none |
| com.nitrokey.nitrokey-app | yes | none | 64 KB | whole home (host) | none |
| com.nitrokey.nitrokey-app2 | not known | none | 76 KB | none | none |
| com.nomachine.nxplayer | not known | `~/.nx` (219 KB) | 41 KB | ~/.nx | none |
| com.nonpolynomial.intiface_central | not known | none | 2 MB | none | none |
| com.notepadqq.Notepadqq | not known | none | 2 MB | whole home (home) | none |
| com.notesnook.Notesnook | not known | none | 5 MB | none | none |
| com.notion.app.desktop.notion | not known | none | 6 MB | none | none |
| com.ntrack.n-track | not known | `~/Music/n-Track` (0 B) | 2 MB | whole home (home) | none |
| com.nuclearplayer.Nuclear | not known | none | 95 MB | none | none |
| com.obsproject.Studio | not known | none | 2 MB | whole home (host) | none |
| com.odnoyko.valot | not known | none | 2 MB | none | none |
| com.okta.developer.CLI | exited | none | 73 KB | whole home (host) | none |
| com.one_ware.OneWare | not known | `~/OneWareStudio` (3 KB) | 2 MB | whole home (home) | none |
| com.onekeepass.OneKeePass | not known | `~/.config/BraveSoftware` (0 B), empty, made by Flatpak at start<br>`~/.config/google-chrome` (0 B), empty, made by Flatpak at start<br>`~/.mozilla` (0 B), empty, made by Flatpak at start | 60 KB | ~/.config/google-chrome/NativeMessagingHosts<br>~/.mozilla/native-messaging-hosts<br>~/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts | none |
| com.onepassword.OnePassword | not known | none | 16 MB | none | none |
| com.openamity.OpenAmity | not known | `~/.cache/chroma` (87 MB)<br>`~/.mempalace` (14 B) | 1 MB | whole home (home) | none |
| com.openterface.openterfaceQT | yes | none | 3 MB | none | none |
| com.openutau.OpenUtau | not known | none | 2 MB | none | none |
| com.openwall.John | not known | `~/.john` (0 B) | 39 KB | whole home (home) | none |
| com.openwebui.open-webui | not known | none | 4 MB | none | none |
| com.opera.Opera | not known | none | 71 MB | ~/.local/share/applications<br>~/.config/kioslaverc<br>~/.local/share/icons<br>~/.var/app/com.opera.Opera/.pki (persist) | ~/.local/share/applications<br>~/.config/kioslaverc<br>~/.local/share/icons |
| com.opera.opera-gx | not known | none | 75 MB | ~/.config/kioslaverc<br>~/.var/app/com.opera.opera-gx/.pki (persist) | ~/.config/kioslaverc |
| com.oppzippy.OpenSCQ30 | not known | none | 2 MB | none | none |
| com.orama_interactive.Pixelorama | not known | none | 3 MB | whole home (home) | none |
| com.orcaslicer.OrcaSlicer | not known | none | 15 MB | whole home (home) | none |
| com.outerwildsmods.owmods_gui | not known | none | 2 MB | ~/.steam/steam/steamapps/common/Outer Wilds<br>~/Games/Heroic/OuterWilds<br>~/.var/app/com.valvesoftware.Steam/.local/share/OuterWildsModManager<br>~/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/common/Outer Wilds<br>~/.local/share/OuterWildsModManager | ~/.steam/steam/steamapps/common/Outer Wilds<br>~/Games/Heroic/OuterWilds<br>~/.var/app/com.valvesoftware.Steam/.local/share/OuterWildsModManager<br>~/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/common/Outer Wilds<br>~/.local/share/OuterWildsModManager |
| com.overwolf.curseforge | not known | none | 5 MB | none | none |
| com.oyajun.ColorCode | not known | none | 2 MB | none | none |
| com.ozmartians.VidCutter | not known | none | 64 KB | whole home (host) | none |
| com.p1security.diagng | yes | none | 2 MB | ~/.local/lib/wireshark/plugins | ~/.local/lib/wireshark/plugins |
| com.parsecgaming.parsec | not known | none | 40 KB | ~/.var/app/com.parsecgaming.parsec/. (persist) | none |
| com.pikatorrent.PikaTorrent | not known | none | 2 MB | none | none |
| com.pinegrow.Pinegrow | yes | `~/.pki` (64 KB) | 6 MB | whole home (home) | none |
| com.play0ad.zeroad | not known | none | 2 MB | none | none |
| com.playonlinux.PlayOnLinux4 | not known | none | 47 KB | whole home (host) | none |
| com.plexamp.Plexamp | not known | none | 4 MB | none | none |
| com.pojtinger.felicitas.Multiplex | exited | none | 2 MB | none | none |
| com.pojtinger.felicitas.Sessions | not known | none | 45 KB | none | none |
| com.pokemmo.PokeMMO | not known | none | 1 MB | none | none |
| com.polydez.KeyVault | yes | none | 2 MB | none | none |
| com.polyphone_soundfonts.polyphone | not known | none | 77 KB | whole home (home) | none |
| com.popcornfx.PopcornFXEditor | yes | none | 2 MB | whole home (host) | none |
| com.poppingmoon.aria | yes | none | 2 MB | none | none |
| com.poweriso.PowerISO | not known | none | 42 KB | whole home (home) | none |
| com.pragmar.interrobot | yes | none | 2 MB | none | none |
| com.prof18.feedflow | not known | none | 2 MB | none | none |
| com.projecthawkthorne.Hawkthorne | yes | none | 2 MB | none | none |
| com.protonvpn.www | not known | `~/.cert` (0 B), empty, made by Flatpak at start | 2 MB | ~/.cert<br>~/.cert/nm-openvpn | ~/.cert/nm-openvpn |
| com.prusa3d.PrusaSlicer | not known | none | 2 MB | whole home (home) | none |
| com.pypyrev.linuxdcpp | yes | `~/.dc++` (1 MB) | 41 KB | whole home (host) | none |
| com.q3rally.Q3Rally | yes | none | 3 MB | ~/.var/app/com.q3rally.Q3Rally/.q3rally (persist) | none |
| com.qq.QQ | not known | none | 3 MB | none | none |
| com.qq.QQmusic | not known | none | 903 KB | none | none |
| com.qzandronum.Q-Zandronum | yes | none | 75 KB | ~/.var/app/com.qzandronum.Q-Zandronum/.config/zandronum (persist)<br>~/.var/app/com.qzandronum.Q-Zandronum/.config/doomseeker (persist) | none |
| com.rabbit_company.passky | not known | none | 2 MB | none | none |
| com.rafaelmardojai.Blanket | not known | none | 4 MB | none | none |
| com.rafaelmardojai.SharePreview | not known | none | 2 MB | none | none |
| com.rafaelmardojai.WebfontKitGenerator | yes | none | 2 MB | none | none |
| com.ranfdev.DistroShelf | not known | none | 2 MB | none | none |
| com.ranfdev.Geopard | yes | none | 2 MB | none | none |
| com.ranfdev.Lobjur | yes | none | 2 MB | none | none |
| com.ranfdev.Notify | not known | none | 2 MB | none | none |
| com.rawtherapee.RawTherapee | not known | none | 51 KB | whole home (home) | none |
| com.rcloneui.RcloneUI | not known | none | 4 MB | none | none |
| com.realm667.Wolfenstein_Blade_of_Agony | not known | none | 3 MB | ~/.var/app/com.realm667.Wolfenstein_Blade_of_Agony/.config/gzdoom (persist) | none |
| com.recisio.karafun-premium | not known | none | 42 KB | none | none |
| com.redis.RedisInsight | not known | `~/.redis-insight` (2 MB) | 4 MB | whole home (home) | none |
| com.remnantsoftheprecursors.ROTP | yes | none | 42 KB | none | none |
| com.remnote.RemNote | not known | `~/remnote` (3 MB) | 4 MB | ~/remnote | none |
| com.reqable.Reqable | yes | none | 2 MB | whole home (home) | none |
| com.retrodev.blastem | not known | none | 41 KB | none | none |
| com.revolutionarygamesstudio.ThriveLauncher | not known | none | 2 MB | none | none |
| com.richwhitehouse.BigPEmu | exited | `~/.bigpemu_userdata` (47 KB) | 2 MB | whole home (home)<br>~/.var/app/com.richwhitehouse.BigPEmu/.bigpemu_userdata (persist) | none |
| com.rioterm.Rio | not known | none | 2 MB | none | none |
| com.rocksandpaper.syndic | yes | none | 2 MB | none | none |
| com.rosegardenmusic.rosegarden | not known | none | 78 KB | whole home (home) | none |
| com.rq3.Reaction | yes | none | 3 MB | ~/.var/app/com.rq3.Reaction/.Reaction (persist) | none |
| com.rtosta.zapzap | not known | none | 7 MB | none | none |
| com.rustdesk.RustDesk | not known | none | 2 MB | whole home (home) | none |
| com.saivert.pwvucontrol | not known | none | 2 MB | none | none |
| com.sayonara_player.Sayonara | not known | none | 120 KB | none | none |
| com.scanoss.sbom-workbench | yes | `~/.pki` (64 KB)<br>`~/.scanoss` (382 B)<br>`~/scanoss-workspace` (20 KB) | 3 MB | whole home (home) | none |
| com.sciactive.QuickDAV | yes | `~/.pki` (64 KB) | 4 MB | whole home (home) | none |
| com.scoutshonour.Digital | yes | `~/.renpy` (626 B) | 77 KB | ~/.renpy | none |
| com.scoutshonour.dtipbijays | yes | `~/.renpy` (8 KB) | 2 MB | ~/.renpy | none |
| com.seafile.Client | not known | `~/Seafile` (0 B), empty, made by Flatpak at start | 79 KB | ~/Seafile<br>~/.var/app/com.seafile.Client/.ccnet (persist) | none |
| com.seal_one.SealOne | yes | none | 42 KB | ~/.var/app/com.seal_one.SealOne/.sealone (persist) | none |
| com.sejda.Sejda | not known | none | 4 MB | ~/.var/app/com.sejda.Sejda/.sejda-desktop (persist)<br>~/.var/app/com.sejda.Sejda/. (persist) | none |
| com.serial_studio.Serial-Studio | not known | none | 2 MB | none | none |
| com.sevenkfans.sevenkaa | yes | none | 2 MB | none | none |
| com.shatteredpixel.shatteredpixeldungeon | not known | none | 2 MB | none | none |
| com.sidevesh.Luminance | not known | none | 2 MB | none | none |
| com.sigil_ebook.Sigil | not known | none | 171 KB | whole home (home) | none |
| com.sigmyne.crush | yes | `~/.java` (19 KB) | 40 KB | whole home (host) | none |
| com.simplenote.Simplenote | not known | none | 2 MB | none | none |
| com.simulide.simulide | not known | none | 64 KB | whole home (home) | none |
| com.simutrans.Simutrans | not known | none | 2 MB | none | none |
| com.sindresorhus.Caprine | not known | none | 2 MB | none | none |
| com.sireliah.Dragit | yes | none | 40 KB | whole home (home) | none |
| com.slack.Slack | not known | none | 4 MB | none | none |
| com.sleepfiles.OSCAR | yes | none | 76 KB | whole home (home) | none |
| com.slugchess.SlugChess | yes | none | 2 MB | none | none |
| com.smasisoftware.smasi | yes | none | 2 MB | none | none |
| com.snekstudio.Snekstudio | not known | none | 1 GB | none | none |
| com.snes9x.Snes9x | not known | none | 2 MB | whole home (home) | none |
| com.solvespace.SolveSpace | not known | none | 2 MB | none | none |
| com.somaxa8.earx | yes | none | 2 MB | none | none |
| com.soulfiremc.soulfire | yes | none | 4 MB | none | none |
| com.spacestation14.Launcher | not known | none | 2 MB | none | none |
| com.spotify.Client | not known | none | 144 MB | none | none |
| com.squidservers.SquidServers | not known | none | 8 MB | none | none |
| com.st.STM32CubeMX | not known | `~/.java` (21 KB)<br>`~/.stm32cubemx` (647 KB)<br>`~/.stmcube` (0 B)<br>`~/.stmcufinder` (156 MB) | 41 KB | whole home (home) | none |
| com.steamgriddb.SGDBoop | not known | none | 40 KB | ~/.var/app/com.valvesoftware.Steam/data/Steam/appcache/librarycache<br>~/.steam/steam/appcache/librarycache<br>~/.steam/steam/userdata<br>~/.var/app/com.valvesoftware.Steam/data/Steam/userdata | ~/.var/app/com.valvesoftware.Steam/data/Steam/appcache/librarycache<br>~/.steam/steam/appcache/librarycache<br>~/.steam/steam/userdata<br>~/.var/app/com.valvesoftware.Steam/data/Steam/userdata |
| com.steamgriddb.steam-rom-manager | not known | none | 4 MB | whole home (host) | none |
| com.stremio.Service | not known | none | 268 KB | ~/.var/app/com.stremio.Service/.stremio-server (persist) | none |
| com.stremio.Stremio | not known | none | 35 MB | ~/.var/app/com.stremio.Stremio/.stremio-server (persist) | none |
| com.strlen.TreeSheets | not known | none | 42 KB | whole home (host) | none |
| com.sublimehq.SublimeText | not known | none | 5 MB | whole home (host) | none |
| com.sublimemerge.App | not known | none | 5 MB | whole home (host) | none |
| com.super_productivity.SuperProductivity | not known | none | 4 MB | none | none |
| com.supermodel3.Supermodel | not known | none | 41 KB | whole home (home)<br>~/.var/app/com.supermodel3.Supermodel/.supermodel (persist) | none |
| com.surfshark.Surfshark | not known | none | 2 MB | none | none |
| com.swarmtunes.Swarmtunes | yes | none | 2 MB | none | none |
| com.sweethome3d.Sweethome3d | not known | `~/.java` (16 KB) | 2 MB | whole home (home) | none |
| com.sweetscape.ZeroOneZeroEditor | yes | none | 40 KB | whole home (home) | none |
| com.synology.SynologyAssistant | not known | none | 74 KB | none | none |
| com.synology.SynologyDrive | not known | `~/.SynologyDrive` (466 MB) | 76 KB | whole home (home)<br>~/.var/app/com.synology.SynologyDrive/.SynologyDrive (persist) | none |
| com.synology.synology-note-station | not known | none | 420 MB | ~/.var/app/com.synology.synology-note-station/.syno_ns_app (persist)<br>~/.var/app/com.synology.synology-note-station/.note_data (persist)<br>~/.var/app/com.synology.synology-note-station/.syno_ns_backup (persist) | none |
| com.syntevo.SmartGit | not known | none | 1 MB | whole home (home) | none |
| com.system76.Popsicle | not known | none | 266 KB | none | none |
| com.tdameritrade.ThinkOrSwim | yes | none | 26 MB | ~/.var/app/com.tdameritrade.ThinkOrSwim/.thinkorswim (persist)<br>~/.var/app/com.tdameritrade.ThinkOrSwim/thinkorswim (persist) | none |
| com.teamspeak.TeamSpeak3 | not known | none | 2 MB | ~/.var/app/com.teamspeak.TeamSpeak3/.ts3client (persist) | none |
| com.teeworlds.Teeworlds | not known | none | 2 MB | ~/.var/app/com.teeworlds.Teeworlds/.teeworlds (persist) | none |
| com.tencent.WeChat | not known | none | 4 MB | ~/.var/app/com.tencent.WeChat/.xwechat (persist)<br>~/.var/app/com.tencent.WeChat/xwechat_files (persist) | none |
| com.tencent.wemeet | not known | none | 3 MB | none | none |
| com.tenetcode.LiberDrop | yes | none | 2 MB | none | none |
| com.tercad.fingrom | yes | none | 2 MB | none | none |
| com.tercad.tlum | yes | none | 2 MB | none | none |
| com.termius.Termius | not known | none | 4 MB | none | none |
| com.theappgineer.community_remote | yes | none | 2 MB | none | none |
| com.thebrokenrail.MCPIReborn | not known | none | 2 MB | none | none |
| com.thewavewarden.Odin2 | yes | none | 8 MB | ~/.var/app/com.thewavewarden.Odin2/.local/share/odin2 (persist) | none |
| com.thincast.client | not known | none | 78 KB | none | none |
| com.tic80.TIC_80 | not known | none | 2 MB | whole home (home) | none |
| com.ticktick.TickTick | not known | none | 2 MB | none | none |
| com.timopartl.diarium | not known | none | 2 MB | none | none |
| com.timopartl.workinghours | yes | none | 2 MB | none | none |
| com.todoist.Todoist | not known | none | 4 MB | none | none |
| com.tominlab.wonderpen | not known | none | 7 MB | none | none |
| com.tomjwatson.Emote | not known | none | 2 MB | none | none |
| com.tonikelope.MegaBasterd | not known | none | 242 KB | ~/.var/app/com.tonikelope.MegaBasterd/. (persist) | none |
| com.toolstack.Folio | not known | none | 2 MB | whole home (home) | none |
| com.tradingview.tradingview | not known | none | 4 MB | none | none |
| com.transmissionbt.Transmission-qt | not known | none | 77 KB | whole home (home) | none |
| com.transmissionbt.Transmission | not known | none | 2 MB | whole home (home) | none |
| com.treesy.planter | yes | none | 2 MB | none | none |
| com.trougnouf.Cfait | yes | none | 2 MB | none | none |
| com.trustytodo.trustytodo | yes | none | 2 MB | none | none |
| com.tutanota.Tutanota | not known | none | 4 MB | none | none |
| com.tux4kids.tuxmath | not known | none | 2 MB | ~/.var/app/com.tux4kids.tuxmath/.tuxmath (persist)<br>~/.var/app/com.tux4kids.tuxmath/.t4k_common (persist) | none |
| com.tux4kids.tuxtype | not known | none | 41 KB | none | none |
| com.tuxpusher.TuxPusher | yes | none | 2 MB | none | none |
| com.tuxpusher.TuxPusherAF | yes | none | 2 MB | none | none |
| com.ugetdm.uGet | not known | none | 3 MB | none | none |
| com.ulaa.Ulaa | not known | none | 106 MB | ~/.local/share/applications<br>~/.local/share/icons<br>~/.config/kioslaverc<br>~/.var/app/com.ulaa.Ulaa/.pki (persist) | ~/.local/share/applications<br>~/.local/share/icons<br>~/.config/kioslaverc |
| com.ulduzsoft.Birdtray | not known | none | 76 KB | ~/.thunderbird<br>~/.var/app/org.mozilla.Thunderbird/.thunderbird | ~/.thunderbird<br>~/.var/app/org.mozilla.Thunderbird/.thunderbird |
| com.ultimaker.cura | not known | none | 40 KB | whole home (home) | none |
| com.umlet.Umlet | yes | none | 41 KB | none | none |
| com.unfolding_machines.pum_lite | yes | none | 6 MB | none | none |
| com.unicornsonlsd.finamp | not known | none | 3 MB | none | none |
| com.unity.UnityHub | not known | none | 4 MB | whole home (host) | none |
| com.usebottles.bottles | not known | `~/Games` (0 B), empty, made by Flatpak at start | 2 MB | ~/Games/umu<br>~/.local/share/umu | ~/.local/share/umu |
| com.usebruno.Bruno | not known | `~/.pki` (64 KB)<br>`~/bruno` (453 B) | 4 MB | whole home (home) | none |
| com.valvesoftware.Steam | not known | none | 73 MB | ~/.var/app/com.valvesoftware.Steam/. (persist) | none |
| com.valvesoftware.SteamLink | not known | none | 2 MB | none | none |
| com.vargary.focal | yes | none | 3 MB | none | none |
| com.vba_m.visualboyadvance-m | not known | none | 45 KB | whole home (host) | none |
| com.vesc_project.VescTool | yes | none | 3 MB | whole home (host) | none |
| com.viber.Viber | not known | none | 2 MB | ~/.ViberPC<br>~/.var/app/com.viber.Viber/.ViberPC (persist) | ~/.ViberPC |
| com.vicr123.thebeat | yes | none | 4 MB | whole home (home) | none |
| com.viewizard.AstroMenace | not known | none | 2 MB | none | none |
| com.virustotal.VirusTotalUploader | not known | none | 64 KB | none | none |
| com.visualstudio.code-oss | not known | `~/.copilot` (5 KB)<br>`~/.vscode-oss` (798 B)<br>`~/.vscode-oss-shared` (12 KB) | 21 MB | whole home (host) | none |
| com.visualstudio.code | not known | `~/.copilot` (5 KB)<br>`~/.vscode` (798 B)<br>`~/.vscode-shared` (12 KB) | 23 MB | whole home (host) | none |
| com.vivaldi.Vivaldi | not known | none | 153 MB | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons<br>~/.var/app/com.vivaldi.Vivaldi/.pki (persist) | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons |
| com.vixalien.sticky | not known | none | 2 MB | none | none |
| com.vkhitrin.cosmicding | yes | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| com.voxdsp.AstroImpact | yes | none | 2 MB | none | none |
| com.voxdsp.Borg | exited | none | 40 KB | whole home (home) | none |
| com.voxdsp.Borg0 | exited | none | 40 KB | whole home (home) | none |
| com.voxdsp.CubeShooter | exited | none | 40 KB | none | none |
| com.voxdsp.PacGal | yes | none | 2 MB | none | none |
| com.voxdsp.PoryDrive | not known | none | 2 MB | none | none |
| com.voxdsp.SeriousShooter | yes | none | 2 MB | none | none |
| com.voxdsp.Snowboarder | yes | none | 2 MB | none | none |
| com.voxdsp.Snowling | yes | none | 2 MB | none | none |
| com.voxdsp.Spaceminer | yes | none | 2 MB | none | none |
| com.voxdsp.TempleDriver | exited | none | 40 KB | none | none |
| com.voxdsp.TheCatrooms | yes | none | 2 MB | none | none |
| com.voxdsp.TuxFishing | not known | none | 2 MB | none | none |
| com.voxdsp.TuxScape | yes | none | 2 MB | none | none |
| com.voxdsp.TuxScape2 | yes | none | 2 MB | none | none |
| com.voxdsp.TuxVsDragon | yes | none | 2 MB | none | none |
| com.voxdsp.Tuxocide | not known | none | 2 MB | none | none |
| com.voxdsp.VoxelPaint | yes | none | 2 MB | whole home (home) | none |
| com.voxdsp.VoxelPaintPro | yes | none | 2 MB | whole home (home) | none |
| com.voxdsp.aigeneratedgame | yes | none | 2 MB | none | none |
| com.vscodium.codium-insiders | not known | `~/.vscode-oss-shared` (12 KB)<br>`~/.vscodium-insiders` (802 B) | 20 MB | whole home (host)<br>~/.var/app/com.vscodium.codium-insiders/.vscodium-insiders (persist) | none |
| com.vscodium.codium | not known | `~/.vscode-oss` (802 B)<br>`~/.vscode-oss-shared` (12 KB) | 20 MB | whole home (host)<br>~/.var/app/com.vscodium.codium/.vscode-oss-shared (persist)<br>~/.var/app/com.vscodium.codium/.vscode-oss (persist) | none |
| com.vysp3r.ProtonPlus | not known | none | 2 MB | ~/.var/app/com.usebottles.bottles/data/bottles<br>~/.var/app/io.github.Faugus.faugus-launcher/data/faugus-launcher<br>~/.var/app/net.lutris.Lutris/data/lutris<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic<br>~/.var/app/io.github.Faugus.faugus-launcher/config/faugus-launcher<br>~/.var/app/io.github.fastrizwaan.WineZGUI/data/winezgui<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>whole home (host)<br>~/.var/app/net.lutris.Lutris/config/lutris | ~/.var/app/com.usebottles.bottles/data/bottles<br>~/.var/app/io.github.Faugus.faugus-launcher/data/faugus-launcher<br>~/.var/app/net.lutris.Lutris/data/lutris<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic<br>~/.var/app/io.github.Faugus.faugus-launcher/config/faugus-launcher<br>~/.var/app/io.github.fastrizwaan.WineZGUI/data/winezgui<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>~/.var/app/net.lutris.Lutris/config/lutris |
| com.vzhd1701.gridplayer | not known | none | 82 KB | whole home (host) | none |
| com.w1hkj.fldigi | not known | none | 50 KB | ~/.var/app/com.w1hkj.fldigi/.fltk (persist)<br>~/.var/app/com.w1hkj.fldigi/.nbems (persist)<br>~/.var/app/com.w1hkj.fldigi/.fldigi (persist) | none |
| com.w1hkj.flrig | yes | none | 41 KB | ~/.var/app/com.w1hkj.flrig/.fltk (persist)<br>~/.var/app/com.w1hkj.flrig/.nbems (persist)<br>~/.var/app/com.w1hkj.flrig/.flrig (persist) | none |
| com.wakunguma.Mukwa | exited | none | 41 KB | none | none |
| com.warlordsoftwares.formatlab | not known | none | 64 KB | whole home (home) | none |
| com.warlordsoftwares.jpeg2pdf | not known | none | 64 KB | none | none |
| com.warlordsoftwares.media-downloader | not known | none | 12 MB | none | none |
| com.warlordsoftwares.pdf-30-in-1 | not known | none | 2 MB | whole home (home) | none |
| com.warlordsoftwares.wallpaper-app-4kwall | not known | none | 717 KB | none | none |
| com.warlordsoftwares.youtube-downloader-4ktube | not known | none | 12 MB | none | none |
| com.wings3d.WINGS | not known | none | 2 MB | whole home (home) | none |
| com.wireframesketcher.WireframeSketcher | yes | `~/WireframeSketcher` (16 KB) | 21 MB | whole home (home) | none |
| com.wonderlandengine.editor | yes | `~/.WonderlandEngine` (4 KB) | 2 MB | whole home (host) | none |
| com.wps.Office | not known | none | 21 MB | ~/.var/app/com.wps.Office/.kingsoft (persist) | none |
| com.writerduet.writersolo | yes | none | 42 KB | none | none |
| com.xiaoyaocz.simple_live | yes | none | 2 MB | none | none |
| com.xnview.XnConvert | not known | none | 41 KB | ~/.var/app/com.xnview.XnConvert/.config/xnconvert (persist) | none |
| com.xnview.XnRetro | not known | none | 215 KB | none | none |
| com.xnview.XnSketch | not known | none | 41 KB | none | none |
| com.xnview.XnViewMP | not known | `~/.config/xnviewmp` (0 B) | 42 KB | whole home (home) | none |
| com.xunlei.Thunder | not known | none | 2 MB | none | none |
| com.yacreader.YACReader | not known | none | 383 KB | whole home (home) | none |
| com.yanklog.YankLog | yes | none | 2 MB | none | none |
| com.yktoo.ymuse | yes | none | 40 KB | none | none |
| com.ylsoftware.qmmp.Qmmp | not known | none | 82 KB | none | none |
| com.yubico.yubioath | not known | none | 2 MB | ~/.var/app/com.yubico.yubioath/.ykman (persist) | none |
| com.yutovo.yutovo | yes | none | 79 KB | none | none |
| com.zandronum.Zandronum | not known | none | 75 KB | ~/.var/app/com.zandronum.Zandronum/.config/zandronum (persist)<br>~/.var/app/com.zandronum.Zandronum/.config/doomseeker (persist) | none |
| com.zerobrane.studio | yes | `~/.ZeroBraneStudio` (3 KB) | 43 KB | whole home (home) | none |
| com.zettlr.Zettlr | not known | none | 4 MB | none | none |
| com.zoho.Notebook | not known | none | 3 MB | none | none |
| com.zquestclassic.ZQuest | yes | none | 28 MB | none | none |
| community.pathofbuilding.PathOfBuilding | not known | none | 41 KB | none | none |
| cool.ldr.lfy | exited | none | 44 KB | none | none |
| cx.modal.TestCenter | yes | none | 2 MB | ~/.var/app<br>~/.local/share/flatpak | ~/.var/app<br>~/.local/share/flatpak |
| cz.bugsy.roster | yes | none | 2 MB | none | none |
| cz.cvut.edu.comparch.qtrvsim | yes | none | 73 KB | none | none |
| cz.krupkat.Xpano | not known | none | 41 KB | none | none |
| cz.nic.mobile-datovka | yes | none | 3 MB | none | none |
| cz.ondrejkolin.Barcoder | not known | none | 2 MB | none | none |
| cz.zeropage.Formiko | yes | none | 2 MB | whole home (home) | none |
| de._0x539.gobby | yes | none | 48 KB | none | none |
| de.akaflieg_freiburg.cavok.add_hours_and_minutes | yes | none | 2 MB | none | none |
| de.akaflieg_freiburg.enroute | yes | none | 2 MB | whole home (host) | none |
| de.atomlogik.MitchellGravitySet | yes | none | 2 MB | none | none |
| de.atomlogik.SlitScan | yes | none | 2 MB | none | none |
| de.berny23.virtual_surround_manager | not known | none | 4 MB | none | none |
| de.bforartists.Bforartists | not known | none | 41 KB | whole home (home) | none |
| de.billance.billance | not known | none | 3 MB | none | none |
| de.billardgl.Billardgl | not known | none | 2 MB | ~/.var/app/de.billardgl.Billardgl/. (persist) | none |
| de.blobbyvolley.BlobbyVolley2 | yes | none | 2 MB | ~/.var/app/de.blobbyvolley.BlobbyVolley2/.blobby (persist) | none |
| de.breitbandmessung.Breitbandmessung | yes | none | 4 MB | none | none |
| de.bund.ausweisapp.ausweisapp2 | not known | none | 4 MB | none | none |
| de.capypara.FieldMonitor | not known | none | 2 MB | none | none |
| de.danielnoethen.butt | yes | `~/.buttrc` (3 KB) | 41 KB | whole home (home) | none |
| de.desy.constellation | exited | none | 77 KB | whole home (home) | none |
| de.easyroam.easyroam | yes | none | 2 MB | none | none |
| de.fabrik19.mos-Launcher | yes | none | 2 MB | whole home (home) | none |
| de.flose.Kochbuch | yes | `~/.mono` (0 B) | 831 KB | whole home (home) | none |
| de.gonicus.bubbles | not known | none | 45 KB | none | none |
| de.gonicus.gonnect | not known | none | 2 MB | none | none |
| de.gruetze_software.BingWallE | not known | none | 2 MB | none | none |
| de.gruetze_software.VideoScrap2000 | yes | none | 2 MB | none | none |
| de.haeckerfelix.AudioSharing | not known | none | 4 MB | none | none |
| de.haeckerfelix.Fragments | not known | none | 2 MB | whole home (host) | none |
| de.haeckerfelix.Shortwave | not known | none | 4 MB | none | none |
| de.halaszovich.PMbrowser | yes | none | 77 KB | none | none |
| de.helden_software.helden5 | yes | none | 42 KB | none | none |
| de.hohnstaedt.xca | yes | none | 77 KB | whole home (home) | none |
| de.hummdudel.Libellus | yes | none | 4 MB | none | none |
| de.informationsanarchistik.teapot.megamichi.berrypaper | yes | none | 564 KB | none | none |
| de.informationsanarchistik.teapot.megamichi.duckrun | yes | none | 3 MB | none | none |
| de.klayout.KLayout | not known | `~/.klayout` (0 B) | 77 KB | whole home (host) | none |
| de.leopoldluley.Clapgrep | not known | none | 2 MB | ~/.local/share/nautilus-python | ~/.local/share/nautilus-python |
| de.lernsoftware_filius.Filius | not known | `~/.filius` (0 B)<br>`~/.java` (20 KB) | 41 KB | whole home (host) | none |
| de.linuxguides.RechnungsAssistent | yes | `~/.config/rechnungs-assistent` (0 B)<br>`~/Dokumente` (707 B) | 2 MB | whole home (home) | none |
| de.marlam.gencolormap | yes | none | 77 KB | none | none |
| de.marlam.qv | yes | none | 2 MB | whole home (home) | none |
| de.mediathekview.MediathekView | not known | `~/.java` (20 KB) | 46 KB | whole home (home) | none |
| de.nagstamon.nagstamon | yes | `~/.Xauthority` (0 B) | 2 MB | whole home (home)<br>~/.var/app/de.nagstamon.nagstamon/.nagstamon (persist) | none |
| de.nicokimmel.shadowcast-electron | yes | none | 3 MB | none | none |
| de.philippun1.Snoop | yes | none | 2 MB | whole home (home) | none |
| de.philippun1.turtle | exited | none | 2 MB | whole home (host) | none |
| de.renew.Renew | yes | `~/.java` (19 KB)<br>`~/.renew` (3 KB) | 40 KB | whole home (host) | none |
| de.rwth_aachen.ient.YUView | yes | none | 79 KB | whole home (host) | none |
| de.schmidhuberj.DieBahn | not known | none | 2 MB | none | none |
| de.schmidhuberj.Flare | not known | none | 2 MB | none | none |
| de.schmidhuberj.tubefeeder | not known | none | 4 MB | ~/.local/share/tubefeeder | ~/.local/share/tubefeeder |
| de.scrylab.ScryLab | not known | none | 2 MB | none | none |
| de.sesu8642.feudaltactics | yes | none | 2 MB | ~/.var/app/de.sesu8642.feudaltactics/.prefs (persist) | none |
| de.swsnr.pictureoftheday | not known | none | 2 MB | none | none |
| de.swsnr.turnon | not known | none | 2 MB | none | none |
| de.syping.gta5view | yes | none | 77 KB | none | none |
| de.thejackimonster.ChuckleExpress | yes | none | 87 MB | none | none |
| de.thejackimonster.ElevenSeconds | yes | none | 2 MB | none | none |
| de.til7701.Puzzled | yes | none | 2 MB | none | none |
| de.turtle_coding_gbr.turtlements | yes | none | 2 MB | none | none |
| de.unifreiburg.ellipticcurve | yes | none | 76 KB | none | none |
| de.wagnermartin.Plattenalbum | yes | none | 2 MB | none | none |
| de.wger.flutter | yes | none | 2 MB | none | none |
| de.willuhn.Jameica | yes | `~/.swt` (1 MB) | 49 KB | whole home (home) | none |
| de.wwwtech.gitte | not known | none | 2 MB | whole home (home) | none |
| de.z_ray.Facetracker | not known | none | 2 MB | none | none |
| de.z_ray.OptimusUI | not known | none | 2 MB | none | none |
| de.zwarf.picplanner | yes | none | 2 MB | none | none |
| dev.Cogitri.Health | not known | none | 2 MB | none | none |
| dev.aa55.yetty | yes | none | 2 MB | none | none |
| dev.aadhil.devtpro | not known | none | 2 MB | none | none |
| dev.aadhil.webrendie | not known | none | 2 MB | whole home (home) | none |
| dev.andy128k.Hearts | not known | none | 2 MB | none | none |
| dev.appoutlet.DisCorkie | yes | none | 2 MB | none | none |
| dev.ares.ares | not known | none | 2 MB | whole home (host) | none |
| dev.aunetx.deezer | not known | none | 4 MB | none | none |
| dev.bambosh.UnofficialHomestuckCollection | not known | `~/.pki` (64 KB) | 804 KB | whole home (home) | none |
| dev.bitritter.BitRitter | yes | none | 2 MB | none | none |
| dev.boxi.Boxi | yes | none | 2 MB | none | none |
| dev.bragefuglseth.Fretboard | not known | none | 2 MB | none | none |
| dev.bsnes.bsnes | not known | none | 2 MB | whole home (home) | none |
| dev.couthi.limon | yes | none | 2 MB | none | none |
| dev.creeperkatze.full-steam-ahead | not known | none | 2 MB | ~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>~/snap/steam/common/.local/share/Steam<br>~/.steam | ~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>~/snap/steam/common/.local/share/Steam<br>~/.steam |
| dev.de4th.jazz2 | not known | none | 4 MB | none | none |
| dev.deedles.Trayscale | not known | none | 2 MB | none | none |
| dev.deimoshall.DecryptIt | yes | none | 2 MB | none | none |
| dev.deimoshall.Metamorphosis | not known | none | 2 MB | none | none |
| dev.dergs.Tonearm | not known | none | 4 MB | none | none |
| dev.diegovsky.Riff | not known | none | 2 MB | none | none |
| dev.eden_emu.eden | not known | none | 373 KB | none | none |
| dev.edfloreshz.Calculator | not known | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| dev.edfloreshz.CosmicTweaks | not known | none | 3 MB | ~/.config/cosmic | ~/.config/cosmic |
| dev.edfloreshz.Tasks | not known | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| dev.edfloreshz.WritingTools | not known | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| dev.eltonarodrigues.panapidas | yes | none | 2 MB | none | none |
| dev.ensoft.ecode | yes | none | 2 MB | whole home (host) | none |
| dev.fishies.godl | yes | none | 91 KB | whole home (host) | none |
| dev.fredol.open-tv | not known | none | 208 KB | none | none |
| dev.ftb.ftb-app | not known | `~/.ftba` (191 MB) | 4 MB | ~/.ftba | none |
| dev.gbstudio.gb-studio | not known | `~/.pki` (64 KB) | 3 MB | whole home (host) | none |
| dev.geopjr.Archives | not known | none | 2 MB | none | none |
| dev.geopjr.Calligraphy | not known | none | 2 MB | none | none |
| dev.geopjr.Collision | not known | none | 2 MB | none | none |
| dev.geopjr.Tuba | not known | none | 4 MB | none | none |
| dev.geopjr.Turntable | not known | none | 2 MB | none | none |
| dev.goats.xivlauncher | not known | `~/.xlcore` (689 MB) | 2 MB | whole home (home) | none |
| dev.hdos.HDOS | yes | `~/hdos` (2 KB) | 60 KB | ~/hdos | none |
| dev.ibrahimcetin.reins | not known | none | 2 MB | none | none |
| dev.invrs.oxide | yes | none | 2 MB | none | none |
| dev.j7126.combat_tracker | yes | none | 2 MB | none | none |
| dev.jamiethalacker.window_painter | yes | none | 2 MB | none | none |
| dev.khcrysalis.PlumeImpactor | not known | none | 2 MB | none | none |
| dev.krtirtho.Flemozi | yes | none | 2 MB | none | none |
| dev.lapce.lapce | not known | none | 2 MB | whole home (host) | none |
| dev.lasheen.qr | not known | none | 41 KB | none | none |
| dev.levz.TinyImageFinder | yes | none | 2 MB | none | none |
| dev.linwood.butterfly | not known | none | 2 MB | none | none |
| dev.lizardbyte.app.Sunshine | not known | none | 94 KB | whole home (home) | none |
| dev.lunarsrl.NovaMusic | exited | none | 40 KB | ~/.config/cosmic | ~/.config/cosmic |
| dev.manufloso.sim_65c02 | not known | none | 41 KB | whole home (home) | none |
| dev.mariinkys.Cedilla | not known | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| dev.mariinkys.Clockode | yes | none | 2 MB | none | none |
| dev.mariinkys.Oboete | yes | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| dev.mariinkys.StarryDex | not known | none | 57 MB | ~/.config/cosmic | ~/.config/cosmic |
| dev.mohfy.quizbite | yes | none | 2 MB | none | none |
| dev.mooday.GstPipelineStudio | yes | none | 4 MB | none | none |
| dev.mooday.squared | yes | none | 3 MB | none | none |
| dev.mrquantumoff.mcmodpackmanager | yes | none | 2 MB | whole home (home) | none |
| dev.mufeed.Wordbook | not known | none | 109 MB | none | none |
| dev.neovide.neovide | not known | none | 2 MB | whole home (host) | none |
| dev.nicx.mimick | not known | none | 4 MB | none | none |
| dev.nucleusframework.Lab | yes | none | 2 MB | none | none |
| dev.oswald.vkCommander | yes | none | 2 MB | none | none |
| dev.overlayed.Overlayed | not known | none | 2 MB | none | none |
| dev.pantheum.janus | yes | none | 40 KB | none | none |
| dev.paullee.scraterpreter.Scrape | exited | none | 28 KB | none | none |
| dev.paullee.scraterpreter.Scrapec | exited | none | 28 KB | whole home (home) | none |
| dev.project516.titledgames.microwave-man | yes | none | 3 MB | none | none |
| dev.pulsar_edit.Pulsar | not known | `~/.pki` (64 KB) | 6 MB | whole home (host) | none |
| dev.qwery.AddWater | not known | none | 2 MB | ~/.floorp<br>~/.var/app/org.mozilla.firefox/config/mozilla/firefox<br>~/.config/librewolf/librewolf<br>~/snap/firefox/common/.mozilla/firefox<br>~/.var/app/io.gitlab.librewolf-community/.librewolf<br>~/snap/firefox/common/.config/mozilla/firefox<br>~/.librewolf<br>~/.var/app/one.ablaze.floorp/.floorp<br>~/.var/app/org.mozilla.firefox/.mozilla/firefox<br>~/.mozilla/firefox<br>~/.config/mozilla/firefox<br>~/.var/app/io.gitlab.librewolf-community/config/librewolf/librewolf<br>~/.var/app/net.waterfox.waterfox/.waterfox<br>~/.waterfox<br>~/.cachy | ~/.floorp<br>~/.var/app/org.mozilla.firefox/config/mozilla/firefox<br>~/.config/librewolf/librewolf<br>~/snap/firefox/common/.mozilla/firefox<br>~/.var/app/io.gitlab.librewolf-community/.librewolf<br>~/snap/firefox/common/.config/mozilla/firefox<br>~/.librewolf<br>~/.var/app/one.ablaze.floorp/.floorp<br>~/.var/app/org.mozilla.firefox/.mozilla/firefox<br>~/.mozilla/firefox<br>~/.config/mozilla/firefox<br>~/.var/app/io.gitlab.librewolf-community/config/librewolf/librewolf<br>~/.var/app/net.waterfox.waterfox/.waterfox<br>~/.waterfox<br>~/.cachy |
| dev.restfox.Restfox | yes | none | 4 MB | whole home (home) | none |
| dev.rotstein.SmashedPumpkin | yes | none | 3 MB | none | none |
| dev.schlaubi.Tonbrett | yes | none | 2 MB | ~/.var/app/dev.schlaubi.Tonbrett/Tonbrett (persist) | none |
| dev.serebit.Waycheck | yes | none | 76 KB | none | none |
| dev.serwin.AbeRE | not known | none | 2 MB | none | none |
| dev.serwin.AnarchRE | yes | none | 40 KB | none | none |
| dev.skeditor.SkEditor | yes | none | 2 MB | whole home (home) | none |
| dev.skynomads.Seabird | yes | none | 2 MB | whole home (home) | none |
| dev.slimevr.SlimeVR | not known | none | 4 MB | none | none |
| dev.stewlab.PortaWar | yes | none | 2 MB | none | none |
| dev.storyapps.starc | not known | `~/Documents/starc` (4 KB) | 218 KB | whole home (home) | none |
| dev.tchx84.Gameeky | not known | `~/Gameeky` (0 B), empty, made by Flatpak at start | 2 MB | ~/Gameeky | none |
| dev.tchx84.Portfolio | not known | none | 2 MB | whole home (home) | none |
| dev.ters.Chordcat | exited | none | 2 MB | none | none |
| dev.ters.LocalTranslate | not known | none | 2 MB | none | none |
| dev.tony4.subscribi | yes | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| dev.vencord.Vesktop | not known | none | 4 MB | ~/.steam | ~/.steam |
| dev.vieb.Vieb | yes | none | 11 MB | none | none |
| dev.zed.Zed-Preview | not known | none | 211 MB | whole home (home) | none |
| dev.zed.Zed | not known | none | 76 KB | whole home (home) | none |
| dev.zelikos.rollit | yes | none | 2 MB | none | none |
| dk.gqrx.gqrx | not known | none | 308 KB | none | none |
| dk.pracedru.Symbolical | not known | none | 77 KB | none | none |
| dk.tangramgames.mrrescue | yes | none | 2 MB | none | none |
| dog.unix.cantata.Cantata | yes | none | 76 KB | none | none |
| edu.berkeley.BOINC | not known | none | 2 MB | ~/.var/app/edu.berkeley.BOINC/. (persist)<br>~/.var/app/edu.berkeley.BOINC/.BOINC (persist) | none |
| edu.mit.Scratch | not known | none | 4 MB | none | none |
| edu.stanford.protege | yes | `~/.Protege` (11 KB)<br>`~/.java` (22 KB) | 41 KB | whole home (home) | none |
| ee.ria.qdigidoc4 | exited | none | 78 KB | whole home (home)<br>~/.var/app/ee.ria.qdigidoc4/.digidocpp (persist) | none |
| email.talanoa.Talanoa | yes | none | 5 MB | none | none |
| engineer.atlas.Nyxt | not known | none | 145 MB | whole home (host) | none |
| es.danirod.Cartero | not known | none | 2 MB | whole home (home) | none |
| es.estoes.wallpaperDownloader | not known | `~/.wallpaperdownloader` (4 KB) | 41 KB | ~/.wallpaperdownloader | none |
| es.gob.afirma | not known | `~/.afirma` (25 KB)<br>`~/.java` (20 KB) | 45 KB | whole home (host) | none |
| eu.acall.smart-sip-phone-hybrid | yes | none | 57 MB | none | none |
| eu.ad5001.LogarithmPlotter | exited | none | 76 KB | none | none |
| eu.alyshmahell.ServeMedia | yes | none | 2 MB | none | none |
| eu.betterbird.Betterbird | not known | none | 9 MB | ~/.gnupg<br>~/.var/app/eu.betterbird.Betterbird/.thunderbird (persist) | ~/.gnupg |
| eu.binjr.binjr | yes | none | 2 MB | whole home (host) | none |
| eu.cichy1173.tabela | exited | none | 76 KB | none | none |
| eu.codepoems.xl-converter | not known | none | 77 KB | whole home (home) | none |
| eu.fortysixandtwo.chessclock | not known | none | 2 MB | none | none |
| eu.grimripper.grimripper | not known | none | 0 B | none | none |
| eu.ithz.umftpd | not known | none | 2 MB | none | none |
| eu.jumplink.Learn6502 | not known | none | 2 MB | none | none |
| eu.ngdevelopment.tsukitag | yes | none | 2 MB | none | none |
| eu.nimmerfort.blackbody | yes | none | 2 MB | none | none |
| eu.nokun.MirrorHall | not known | none | 4 MB | none | none |
| eu.opencloud.desktop.opencloud | not known | none | 2 MB | whole home (home) | none |
| eu.ototu.Quteqoin | yes | none | 63 KB | none | none |
| eu.planete_kraus.Tarot | yes | none | 41 KB | none | none |
| eu.quelltext.open_chakra_toning | yes | none | 3 MB | none | none |
| eu.scarpetta.PDFMixTool | not known | none | 77 KB | whole home (host) | none |
| eu.skribisto.skribisto | not known | none | 2 MB | whole home (home) | none |
| eu.stethewwolf.gresistor | yes | none | 45 KB | none | none |
| eu.usdx.UltraStarDeluxe | not known | none | 2 MB | ~/.var/app/eu.usdx.UltraStarDeluxe/.ultrastardx (persist) | none |
| eu.vcmi.VCMI | not known | none | 86 KB | none | none |
| fi.csc.Elmer | not known | none | 2 MB | none | none |
| fi.mooc.tmc.tmc-cli-rust | exited | none | 39 KB | whole home (host) | none |
| fi.skyjake.Lagrange | not known | none | 2 MB | none | none |
| fm.cancel.Ripcord | yes | none | 864 KB | none | none |
| fm.helio.Workstation | yes | `~/.config/Helio` (6 KB)<br>`~/Documents/Helio` (7 KB) | 41 KB | whole home (home) | none |
| fm.reaper.Reaper | not known | none | 97 MB | whole home (home) | none |
| fr.arnaudmichel.launcherstudio | not known | none | 2 MB | ~/.local/share/applications | ~/.local/share/applications |
| fr.cnil.PIA | yes | none | 4 MB | none | none |
| fr.dwightstudio.JArmEmu | yes | `~/.java` (2 KB)<br>`~/.openjfx` (610 KB) | 2 MB | whole home (home) | none |
| fr.ethal.tessera | yes | none | 2 MB | none | none |
| fr.ffhandball.fdme | yes | none | 2 MB | none | none |
| fr.free.Homebank | not known | none | 46 KB | whole home (home) | none |
| fr.free.hxc2001.HxCFloppyEmulator | yes | none | 41 KB | ~/.var/app/fr.free.hxc2001.HxCFloppyEmulator/.fltk (persist) | none |
| fr.free.qccrypt.Qccrypt | yes | none | 64 KB | whole home (host) | none |
| fr.handbrake.ghb | not known | none | 4 MB | whole home (host) | none |
| fr.inria.corese.CoreseCommand | exited | none | 39 KB | whole home (home) | none |
| fr.inria.corese.CoreseGui | yes | none | 2 MB | none | none |
| fr.masson_informatique.WhosWho | yes | none | 45 KB | none | none |
| fr.morfredus.AntRenamerQt | not known | none | 77 KB | none | none |
| fr.natron.Natron | not known | `~/.Natron` (0 B) | 8 MB | whole home (host) | none |
| fr.nytuo.cosmiccomics | not known | none | 2 MB | none | none |
| fr.quentium.acters | not known | none | 76 KB | none | none |
| fr.rubet.rpn | yes | none | 40 KB | none | none |
| fr.sgued.bodev | yes | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| fr.sgued.ten_forward | yes | none | 2 MB | none | none |
| fun.dragonfly.switchfin | not known | none | 2 MB | ~/.steam | ~/.steam |
| fun.vnote.app.VNote | yes | none | 20 MB | ~/.gitconfig | ~/.gitconfig |
| fyi.soltfrfr.NightmareEditor | yes | none | 2 MB | ~/.var/app/org.azahar_emu.Azahar/data/azahar_emu | ~/.var/app/org.azahar_emu.Azahar/data/azahar_emu |
| fyi.zoey.TeX-Match | yes | none | 41 KB | none | none |
| games.zetsubou.AnAdventurersGallantry | yes | none | 2 MB | ~/.var/app/games.zetsubou.AnAdventurersGallantry/.renpy (persist) | none |
| games.zetsubou.HumanityMustPerish | yes | none | 2 MB | ~/.var/app/games.zetsubou.HumanityMustPerish/.renpy (persist) | none |
| games.zetsubou.MaxMassacre | yes | none | 2 MB | ~/.var/app/games.zetsubou.MaxMassacre/.renpy (persist) | none |
| games.zetsubou.SablesGrimoireDemo | yes | none | 2 MB | ~/.var/app/games.zetsubou.SablesGrimoireDemo/.renpy (persist) | none |
| games.zetsubou.WanderNoMore | yes | none | 2 MB | ~/.var/app/games.zetsubou.WanderNoMore/.renpy (persist) | none |
| garden.turtle.Jellybean | yes | none | 2 MB | none | none |
| gay.brie.CheesePaper | yes | none | 2 MB | none | none |
| gg.gameglass.hub | not known | none | 6 MB | none | none |
| gg.gleem.Crossfade | yes | none | 2 MB | none | none |
| gg.minion.Minion | not known | none | 2 MB | ~/.var/app/com.valvesoftware.Steam<br>~/Games<br>~/.steam<br>~/.local/share/Steam<br>~/.var/app/gg.minion.Minion/.minion (persist) | ~/.var/app/com.valvesoftware.Steam<br>~/Games<br>~/.steam<br>~/.local/share/Steam |
| gg.norisk.NoRiskClientLauncherV3 | not known | none | 5 MB | none | none |
| gg.tesseract.Tesseract | yes | none | 41 KB | ~/.var/app/gg.tesseract.Tesseract/.tesseract (persist) | none |
| graphics.friction.Friction | not known | none | 2 MB | none | none |
| hu.irl.cameractrls | not known | none | 2 MB | none | none |
| hu.irl.sysex-controls | not known | none | 2 MB | none | none |
| id.my.ttl.TruckersToolLinux | yes | none | 4 MB | ~/.local/share/American Truck Simulator<br>~/.local/share/Euro Truck Simulator 2 | ~/.local/share/American Truck Simulator<br>~/.local/share/Euro Truck Simulator 2 |
| im.bernard.Funkcio | yes | none | 46 KB | none | none |
| im.bernard.Memorado | not known | none | 2 MB | none | none |
| im.bernard.Nostalgia | not known | none | 4 MB | none | none |
| im.bernard.Parolu | not known | none | 124 MB | none | none |
| im.dino.Dino | not known | none | 4 MB | none | none |
| im.fluffychat.Fluffychat | not known | none | 3 MB | none | none |
| im.hjc.LightPlayer | not known | none | 2 MB | none | none |
| im.kaidan.kaidan | yes | none | 4 MB | whole home (home) | none |
| im.nheko.Nheko | not known | none | 4 MB | none | none |
| im.pidgin.Pidgin | not known | none | 4 MB | ~/.var/app/im.pidgin.Pidgin/.purple (persist) | none |
| im.riot.Riot | not known | none | 4 MB | none | none |
| im.srain.Srain | yes | none | 42 KB | none | none |
| in.bharatkalluri.splash | yes | none | 3 MB | none | none |
| in.cinny.Cinny | not known | none | 2 MB | whole home (home) | none |
| in.co.nandakumar.amsam | yes | none | 40 KB | none | none |
| in.co.nandakumar.vara | yes | none | 40 KB | none | none |
| in.org.dawn.wikilynx | yes | none | 79 KB | none | none |
| in.p1x.TanksOfFreedom | yes | none | 3 MB | ~/.var/app/in.p1x.TanksOfFreedom/.godot (persist) | none |
| in.suyogtandel.picoforge | yes | none | 2 MB | none | none |
| in.varb.Ausweiskopie | exited | none | 41 KB | none | none |
| info.beyondallreason.bar | not known | none | 3 MB | none | none |
| info.bibletime.BibleTime | not known | none | 76 KB | ~/.var/app/info.bibletime.BibleTime/.sword (persist)<br>~/.var/app/info.bibletime.BibleTime/.bibletime (persist) | none |
| info.cemu.Cemu | not known | none | 43 KB | ~/.local/share/applications | ~/.local/share/applications |
| info.cinfinity.cdfp | exited | none | 45 KB | none | none |
| info.cinfinity.goldstein | yes | none | 2 MB | none | none |
| info.colobot.Colobot | yes | none | 2 MB | none | none |
| info.compassapp.COMPASS | yes | none | 2 MB | whole home (home) | none |
| info.exult.exult | yes | none | 2 MB | none | none |
| info.febvre.Komikku | not known | none | 2 MB | none | none |
| info.mumble.Mumble | not known | none | 203 KB | none | none |
| info.olasagasti.revelation | yes | none | 44 KB | none | none |
| info.portfolio_performance.PortfolioPerformance | not known | none | 3 MB | whole home (home) | none |
| info.puredata.Pd-extended | exited | `~/.config/pd-extended` (0 B) | 41 KB | whole home (host) | none |
| info.puredata.Pd | not known | none | 41 KB | whole home (home) | none |
| info.rttr.Return-To-The-Roots | exited | none | 40 KB | ~/.s25rttr | ~/.s25rttr |
| info.smplayer.SMPlayer | not known | `~/Pictures/smplayer_screenshots` (0 B) | 64 KB | whole home (host) | none |
| info.urbanterror.UrbanTerror | not known | none | 3 MB | ~/.var/app/info.urbanterror.UrbanTerror/.q3a (persist) | none |
| ink.scribl.Scribl | yes | none | 3 MB | none | none |
| ink.whis.Whis | not known | none | 2 MB | none | none |
| io.anytype.anytype | not known | none | 4 MB | none | none |
| io.appflowy.AppFlowy | not known | none | 3 MB | whole home (home) | none |
| io.bassi.Amberol | not known | none | 4 MB | none | none |
| io.beekeeperstudio.Studio | not known | none | 42 KB | none | none |
| io.blockloader.BlockLoader | yes | none | 4 MB | ~/.minecraft<br>~/.var/app | ~/.minecraft<br>~/.var/app |
| io.botfather.Botfather | yes | none | 2 MB | whole home (home) | none |
| io.conduktor.Conduktor | yes | `~/.openjfx` (731 KB) | 40 KB | whole home (home) | none |
| io.dbeaver.DBeaverCommunity | not known | none | 2 MB | whole home (home) | none |
| io.defn.Franz | yes | none | 72 KB | none | none |
| io.edcd.EDMarketConnector | not known | none | 213 KB | ~/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/compatdata/359320/pfx/drive_c/users/steamuser/Saved Games/Frontier Developments/Elite Dangerous<br>~/.steam/steam/steamapps/compatdata/359320/pfx/drive_c/users/steamuser/Saved Games/Frontier Developments/Elite Dangerous | ~/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/compatdata/359320/pfx/drive_c/users/steamuser/Saved Games/Frontier Developments/Elite Dangerous<br>~/.steam/steam/steamapps/compatdata/359320/pfx/drive_c/users/steamuser/Saved Games/Frontier Developments/Elite Dangerous |
| io.emeric.toolblex | not known | none | 2 MB | none | none |
| io.emeric.watchflower | yes | none | 2 MB | none | none |
| io.enpass.Enpass | not known | none | 41 KB | none | none |
| io.ente.auth | not known | none | 2 MB | none | none |
| io.ente.photos | not known | none | 4 MB | none | none |
| io.exodus.Exodus | not known | none | 8 MB | none | none |
| io.frama.editide.editide | not known | none | 2 MB | none | none |
| io.frama.tractor.carburetor | not known | none | 2 MB | none | none |
| io.freetubeapp.FreeTube | not known | none | 0 B | none | none |
| io.gdevelop.ide | not known | none | 4 MB | whole home (home) | none |
| io.github.ADG_Foundation.Java-Geometry-Expert | yes | none | 40 KB | none | none |
| io.github.ADG_Foundation.gclc | yes | none | 77 KB | none | none |
| io.github.Adda0.Stardrop | yes | `~/.net` (10 MB) | 2 MB | whole home (home) | none |
| io.github.AllanChain.sane-break | yes | none | 77 KB | none | none |
| io.github.Andrettin.Wyrmsun | exited | none | 2 MB | ~/.var/app/io.github.Andrettin.Wyrmsun/.stratagus (persist) | none |
| io.github.Archeb.opentrace | yes | none | 2 MB | none | none |
| io.github.Arisotura.CoinKiller | exited | none | 76 KB | none | none |
| io.github.AronCalvert.Workouts | yes | none | 2 MB | none | none |
| io.github.AshBuk.FingerGo | not known | none | 2 MB | none | none |
| io.github.BlazingHotCode.CircuitSim | not known | none | 40 KB | none | none |
| io.github.Bollos00.LibreMines | yes | none | 2 MB | none | none |
| io.github.BrisklyDev.Brisk | not known | none | 2 MB | none | none |
| io.github.BuddySirJava.SSH-Studio | not known | none | 2 MB | ~/.ssh | ~/.ssh |
| io.github.C_Yassin.AmethystMiner | not known | none | 76 KB | none | none |
| io.github.C_Yassin.FlameGet | not known | none | 2 MB | none | none |
| io.github.CardiJey.schulrechner | yes | none | 4 MB | none | none |
| io.github.Cockatrice.cockatrice | not known | none | 2 MB | whole home (home) | none |
| io.github.Cookiiieee.WSelector | not known | none | 3 MB | none | none |
| io.github.CsoundQt.CsoundQt | exited | none | 2 MB | none | none |
| io.github.CyberTimon.RapidRAW | not known | none | 2 MB | none | none |
| io.github.DCCXXV.dolm | yes | none | 2 MB | none | none |
| io.github.DenysMb.Kontainer | not known | none | 2 MB | none | none |
| io.github.DraqueT.PolyGlot | yes | `~/.java` (20 KB)<br>`~/.openjfx` (522 KB) | 3 MB | whole home (home) | none |
| io.github.Duecki1.CalibRaw | not known | none | 2 MB | none | none |
| io.github.FailurePoint.RandomNumberFive | yes | none | 2 MB | none | none |
| io.github.Faugus.faugus-launcher | not known | none | 2 MB | whole home (home) | none |
| io.github.FedericoCalzoni.EventRecorder | yes | none | 79 KB | none | none |
| io.github.Foldex.AdwSteamGtk | not known | none | 55 MB | ~/.var/app/com.valvesoftware.Steam/.steam/steam<br>~/.steam/steam | ~/.var/app/com.valvesoftware.Steam/.steam/steam<br>~/.steam/steam |
| io.github.ForWard_Technologies_LLC.Pylux | not known | none | 80 KB | ~/.steam/steam | ~/.steam/steam |
| io.github.GGalya1.RiscvAdventure | yes | none | 2 MB | none | none |
| io.github.Geocld.PeaSyo4Desk | not known | none | 4 MB | none | none |
| io.github.Geocld.XStreamingDesktop | not known | none | 4 MB | none | none |
| io.github.GoldenGnu.jEveAssets | yes | none | 323 KB | ~/.var/app/io.github.GoldenGnu.jEveAssets/jEveAssets_mnt (persist)<br>~/.var/app/io.github.GoldenGnu.jEveAssets/.jeveassets (persist) | none |
| io.github.Icalingua.Icalingua | yes | none | 3 MB | ~/.var/app/io.github.Icalingua.Icalingua/.pki (persist) | none |
| io.github.IshuSinghSE.aurynk | not known | none | 2 MB | none | none |
| io.github.JakubMelka.Pdf4qt | not known | none | 305 KB | whole home (host) | none |
| io.github.KangLin.RabbitRemoteControl | not known | none | 82 KB | none | none |
| io.github.KangLin.SerialPortAssistant | not known | none | 77 KB | none | none |
| io.github.Lambdasz.Aerial-Analytics-Platform | yes | none | 3 MB | none | none |
| io.github.Lluciocc.Shapebound | yes | none | 2 MB | none | none |
| io.github.Loganavter.Improve-ImgSLI | yes | none | 76 KB | none | none |
| io.github.MakovWait.Godots | not known | none | 3 MB | whole home (home) | none |
| io.github.Micro856.KittiesGtk | not known | none | 2 MB | none | none |
| io.github.MrPiggy92.ScriptedJourneys | exited | none | 168 KB | none | none |
| io.github.N3kosempai.hetairos-ai | not known | none | 2 MB | none | none |
| io.github.N3kosempai.klia-kompress | yes | none | 2 MB | none | none |
| io.github.N3kosempai.klia-scaler-player | not known | none | 2 MB | none | none |
| io.github.N3kosempai.klia-store | not known | none | 2 MB | none | none |
| io.github.N3kosempai.klia-transcribe | yes | none | 2 MB | none | none |
| io.github.NickKarpowicz.LightwaveExplorer | yes | none | 77 KB | none | none |
| io.github.NikolausB.WorkoutTimer | yes | none | 4 MB | none | none |
| io.github.OkuBrowser.oku | yes | none | 4 MB | whole home (host) | none |
| io.github.Omniaevo.mqtt5-explorer | not known | none | 4 MB | whole home (home) | none |
| io.github.OpenToonz | not known | `~/.config/OpenToonz` (24 MB) | 2 MB | whole home (host) | none |
| io.github.OrangeDrangon.android-messages-desktop | not known | none | 4 MB | none | none |
| io.github.PinedaMB.VarLens | yes | none | 2 MB | none | none |
| io.github.Pithos | not known | none | 3 MB | none | none |
| io.github.Predidit.Kazumi | not known | none | 3 MB | none | none |
| io.github.Q1CHENL.fig | yes | none | 2 MB | whole home (home) | none |
| io.github.Qalculate | not known | none | 50 KB | none | none |
| io.github.Qalculate.qalculate-qt | not known | none | 304 KB | none | none |
| io.github.Querz.mcaselector | not known | none | 2 MB | ~/.var/app/ch.tlaun.TL/data/game/.minecraft<br>~/.minecraft/saves<br>~/.var/app/org.prismlauncher.PrismLauncher/data/PrismLauncher/instances<br>~/.local/share/PolyMC/instances<br>~/.var/app/org.polymc.PolyMC/data/PolyMC/instances<br>~/.var/app/com.lunarclient.LunarClient/.minecraft/saves<br>~/.var/app/ch.tlaun.TL/data/game/versions<br>~/.var/app/com.atlauncher.ATLauncher/data/instances<br>~/.local/share/PrismLauncher/instances<br>~/.var/app/com.mojang.Minecraft/.minecraft/saves | ~/.var/app/ch.tlaun.TL/data/game/.minecraft<br>~/.minecraft/saves<br>~/.var/app/org.prismlauncher.PrismLauncher/data/PrismLauncher/instances<br>~/.local/share/PolyMC/instances<br>~/.var/app/org.polymc.PolyMC/data/PolyMC/instances<br>~/.var/app/com.lunarclient.LunarClient/.minecraft/saves<br>~/.var/app/ch.tlaun.TL/data/game/versions<br>~/.var/app/com.atlauncher.ATLauncher/data/instances<br>~/.local/share/PrismLauncher/instances<br>~/.var/app/com.mojang.Minecraft/.minecraft/saves |
| io.github.Rangi42.polished-map-plusplus | yes | none | 41 KB | whole home (host) | none |
| io.github.Rangi42.polished-map | yes | none | 41 KB | whole home (host) | none |
| io.github.Rangi42.tilemap-studio | yes | none | 41 KB | whole home (host) | none |
| io.github.Rescator7.Hearts | not known | none | 78 KB | none | none |
| io.github.RobertBeckebans.RBDOOM-3-BFG | not known | none | 266 KB | none | none |
| io.github.RobertBeckebans.RBDoom3BFG-GL | yes | none | 266 KB | none | none |
| io.github.RodZill4.Material-Maker | not known | none | 4 MB | whole home (home) | none |
| io.github.Samuel_Schlemper_Schlemuel.SignWriter | yes | none | 2 MB | none | none |
| io.github.Snaggly.PS2_Pnacher | yes | none | 2 MB | none | none |
| io.github.Soundux | not known | none | 45 KB | none | none |
| io.github.Sunderland93.sway-input-config | yes | none | 76 KB | ~/.config/sway | ~/.config/sway |
| io.github.TTimo.GtkRadiant | yes | none | 28 KB | whole home (host) | none |
| io.github.TanmayPatil105.verse | yes | none | 2 MB | none | none |
| io.github.TeamWheelWizard.WheelWizard | not known | `~/.var/app/org.DolphinEmu.dolphin-emu` (0 B), empty, made by Flatpak at start | 2 GB | ~/.var/app/org.DolphinEmu.dolphin-emu/config/dolphin-emu<br>~/.local/share/dolphin-emu<br>~/.config/dolphin-emu<br>~/.var/app/org.DolphinEmu.dolphin-emu/data/dolphin-emu<br>~/.dolphin-emu | ~/.local/share/dolphin-emu<br>~/.config/dolphin-emu<br>~/.dolphin-emu |
| io.github.TheThirdOne.rars | yes | none | 40 KB | none | none |
| io.github.TheWisker.Cavasik | not known | none | 2 MB | none | none |
| io.github.TransmissionRemoteGtk | not known | none | 40 KB | none | none |
| io.github.Youda008.DoomRunner | not known | none | 76 KB | whole home (home) | none |
| io.github._0_don.clippy | not known | none | 688 KB | none | none |
| io.github._0xzer0x.qurancompanion | not known | none | 2 MB | none | none |
| io.github._66HEX.Frame | not known | none | 2 MB | none | none |
| io.github.aandrew_me.ytdn | not known | none | 4 MB | ~/.var/app/io.github.aandrew_me.ytdn/.ytDownloader (persist) | none |
| io.github.accessory.minus_games_gui | exited | none | 43 KB | ~/.local/share/umu<br>~/.var/app/org.openwinecomponents.umu.umu-launcher<br>~/.local/share/Steam | ~/.local/share/umu<br>~/.var/app/org.openwinecomponents.umu.umu-launcher<br>~/.local/share/Steam |
| io.github.achetagames.epic_asset_manager | not known | none | 2 MB | whole home (host) | none |
| io.github.adenlall.salatok-gtk | yes | none | 51 MB | none | none |
| io.github.adrienverge.PhotoCollage | not known | none | 45 KB | whole home (home) | none |
| io.github.aerocyber.sitemarker | yes | none | 2 MB | none | none |
| io.github.aevahonin.Nemesis | not known | none | 3 MB | none | none |
| io.github.aganzha.Stage | yes | none | 2 MB | whole home (home) | none |
| io.github.aginies.watermark | yes | none | 266 KB | none | none |
| io.github.alainm23.planify | not known | none | 2 MB | none | none |
| io.github.alamahant.Asteria | not known | none | 2 MB | none | none |
| io.github.alamahant.BinauralPlayer | yes | none | 2 MB | none | none |
| io.github.alamahant.Ermis | yes | none | 2 MB | none | none |
| io.github.alamahant.IChingDiviner | yes | none | 2 MB | none | none |
| io.github.alamahant.Jasmine | yes | none | 2 MB | none | none |
| io.github.alamahant.Kerveros | yes | none | 77 KB | ~/MEGA<br>~/pCloud Drive<br>~/Google Drive<br>~/Dropbox<br>~/Nextcloud<br>~/OneDrive<br>~/Tresorit | ~/MEGA<br>~/pCloud Drive<br>~/Google Drive<br>~/Dropbox<br>~/Nextcloud<br>~/OneDrive<br>~/Tresorit |
| io.github.alamahant.Pawns | yes | none | 2 MB | none | none |
| io.github.alamahant.Sadhana | yes | none | 2 MB | none | none |
| io.github.alamahant.Selene | yes | none | 2 MB | none | none |
| io.github.alamahant.TarotCaster | yes | none | 2 MB | none | none |
| io.github.alescdb.mailviewer | not known | none | 2 MB | none | none |
| io.github.alper_han.crossmacro | not known | none | 2 MB | ~/.local/share/gnome-shell/extensions | ~/.local/share/gnome-shell/extensions |
| io.github.alsofelix.crabdrop | yes | none | 56 KB | none | none |
| io.github.alyraffauf.Switchyard | yes | none | 2 MB | none | none |
| io.github.am2r_community_developers.Atomic | yes | none | 42 KB | none | none |
| io.github.amarz45.Comicpress | yes | none | 77 KB | none | none |
| io.github.amit9838.mousam | not known | none | 2 MB | none | none |
| io.github.andreibachim.shortcut | not known | none | 2 MB | whole home (host) | none |
| io.github.anil_e.Codd | not known | none | 2 MB | none | none |
| io.github.ans_ibrahim.Memento | not known | none | 2 MB | none | none |
| io.github.antimicrox.antimicrox | not known | none | 76 KB | whole home (home) | none |
| io.github.appoutlet.GameOutlet | yes | none | 2 MB | none | none |
| io.github.archisman_panigrahi.QuickBib | yes | none | 77 KB | none | none |
| io.github.archisman_panigrahi.typhoon | yes | none | 4 MB | none | none |
| io.github.archisman_panigrahi.wombat | yes | none | 2 MB | none | none |
| io.github.arijanj.Mimic | not known | none | 2 MB | none | none |
| io.github.arunsivaramanneo.GPUViewer | not known | none | 2 MB | none | none |
| io.github.ashbuk.dabri | not known | none | 44 KB | none | none |
| io.github.astralvixen.geforce-infinity | not known | none | 4 MB | none | none |
| io.github.athanor_dev.athanor-launcher | yes | none | 2 MB | none | none |
| io.github.avomar.dev-toolbox | yes | none | 2 MB | none | none |
| io.github.b1ngggg.CloudMusicPlayer | yes | none | 5 MB | none | none |
| io.github.b43NnUNF4vidFYFhpqaLWy2ANawtRbMtUXZY9Pf.jumpdf | not known | none | 2 MB | none | none |
| io.github.babaissarkar.ssplot | yes | none | 40 KB | none | none |
| io.github.bacmanni.jellytune | not known | none | 2 MB | none | none |
| io.github.bardiakz.Qrypt | yes | none | 2 MB | none | none |
| io.github.basshift.Recall | not known | none | 2 MB | none | none |
| io.github.bcpierce00.unison | yes | `~/.unison` (0 B) | 40 KB | whole home (home)<br>~/.var/app | ~/.var/app |
| io.github.bendik.Zodia | yes | none | 2 MB | none | none |
| io.github.benini.scid | not known | `~/.scid5.2` (12 KB) | 40 KB | whole home (home) | none |
| io.github.benjamimgois.goverlay | not known | `~/.config/lsfg-vk` (0 B), empty, made by Flatpak at start | 18 MB | ~/.config/MangoHud<br>~/.config/vkBasalt<br>~/.config/lsfg-vk<br>~/.var/app/com.valvesoftware.Steam<br>~/.config/vkSumi | ~/.config/MangoHud<br>~/.config/vkBasalt<br>~/.var/app/com.valvesoftware.Steam<br>~/.config/vkSumi |
| io.github.berarma.Oversteer | not known | none | 106 KB | none | none |
| io.github.bgrabitmap.LazPaint | not known | none | 64 KB | none | none |
| io.github.bhack.mini-eq | not known | none | 2 MB | none | none |
| io.github.bigbigmdm.imsprog | not known | none | 77 KB | none | none |
| io.github.bishop_333.omega-engine | not known | none | 2 MB | none | none |
| io.github.bitpainter75.ferrumpix | not known | none | 3 MB | none | none |
| io.github.bkbilly.lnxlink | exited | `~/Documents/LNXlink` (1 KB) | 45 KB | ~/Documents/LNXlink | none |
| io.github.bkueng.qMasterPassword | yes | none | 76 KB | none | none |
| io.github.bommbomm34.latindefense | yes | none | 3 MB | none | none |
| io.github.bothlab.omerewriter | yes | none | 2 MB | whole home (home) | none |
| io.github.bothlab.pomidaq | yes | none | 2 MB | whole home (home) | none |
| io.github.brainstormtrooper.facteur | yes | none | 2 MB | none | none |
| io.github.breadmakesyoufull.baseconvert | yes | none | 77 KB | none | none |
| io.github.breadmakesyoufull.bpm2fps | yes | none | 77 KB | none | none |
| io.github.brunoanc.eternalmodmanager | yes | none | 2 MB | none | none |
| io.github.brunofin.Cohesion | not known | none | 4 MB | none | none |
| io.github.brunoherbelin.Vimix | exited | none | 3 MB | ~/.var/app/io.github.brunoherbelin.Vimix/.config/vimix (persist) | none |
| io.github.bujjuisabee.shimelinux | not known | none | 287 KB | none | none |
| io.github.buonhobo.Katharsis | yes | none | 2 MB | none | none |
| io.github.bytezz.IPLookup | not known | none | 2 MB | none | none |
| io.github.carterbox.Electricity_Clock | yes | none | 2 MB | none | none |
| io.github.catpieleaf.Stud | not known | none | 304 KB | none | none |
| io.github.cboxdoerfer.FSearch | not known | none | 45 KB | whole home (host) | none |
| io.github.cdrummond.melodeon | yes | none | 4 MB | none | none |
| io.github.celluloid_player.Celluloid | not known | none | 2 MB | none | none |
| io.github.cgueret.Scriptorium | not known | none | 2 MB | none | none |
| io.github.chidiwilliams.Buzz | not known | none | 6 MB | none | none |
| io.github.chilledheart.yass | yes | none | 77 KB | ~/.var/app/io.github.chilledheart.yass/.yass (persist) | none |
| io.github.chimi70.cosmic-expansion | yes | none | 3 MB | none | none |
| io.github.chnapy.pkvault | not known | none | 3 MB | none | none |
| io.github.ciromattia.kcc | not known | none | 77 KB | whole home (home) | none |
| io.github.cleomenezesjr.Serigy | not known | none | 2 MB | none | none |
| io.github.cleomenezesjr.aurea | yes | none | 2 MB | whole home (home) | none |
| io.github.cloose.CuteMarkEd | yes | none | 756 KB | none | none |
| io.github.cmus.cmus | exited | none | 43 KB | none | none |
| io.github.coccinelle.coccinelle | exited | none | 72 KB | whole home (host) | none |
| io.github.comicalsoftwares.antimatter | not known | none | 80 KB | none | none |
| io.github.congard.qnvsm | not known | none | 76 KB | none | none |
| io.github.cortex_command_community.Cortex-Command-Community-Project | yes | none | 2 MB | none | none |
| io.github.cosmic_utils.Examine | not known | none | 2 MB | none | none |
| io.github.cosmic_utils.camera | not known | `~/.config/cosmic` (0 B), empty, made by Flatpak at start | 4 MB | ~/.config/cosmic | none |
| io.github.ctlcltd.e2se | yes | none | 77 KB | whole home (host) | none |
| io.github.cudatext.CudaText-Qt | not known | none | 5 MB | whole home (home) | none |
| io.github.cxong.cdogs-sdl | exited | none | 41 KB | none | none |
| io.github.dagargo.Elektroid | yes | `~/.config/elektroid` (1 KB) | 40 KB | whole home (home) | none |
| io.github.daid.EmptyEpsilon | yes | none | 41 KB | none | none |
| io.github.dalerank.Akhenaten | yes | none | 2 MB | whole home (home) | none |
| io.github.daniacosta_dev.AuroraMediaPlayer | not known | none | 2 MB | none | none |
| io.github.danst0.passwordgenerator | not known | none | 2 MB | none | none |
| io.github.davidoc26.wallpaper_selector | not known | none | 2 MB | none | none |
| io.github.db_mobile.resonance | not known | none | 2 MB | none | none |
| io.github.ddanilov.soundscape | yes | none | 73 KB | none | none |
| io.github.deaen.awesomecalculator | not known | none | 4 MB | none | none |
| io.github.debasish_patra_1987.linuxthemestore | not known | none | 2 MB | ~/.local/share/icons<br>~/.local/share/themes<br>~/.local/share/wallpapers | ~/.local/share/icons<br>~/.local/share/themes<br>~/.local/share/wallpapers |
| io.github.denysmb.klaro | yes | none | 2 MB | none | none |
| io.github.denysmb.unify | not known | none | 2 MB | none | none |
| io.github.denzilferreira.asteroid_shooter | exited | none | 39 KB | none | none |
| io.github.deterous.redumper-gui | yes | none | 2 MB | none | none |
| io.github.dfandrich.gpscorrelate | yes | none | 41 KB | none | none |
| io.github.dgsasha.Remembrance | not known | none | 2 MB | none | none |
| io.github.dida_code.OpstaKultura | yes | none | 2 MB | none | none |
| io.github.didley.CamOverlay | yes | none | 4 MB | none | none |
| io.github.diegoivan.GaticTacToe | yes | none | 2 MB | none | none |
| io.github.diegoivan.pdf_metadata_editor | not known | none | 2 MB | none | none |
| io.github.diegoivanme.flowtime | yes | none | 4 MB | none | none |
| io.github.diegopvlk.Cine | not known | none | 2 MB | none | none |
| io.github.diegopvlk.Dosage | not known | none | 2 MB | none | none |
| io.github.diegopvlk.Tomatillo | not known | none | 4 MB | none | none |
| io.github.dimtpap.coppwr | not known | none | 2 MB | none | none |
| io.github.divverent.aaaaxy | yes | none | 2 MB | none | none |
| io.github.dlippok.photometric-viewer | yes | none | 2 MB | none | none |
| io.github.dman95.SASM | yes | none | 97 KB | none | none |
| io.github.dosbox-staging | not known | none | 2 MB | whole home (home) | none |
| io.github.doukutsu_rs.doukutsu-rs | yes | none | 2 MB | none | none |
| io.github.dp0sk.Crosspipe | not known | none | 2 MB | none | none |
| io.github.dprietob.queue | not known | none | 2 MB | none | none |
| io.github.dragonGR.Dropzone | yes | none | 2 MB | none | none |
| io.github.dtsudo.ChessCompStompWithHacks | not known | none | 3 MB | none | none |
| io.github.dtsudo.SymbiosisChess | yes | none | 2 MB | none | none |
| io.github.dtsudo.TuxPlanetSpeedrunAnyPercent | yes | none | 3 MB | none | none |
| io.github.dubstar_04.design | not known | none | 2 MB | none | none |
| io.github.dummerle.rare | not known | `~/Games` (0 B), empty, made by Flatpak at start | 145 KB | ~/.local/share/applications<br>~/.local/share/Steam<br>~/Games<br>~/.local/share/umu | ~/.local/share/applications<br>~/.local/share/Steam<br>~/.local/share/umu |
| io.github.dvlv.boxbuddyrs | not known | none | 2 MB | whole home (home) | none |
| io.github.dweymouth.supersonic | not known | none | 41 KB | none | none |
| io.github.dxx_rebirth.dxx-rebirth | yes | none | 42 KB | none | none |
| io.github.dyegoaurelio.simple-wireplumber-gui | not known | `~/.config/wireplumber` (0 B), empty, made by Flatpak at start | 2 MB | ~/.config/wireplumber | none |
| io.github.dynobo.sphereview | yes | none | 2 MB | none | none |
| io.github.dzheremi2.lrcmake-gtk | yes | none | 4 MB | whole home (host) | none |
| io.github.ebonjaeger.bluejay | not known | none | 2 MB | none | none |
| io.github.ec_.Quake3e.OpenArena | not known | none | 2 MB | none | none |
| io.github.ecotubehq.player | not known | none | 9 MB | none | none |
| io.github.edewin.corex | not known | none | 92 KB | none | none |
| io.github.eduszesz.Evangelion | exited | none | 2 MB | none | none |
| io.github.efogdev.mpris-timer | not known | none | 2 MB | none | none |
| io.github.eiskaltdcpp.eiskaltdcpp | yes | none | 1 MB | none | none |
| io.github.elahpeca.Eigen | yes | none | 2 MB | none | none |
| io.github.elasota.aerofoil | yes | none | 2 MB | none | none |
| io.github.electronstudio.WeylusCommunityEdition | not known | none | 3 MB | none | none |
| io.github.ellie_commons.sequeler | yes | none | 47 KB | none | none |
| io.github.eminfedar.vaktisalah-gtk-rs | yes | none | 2 MB | none | none |
| io.github.endless_sky.endless_sky | not known | none | 2 MB | none | none |
| io.github.enginkirmaci.lumux | not known | none | 4 MB | none | none |
| io.github.epasveer.seer | yes | none | 76 KB | whole home (host) | none |
| io.github.eqonomize.eqonomize | yes | none | 90 KB | none | none |
| io.github.erenseymen.android-tv-remote | not known | none | 2 MB | none | none |
| io.github.essentialist_app.essentialist | exited | none | 40 KB | none | none |
| io.github.eteran.edb-debugger | yes | none | 78 KB | none | none |
| io.github.everestapi.Olympus | not known | none | 3 MB | whole home (home)<br>~/.var/app/com.valvesoftware.Steam/data/Steam/steamapps/common/Celeste | ~/.var/app/com.valvesoftware.Steam/data/Steam/steamapps/common/Celeste |
| io.github.ezQuake | yes | none | 18 MB | ~/.var/app/io.github.ezQuake/.ezquake (persist) | none |
| io.github.f3d_app.f3d | not known | none | 51 MB | whole home (home) | none |
| io.github.fabiangreffrath.Doom | not known | none | 50 KB | none | none |
| io.github.fabrialberio.pinapp | not known | `~/.config/autostart` (0 B), empty, made by Flatpak at start | 2 MB | ~/.local/share/applications<br>~/.config/autostart<br>~/.local/share/applications | ~/.local/share/applications<br>~/.local/share/applications |
| io.github.falldaemon.engplayer | not known | none | 4 MB | none | none |
| io.github.faridjaff.StickyNotesCanvas | not known | none | 4 MB | none | none |
| io.github.fastrizwaan.WebkitWord | yes | none | 2 MB | none | none |
| io.github.fastrizwaan.WineCharm | not known | none | 343 MB | ~/.local/share/applications<br>~/.wine<br>~/.var/app/io.github.fastrizwaan.WineZGUI/data/winezgui | ~/.local/share/applications<br>~/.wine<br>~/.var/app/io.github.fastrizwaan.WineZGUI/data/winezgui |
| io.github.fastrizwaan.WineZGUI | not known | none | 336 MB | ~/.var/app/com.usebottles.bottles/data/bottles<br>~/.wine<br>~/.var/app/com.playonlinux.PlayOnLinux4/data/PlayOnLinux/wineprefix<br>~/.var/app/org.winehq.Wine/data/wine<br>~/.local/share/applications<br>~/Games<br>~/.var/app/org.phoenicis.playonlinux/.Phoenicis/containers/wineprefix | ~/.var/app/com.usebottles.bottles/data/bottles<br>~/.wine<br>~/.var/app/com.playonlinux.PlayOnLinux4/data/PlayOnLinux/wineprefix<br>~/.var/app/org.winehq.Wine/data/wine<br>~/.local/share/applications<br>~/Games<br>~/.var/app/org.phoenicis.playonlinux/.Phoenicis/containers/wineprefix |
| io.github.ferraridamiano.ConverterNOW | not known | none | 2 MB | none | none |
| io.github.fezlight.mine4ease | yes | none | 4 MB | none | none |
| io.github.fidele007.akkhara | yes | none | 28 MB | none | none |
| io.github.finefindus.Hieroglyphic | not known | none | 2 MB | none | none |
| io.github.fizzyizzy05.binary | not known | none | 2 MB | none | none |
| io.github.fjrevoredo.mini-diarium | not known | none | 146 KB | none | none |
| io.github.fkinoshita.Telegraph | not known | none | 2 MB | none | none |
| io.github.flattool.Ignition | not known | `~/.config/autostart` (0 B), empty, made by Flatpak at start | 2 MB | ~/.config/autostart | none |
| io.github.flattool.Warehouse | not known | none | 2 MB | ~/.var/app | ~/.var/app |
| io.github.fm_elpac.pmim_ibus | yes | none | 20 MB | none | none |
| io.github.focustimerhq.FocusTimer | not known | none | 4 MB | none | none |
| io.github.foldynl.QLog | not known | `~/.qlogPZVLxt` (0 B) | 3 MB | whole home (home) | none |
| io.github.forkgram.tdesktop | not known | none | 17 MB | none | none |
| io.github.fragglet.sdl_sopwith | yes | none | 2 MB | none | none |
| io.github.fralonra.PpdEditor | yes | none | 2 MB | whole home (home) | none |
| io.github.fralonra.WgShadertoy | yes | none | 2 MB | whole home (host) | none |
| io.github.friesi23.mhabit | not known | none | 2 MB | none | none |
| io.github.gaheldev.Millisecond | not known | none | 2 MB | none | none |
| io.github.gamingdoom.Datcord | not known | none | 30 MB | ~/.var/app/io.github.gamingdoom.Datcord/.datcord (persist) | none |
| io.github.garglk.Gargoyle | yes | none | 77 KB | whole home (home) | none |
| io.github.garrett_webb.terminalpolyominos | yes | none | 2 MB | none | none |
| io.github.gen2brain.cbconvert | yes | none | 41 KB | none | none |
| io.github.georgewoodall82.jsymphonic | yes | `~/.java` (20 KB) | 41 KB | whole home (host) | none |
| io.github.gerryferdinandus.bittorrent-tracker-editor | yes | none | 76 KB | whole home (home) | none |
| io.github.gessendarien.petra-clipboard | yes | none | 77 KB | none | none |
| io.github.getnf.embellish | not known | none | 2 MB | ~/.local/share/fonts | ~/.local/share/fonts |
| io.github.giantpinkrobots.bootqt | not known | none | 73 KB | whole home (host) | none |
| io.github.giantpinkrobots.flatsweep | not known | none | 2 MB | ~/.var/app | ~/.var/app |
| io.github.giantpinkrobots.varia | not known | none | 2 MB | none | none |
| io.github.gillesdegottex.FMIT | yes | none | 2 MB | none | none |
| io.github.gimletlove.imagecompare | yes | none | 2 MB | none | none |
| io.github.glaumar.QRookie | not known | none | 2 MB | ~/.var/app/io.github.glaumar.QRookie/.android (persist) | none |
| io.github.glitterware.Passy | yes | `~/.config/BraveSoftware` (398 B)<br>`~/.config/chromium` (398 B)<br>`~/.config/google-chrome` (398 B)<br>`~/.config/microsoft-edge` (398 B)<br>`~/.mozilla` (268 B)<br>`~/Passy` (12 MB) | 2 MB | ~/Documents/Passy<br>~/Passy<br>~/.config/BraveSoftware/Brave-Browser/NativeMessagingHosts<br>~/.mozilla/native-messaging-hosts<br>~/.config/microsoft-edge/NativeMessagingHosts<br>~/.config/google-chrome/NativeMessagingHosts<br>~/.config/chromium/NativeMessagingHosts | ~/Documents/Passy |
| io.github.gnacho.Scribe | not known | none | 2 MB | none | none |
| io.github.gnoooo.typst-ide | not known | none | 156 KB | none | none |
| io.github.gnostiko.ready2rip | not known | none | 2 MB | none | none |
| io.github.go_musicfox.go-musicfox | exited | none | 93 KB | none | none |
| io.github.gopher64.gopher64 | not known | none | 41 KB | none | none |
| io.github.grangerhub.Tremulous | not known | none | 3 MB | ~/.var/app/io.github.grangerhub.Tremulous/.tremulous (persist) | none |
| io.github.greykaizen.tur | yes | none | 2 MB | none | none |
| io.github.gtkwave.GTKWave | yes | none | 45 KB | whole home (home) | none |
| io.github.guillaumechereau.Goxel | not known | none | 2 MB | none | none |
| io.github.gutopardini.wayshot | not known | none | 2 MB | none | none |
| io.github.h8moss.progressive | yes | none | 2 MB | none | none |
| io.github.hafmed.Basic-Numerical-Methods-qml | yes | none | 3 MB | none | none |
| io.github.hafmed.Hydraulics-Channel-GVF | yes | none | 77 KB | none | none |
| io.github.hafmed.TP-Labo-Hyd | yes | none | 3 MB | none | none |
| io.github.hafmed.Thakir-Prayer-Times | exited | none | 76 KB | none | none |
| io.github.hafmed.Water-Hammer-Simulation | yes | none | 77 KB | none | none |
| io.github.hakandundar34coding.system-monitoring-center | not known | none | 47 KB | none | none |
| io.github.hakuneko.HakuNeko | not known | none | 3 MB | whole home (home) | none |
| io.github.halfmexican.Mingle | yes | none | 2 MB | none | none |
| io.github.hamza_algohary.Coulomb | not known | none | 2 MB | none | none |
| io.github.heathcliff26.go-minesweeper | not known | none | 2 MB | none | none |
| io.github.heathcliff26.turbo-clicker | not known | none | 77 KB | none | none |
| io.github.hedge_dev.hedgemodmanager | not known | none | 40 KB | ~/.steam/steam/steamapps<br>~/.config/UnleashedRecomp<br>~/.local/share/Steam/steamapps<br>~/Games/Heroic | ~/.steam/steam/steamapps<br>~/.config/UnleashedRecomp<br>~/.local/share/Steam/steamapps<br>~/Games/Heroic |
| io.github.heidefinnischen.cuneo | yes | none | 2 MB | none | none |
| io.github.helpseeker.Gyre | yes | none | 46 KB | none | none |
| io.github.hepfnepf.blutfest | exited | none | 41 KB | none | none |
| io.github.hernantz.timezones | not known | none | 2 MB | none | none |
| io.github.herve4m.Hexkudo | yes | none | 2 MB | none | none |
| io.github.herve4m.Length | not known | none | 2 MB | none | none |
| io.github.hihebark.QuranReader | yes | none | 2 MB | none | none |
| io.github.hkdb.Aerion | not known | none | 3 MB | none | none |
| io.github.hmlendea.geforcenow-electron | not known | none | 2 MB | none | none |
| io.github.hoisasa.SharksEmpire-English | yes | none | 3 MB | none | none |
| io.github.horsicq.detect-it-easy | yes | none | 77 KB | none | none |
| io.github.hrkfdn.ncspot | not known | none | 41 KB | none | none |
| io.github.hrniels.Eventix | yes | none | 2 MB | none | none |
| io.github.htkhiem.Euphonica | not known | none | 2 MB | none | none |
| io.github.huderlem.porymap | yes | none | 76 KB | none | none |
| io.github.hugomg.xjump-sdl | yes | none | 2 MB | none | none |
| io.github.hurricangame.hurrican | exited | none | 42 KB | none | none |
| io.github.hvdwofl.jExifToolGUI | not known | none | 40 KB | none | none |
| io.github.hydrusnetwork.hydrus | yes | `~/Hydrus` (2 MB) | 77 KB | ~/Hydrus | none |
| io.github.hypengw.Qcm | yes | none | 3 MB | none | none |
| io.github.iSlammedMyKindle.godotGem | not known | none | 3 MB | none | none |
| io.github.idescriptor.iDescriptor | not known | none | 2 MB | none | none |
| io.github.idevecore.Valuta | not known | none | 2 MB | none | none |
| io.github.igaldino.CoyoteTM | yes | none | 73 KB | ~/.var/app/io.github.igaldino.CoyoteTM/coyotetm (persist)<br>~/.var/app/io.github.igaldino.CoyoteTM/key.db (persist) | none |
| io.github.igorlogius.scr2ppm | not known | none | 41 KB | none | none |
| io.github.ihhub.Fheroes2 | not known | none | 41 KB | none | none |
| io.github.iionel.Visu | yes | none | 2 MB | none | none |
| io.github.ilius.pyglossary | yes | none | 47 KB | ~/.var/app/io.github.ilius.pyglossary/.pyglossary (persist) | none |
| io.github.ilya_zlobintsev.LACT | not known | none | 46 KB | none | none |
| io.github.insilmaril.vym | yes | none | 77 KB | none | none |
| io.github.intoolswetrust.JSignPdf | not known | none | 2 MB | none | none |
| io.github.iptux_src.iptux | yes | none | 41 KB | whole home (home) | none |
| io.github.itprojects.MasVisGtk | yes | none | 4 MB | whole home (home) | none |
| io.github.ja2_stracciatella.JA2-Stracciatella | yes | none | 42 KB | ~/.var/app/io.github.ja2_stracciatella.JA2-Stracciatella/.ja2 (persist) | none |
| io.github.jacalz.hegelmote | yes | none | 2 MB | none | none |
| io.github.jacalz.rymdport | yes | none | 2 MB | none | none |
| io.github.jardon.Outlet | yes | none | 2 MB | ~/.var/app | ~/.var/app |
| io.github.java_decompiler.jd-gui | yes | `~/.java` (20 KB) | 42 KB | whole home (host) | none |
| io.github.jchempaint.JChemPaint | yes | `~/.java` (18 KB)<br>`~/.jchempaint` (0 B) | 40 KB | whole home (home) | none |
| io.github.jeffshee.Hidamari | not known | none | 47 KB | none | none |
| io.github.jliljebl.Flowblade | not known | none | 2 MB | whole home (host) | none |
| io.github.jmberesford.Retrom | yes | none | 2 MB | none | none |
| io.github.johannesboehler2.BmiCalculator | yes | none | 2 MB | none | none |
| io.github.johnfactotum.Runemaster | yes | none | 2 MB | none | none |
| io.github.jonmagon.kdiskmark | not known | none | 76 KB | whole home (host) | none |
| io.github.jorchube.monitorets | not known | none | 2 MB | none | none |
| io.github.jordanl2.ModularCalculator | yes | none | 79 KB | none | none |
| io.github.josephmawa.Bella | not known | none | 2 MB | none | none |
| io.github.josephmawa.Egghead | not known | none | 2 MB | none | none |
| io.github.josephmawa.EncodingExplorer | yes | none | 2 MB | none | none |
| io.github.josephmawa.Gauge | yes | none | 2 MB | none | none |
| io.github.josephmawa.SpellingBee | not known | none | 2 MB | none | none |
| io.github.josephmawa.TextCompare | yes | none | 2 MB | none | none |
| io.github.jotd666.gods-deluxe | yes | none | 40 KB | none | none |
| io.github.juancarlosbernal.FolderPlay | not known | none | 4 MB | none | none |
| io.github.juergenfleiss.aTrain | not known | none | 106 KB | none | none |
| io.github.julian_hochhaus.LG4X_V2 | yes | none | 123 KB | none | none |
| io.github.justinrdonnelly.bouncer | not known | none | 2 MB | none | none |
| io.github.kaii_lb.hgui | yes | none | 2 MB | none | none |
| io.github.kalaksi.Lightkeeper | yes | none | 2 MB | none | none |
| io.github.kaschpal.timetable | yes | none | 45 KB | none | none |
| io.github.kelvinnovais.Kasasa | not known | none | 2 MB | none | none |
| io.github.khaled_0.TubeSync | yes | none | 2 MB | none | none |
| io.github.klassenserver7b.danceinterpreter-rs | yes | none | 2 MB | none | none |
| io.github.kolunmi.Bazaar | not known | none | 53 MB | ~/.var/app<br>~/.local/share/flatpak | ~/.var/app<br>~/.local/share/flatpak |
| io.github.kotatogram | not known | none | 18 MB | none | none |
| io.github.kovzol.bibref | yes | none | 80 KB | none | none |
| io.github.kovzol.geogebra-discovery | not known | none | 44 KB | none | none |
| io.github.kriptolix.Poliedros | not known | none | 2 MB | none | none |
| io.github.ksharindam.chemcanvas | not known | none | 77 KB | none | none |
| io.github.ktgw0316.LightZone | not known | none | 65 KB | ~/.var/app/io.github.ktgw0316.LightZone/.java (persist)<br>~/.var/app/io.github.ktgw0316.LightZone/.lzncache (persist) | none |
| io.github.kukuruzka165.materialgram | not known | none | 21 MB | none | none |
| io.github.kyuyrii.meganimus | yes | none | 79 KB | none | none |
| io.github.kyuyrii.zordeer | not known | none | 116 KB | whole home (home) | none |
| io.github.labbots.NiimPrintX | yes | none | 40 KB | whole home (host) | none |
| io.github.labsquare.CutePeaks | yes | none | 63 KB | none | none |
| io.github.ladaapp.lada | not known | none | 2 MB | none | none |
| io.github.lanmessenger.lmc | yes | none | 2 MB | none | none |
| io.github.laserlicht.TowerOops | yes | none | 2 MB | none | none |
| io.github.lavenderdotpet.LibreQuake | not known | none | 42 KB | none | none |
| io.github.lawstorant.boxflat | not known | none | 2 MB | ~/.var/app/io.github.lawstorant.boxflat/.config (persist) | none |
| io.github.leo030303.drizzle | yes | none | 2 MB | none | none |
| io.github.leolost2605.emergency-alerts | yes | none | 2 MB | none | none |
| io.github.leolost2605.gradebook | yes | none | 2 MB | none | none |
| io.github.lethal_guitar.RigelEngine | yes | none | 41 KB | none | none |
| io.github.letslearn_app.letslearn | yes | none | 3 MB | none | none |
| io.github.libvibrant.vibrantLinux | not known | none | 73 KB | none | none |
| io.github.limo_app.limo | not known | none | 64 KB | whole home (home)<br>~/.var/app/com.valvesoftware.Steam | ~/.var/app/com.valvesoftware.Steam |
| io.github.lincity_ng.lincity-ng | not known | none | 41 KB | none | none |
| io.github.linx_systems.ClamUI | not known | none | 2 MB | whole home (host) | none |
| io.github.listen1.Listen1 | yes | none | 2 MB | none | none |
| io.github.lloura.DuelPy | yes | none | 2 MB | none | none |
| io.github.lluciocc.Vish | not known | none | 77 KB | none | none |
| io.github.lo2dev.Echo | not known | none | 2 MB | none | none |
| io.github.loot.loot | not known | none | 78 KB | ~/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/compatdata<br>~/.local/share/Steam/steamapps/compatdata<br>~/.var/app/org.openmw.OpenMW/config/openmw/openmw.cfg<br>~/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/common<br>~/.config/openmw/openmw.cfg<br>~/Games/Heroic<br>~/.steam/steam/steamapps/common<br>~/.local/share/Steam/steamapps/common | ~/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/compatdata<br>~/.local/share/Steam/steamapps/compatdata<br>~/.var/app/org.openmw.OpenMW/config/openmw/openmw.cfg<br>~/.var/app/com.valvesoftware.Steam/.local/share/Steam/steamapps/common<br>~/.config/openmw/openmw.cfg<br>~/Games/Heroic<br>~/.steam/steam/steamapps/common<br>~/.local/share/Steam/steamapps/common |
| io.github.lruzicka.Needly | yes | none | 41 KB | none | none |
| io.github.ltiber.Pwall | yes | `~/.pwall` (79 B) | 40 KB | whole home (host) | none |
| io.github.luandevcodes.Crimson | not known | none | 77 KB | none | none |
| io.github.lullabyX.sone | not known | none | 4 MB | none | none |
| io.github.lxndr.gswatcher | yes | none | 2 MB | none | none |
| io.github.maddecoder.Classic-RBDOOM-3-BFG | not known | none | 2 MB | ~/.var/app/io.github.maddecoder.Classic-RBDOOM-3-BFG/.doombfa (persist) | none |
| io.github.magnush.mhWaveEdit | yes | none | 40 KB | none | none |
| io.github.mak448a.QTCord | yes | none | 77 KB | none | none |
| io.github.maniacx.BudsLink | not known | none | 2 MB | none | none |
| io.github.manisandro.gImageReader | not known | none | 47 KB | whole home (home) | none |
| io.github.marco_calautti.DeltaPatcher | not known | none | 40 KB | whole home (host) | none |
| io.github.marcopcabrera.HiFiDvdMaker | yes | none | 4 MB | none | none |
| io.github.martchus.syncthingtray | not known | none | 303 KB | whole home (home) | none |
| io.github.martinrotter.rssguard | not known | none | 3 MB | none | none |
| io.github.martinrotter.rssguardlite | not known | none | 1 MB | none | none |
| io.github.martinrotter.textosaurus | yes | none | 64 KB | whole home (host) | none |
| io.github.masakk1.press | yes | none | 4 MB | none | none |
| io.github.masterbillwoo.RiseOfThePenguinsGB | yes | none | 3 MB | none | none |
| io.github.mbugni.AliensEradicationTC | not known | none | 4 MB | none | none |
| io.github.mcthesw.easy-nats | yes | none | 2 MB | none | none |
| io.github.meehow.Receiver | not known | none | 4 MB | none | none |
| io.github.megakode.Wallrus | yes | none | 2 MB | none | none |
| io.github.meypod.al-quran | yes | none | 2 MB | none | none |
| io.github.mezoahmedii.Picker | yes | none | 2 MB | none | none |
| io.github.mfat.jottr | yes | none | 2 MB | whole home (home) | none |
| io.github.mfat.sshpilot | not known | `~/.ssh` (0 B), empty, made by Flatpak at start | 2 MB | ~/.ssh | none |
| io.github.mfat.tvhplayer | not known | none | 2 MB | none | none |
| io.github.mhhemati0.WebArchive | not known | none | 2 MB | none | none |
| io.github.mhogomchungu.media-downloader | not known | none | 313 KB | none | none |
| io.github.mhogomchungu.sirikali | not known | none | 77 KB | none | none |
| io.github.microgamercz.piki | yes | none | 2 MB | none | none |
| io.github.mightycreak.Diffuse | yes | none | 44 KB | whole home (home) | none |
| io.github.mihnea_radulescu.imagefanreloaded | not known | none | 2 MB | none | none |
| io.github.mihnea_radulescu.passwordsecure | yes | none | 2 MB | ~/.var/app/io.github.mihnea_radulescu.passwordsecure/EncryptedData (persist) | none |
| io.github.mihnea_radulescu.quickpdfjoin | not known | none | 2 MB | none | none |
| io.github.mike632t.x11-calc | not known | none | 42 KB | none | none |
| io.github.milkshiift.GoofCord | not known | none | 4 MB | none | none |
| io.github.mimoguz.TriPeaks-GDX | yes | none | 2 MB | none | none |
| io.github.mimoguz.tripeaks_neue | yes | none | 4 MB | none | none |
| io.github.mki1967.mki3dgame | yes | none | 2 MB | none | none |
| io.github.mlm_games.asteroids_revenge | yes | none | 3 MB | none | none |
| io.github.mlm_games.cavern-cravers | yes | none | 3 MB | none | none |
| io.github.mlm_games.free-the-bugs | yes | none | 3 MB | none | none |
| io.github.mlm_games.imagot | yes | none | 3 MB | none | none |
| io.github.mlm_games.mages | yes | none | 2 MB | none | none |
| io.github.mlm_games.plutonic | yes | none | 3 MB | none | none |
| io.github.mlm_games.pomodorot | not known | none | 3 MB | none | none |
| io.github.mlm_games.yadaw | not known | none | 40 KB | none | none |
| io.github.mmarco94.tambourine | not known | none | 2 MB | none | none |
| io.github.mmp.Vice | yes | none | 2 GB | none | none |
| io.github.monsler.Kalorite | exited | none | 2 MB | none | none |
| io.github.moonlight_mod.moonlight-installer | not known | `~/.config/moonlight-mod` (0 B), empty, made by Flatpak at start | 2 MB | ~/.config/discordcanary<br>~/.var/app/com.discordapp.Discord<br>~/.config/discordptb<br>~/.config/discord<br>~/.local/share/flatpak/app/com.discordapp.Discord<br>~/.config/discorddevelopment<br>~/.local/share/DiscordCanary<br>~/.local/share/DiscordPTB<br>~/.local/share/DiscordDevelopment<br>~/.local/share/flatpak/overrides<br>~/.local/share/Discord<br>~/.local/share/flatpak/app/com.discordapp.DiscordCanary<br>~/.config/moonlight-mod<br>~/.var/app/com.discordapp.DiscordCanary | ~/.config/discordcanary<br>~/.var/app/com.discordapp.Discord<br>~/.config/discordptb<br>~/.config/discord<br>~/.local/share/flatpak/app/com.discordapp.Discord<br>~/.config/discorddevelopment<br>~/.local/share/DiscordCanary<br>~/.local/share/DiscordPTB<br>~/.local/share/DiscordDevelopment<br>~/.local/share/flatpak/overrides<br>~/.local/share/Discord<br>~/.local/share/flatpak/app/com.discordapp.DiscordCanary<br>~/.var/app/com.discordapp.DiscordCanary |
| io.github.moooossee.Moose | not known | none | 3 MB | none | none |
| io.github.mpc_qt.mpc-qt | not known | none | 2 MB | none | none |
| io.github.mpobaschnig.Vaults | not known | none | 2 MB | whole home (host) | none |
| io.github.mrgilfy.leggio | yes | none | 2 MB | none | none |
| io.github.mrmyhuang.cbetar2 | yes | `~/.cbetar2` (0 B)<br>`~/.pki` (64 KB) | 7 MB | whole home (home) | none |
| io.github.mrstickypiston.stickyhours | yes | none | 40 KB | none | none |
| io.github.mrvladus.List | not known | none | 2 MB | whole home (home) | none |
| io.github.msx80.DoorsOfDoomOmicron | yes | none | 2 MB | none | none |
| io.github.msx80.turnsofwar | yes | none | 2 MB | none | none |
| io.github.mukonqi.nottodbox | exited | `~/Desktop/Nottodbox` (0 B), empty, made by Flatpak at start | 77 KB | none | none |
| io.github.muse_sequencer.Muse | not known | none | 86 KB | whole home (home) | none |
| io.github.myst6re.makoureactor | yes | none | 2 MB | whole home (home) | none |
| io.github.nabbisen.Logolig | yes | none | 2 MB | none | none |
| io.github.nacho.mundi | not known | none | 2 MB | none | none |
| io.github.nacho.teclas | not known | none | 2 MB | none | none |
| io.github.naikari.Naikari | exited | none | 2 MB | none | none |
| io.github.najepaliya.kleaner | yes | none | 12 MB | none | none |
| io.github.namhyung.dwarview | exited | none | 40 KB | none | none |
| io.github.narunlifescience.AlphaPlot | yes | none | 64 KB | whole home (home) | none |
| io.github.nate_xyz.Conjure | yes | none | 2 MB | none | none |
| io.github.nate_xyz.Paleta | yes | none | 2 MB | none | none |
| io.github.nate_xyz.Resonance | yes | none | 4 MB | none | none |
| io.github.nearinfinitybrowser.nearinfinity | yes | `~/.java` (20 KB) | 40 KB | whole home (host) | none |
| io.github.neil_morrison44.pocket-sync | yes | none | 3 MB | none | none |
| io.github.nelson_lang.Nelson | yes | `~/.Nelson` (0 B)<br>`~/Documents/Nelson` (0 B)<br>`~/Nelson` (0 B) | 77 KB | whole home (home) | none |
| io.github.nest_desktop.nest-desktop | yes | none | 2 MB | none | none |
| io.github.nikelaz.CTLDash | yes | none | 2 MB | none | none |
| io.github.nokse22.Exhibit | not known | none | 8 MB | none | none |
| io.github.nokse22.asciidraw | not known | none | 2 MB | none | none |
| io.github.nokse22.high-tide | not known | none | 4 MB | none | none |
| io.github.nokse22.inspector | not known | none | 2 MB | none | none |
| io.github.nokse22.minitext | not known | none | 2 MB | none | none |
| io.github.nokse22.teleprompter | yes | none | 2 MB | none | none |
| io.github.nokse22.trivia-quiz | not known | none | 2 MB | none | none |
| io.github.nokse22.ultimate-tic-tac-toe | yes | none | 2 MB | none | none |
| io.github.noobping.keycord | yes | none | 2 MB | none | none |
| io.github.noobping.listenmoe | yes | none | 2 MB | none | none |
| io.github.nostar.DroidStar | yes | none | 10 MB | none | none |
| io.github.noxworld_dev.OpenNox | yes | none | 303 KB | whole home (home) | none |
| io.github.nozwock.Packet | not known | none | 2 MB | ~/.local/share/nautilus-python/extensions | ~/.local/share/nautilus-python/extensions |
| io.github.nroduit.Weasis | not known | `~/.java` (30 KB)<br>`~/.weasis` (110 MB) | 2 MB | whole home (host) | none |
| io.github.nuttyartist.notes | not known | none | 2 MB | none | none |
| io.github.olaproeis.Ferrite | not known | none | 2 MB | none | none |
| io.github.oneydef.eara | not known | none | 2 MB | none | none |
| io.github.onionware_github.onionmedia | not known | none | 40 KB | whole home (host) | none |
| io.github.openglad.openglad | yes | none | 2 MB | none | none |
| io.github.openhv.OpenHV | yes | none | 2 MB | none | none |
| io.github.opennumismat.open-numismat | yes | `~/OpenNumismat` (2 MB) | 80 KB | whole home (home) | none |
| io.github.orontee.Argos | yes | none | 66 KB | none | none |
| io.github.ostapkonst.HashVerifier | not known | none | 47 KB | none | none |
| io.github.otaxhu.MQTTy | yes | none | 2 MB | none | none |
| io.github.pantheon_tweaks.pantheon-tweaks | not known | `~/.config/gtk-3.0` (0 B), empty, made by Flatpak at start<br>`~/.icons` (0 B), empty, made by Flatpak at start | 2 MB | ~/.local/share/sounds<br>~/.icons<br>~/.config/gtk-3.0<br>~/.local/share/themes | ~/.local/share/sounds<br>~/.local/share/themes |
| io.github.paulwedeck.settlers-remake | yes | none | 40 KB | none | none |
| io.github.pd_l2ork.Pd_L2Ork | yes | `~/.config/pd-l2ork` (3 MB)<br>`~/.pd-l2ork` (532 KB)<br>`~/Pd-L2Ork` (37 MB) | 2 MB | whole home (home) | none |
| io.github.peazip.PeaZip | not known | none | 90 KB | whole home (host) | none |
| io.github.pemsley.Alexandria | not known | none | 2 MB | none | none |
| io.github.pemsley.coot | not known | none | 2 MB | whole home (home) | none |
| io.github.petitlapin.Li-ri | exited | none | 41 KB | none | none |
| io.github.phase1geo.minder | not known | none | 2 MB | none | none |
| io.github.phase1geo.outliner | yes | none | 2 MB | none | none |
| io.github.phase1geo.textshine | yes | none | 2 MB | none | none |
| io.github.phastmike.tags | yes | none | 2 MB | whole home (host) | none |
| io.github.philipk.boilr | not known | none | 2 MB | ~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>~/.config/heroic<br>~/.steam | ~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>~/.config/heroic<br>~/.steam |
| io.github.philippkosarev.bmi | not known | none | 2 MB | none | none |
| io.github.picocrypt.Picocrypt | yes | none | 2 MB | whole home (home) | none |
| io.github.picocrypt_ng.Picocrypt-NG | not known | none | 2 MB | whole home (home) | none |
| io.github.pieterdd.RcloneShuttle | not known | none | 2 MB | whole home (host) | none |
| io.github.pieterdd.StretchBreak | exited | none | 44 KB | none | none |
| io.github.piotrek_k._2dTaskBoard | yes | none | 13 MB | none | none |
| io.github.pixeldoted.cosmic-ext-color-picker | yes | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| io.github.pleromix.IceBox | not known | none | 2 MB | none | none |
| io.github.plrigaux.sysd-manager | not known | none | 2 MB | ~/.config/systemd | ~/.config/systemd |
| io.github.polypixeldev.Polypass | yes | none | 2 MB | none | none |
| io.github.pr_starfighter.starfighter | exited | none | 41 KB | ~/.var/app/io.github.pr_starfighter.starfighter/.config/starfighter (persist) | none |
| io.github.pragha_music_player.pragha | yes | none | 4 MB | none | none |
| io.github.prateekmedia.appimagepool | not known | `~/Applications` (0 B), empty, made by Flatpak at start | 2 MB | ~/.local/share/icons<br>~/Applications<br>~/.local/share/applications | ~/.local/share/icons<br>~/.local/share/applications |
| io.github.prateekmedia.pstube | not known | none | 2 MB | none | none |
| io.github.ptitSeb.hydracastlelabyrinth | yes | none | 2 MB | none | none |
| io.github.punesemu.puNES | not known | none | 2 MB | none | none |
| io.github.pwr_solaar.solaar | not known | none | 46 KB | none | none |
| io.github.pyfa_org.Pyfa | yes | none | 468 KB | none | none |
| io.github.q962.ClipboardServer | yes | none | 2 MB | none | none |
| io.github.q962.PictureWindow | yes | none | 2 MB | none | none |
| io.github.qcanvas.QCanvasApp | yes | none | 76 KB | none | none |
| io.github.qier222.YesPlayMusic | not known | none | 2 MB | none | none |
| io.github.qnapi | yes | none | 64 KB | none | none |
| io.github.qtox.qTox | not known | none | 78 KB | none | none |
| io.github.quantum_mutnauq.fast_reader_gtk | yes | none | 2 MB | none | none |
| io.github.quantum_mutnauq.pictures_converter_gtk | not known | none | 2 MB | none | none |
| io.github.quodlibet.ExFalso | yes | none | 1 MB | whole home (host) | none |
| io.github.quodlibet.QuodLibet | not known | none | 1 MB | whole home (host) | none |
| io.github.quotient_im.Quaternion | yes | none | 2 MB | none | none |
| io.github.qwersyk.Newelle | not known | none | 45 MB | none | none |
| io.github.ra3xdh.qucs_s | not known | `~/QucsWorkspace` (0 B) | 77 KB | whole home (home) | none |
| io.github.rabbitgramdesktop.rabbitgramdesktop | yes | none | 18 MB | none | none |
| io.github.radiolamp.mangojuice | not known | `~/.config/.mangojuice` (0 B)<br>`~/.config/MangoHud` (0 B), empty, made by Flatpak at start<br>`~/.config/vkBasalt` (260 B) | 2 MB | whole home (home)<br>~/.config/MangoHud | none |
| io.github.rafaelfassi.QLogExplorer | yes | none | 76 KB | none | none |
| io.github.rafatosta.gtasks | not known | none | 2 MB | none | none |
| io.github.randovania.Randovania | yes | none | 44 KB | ~/.config/Ryujinx<br>~/.var/app/org.ryujinx.Ryujinx/config/Ryujinx | ~/.config/Ryujinx<br>~/.var/app/org.ryujinx.Ryujinx/config/Ryujinx |
| io.github.rdybka.vht | yes | none | 52 KB | none | none |
| io.github.realgarit.PKHeX-Avalonia | not known | none | 2 MB | none | none |
| io.github.realmazharhussain.GdmSettings | not known | none | 2 MB | none | none |
| io.github.redddfoxxyy.pomolin | not known | none | 40 KB | none | none |
| io.github.redddfoxxyy.samaya | yes | none | 2 MB | none | none |
| io.github.retgal.Dayon | yes | `~/.dayon` (15 KB)<br>`~/.java` (20 KB) | 41 KB | whole home (home) | none |
| io.github.retux_game.retux | not known | none | 2 MB | none | none |
| io.github.revisto.drum-machine | not known | none | 2 MB | none | none |
| io.github.rfrench3.scopebuddy-gui | not known | `~/.config/scopebuddy` (2 KB) | 76 KB | ~/.config/scopebuddy | none |
| io.github.riftr.intelpy | yes | `~/.config/IntelPy` (2 KB) | 52 KB | whole home (home) | none |
| io.github.rinigus.OSMScoutServer | yes | none | 2 MB | whole home (host) | none |
| io.github.rinigus.PureMaps | not known | none | 4 MB | none | none |
| io.github.ripose_jp.Memento | yes | none | 2 MB | none | none |
| io.github.riyaniii.Kaori | not known | none | 2 MB | none | none |
| io.github.rizukirr.apic | yes | none | 2 MB | none | none |
| io.github.rocket.editor | yes | none | 63 KB | none | none |
| io.github.ronniedroid.concessio | not known | none | 2 MB | none | none |
| io.github.roseblume.rosary | yes | none | 2 MB | none | none |
| io.github.rsevero.mapiah | yes | none | 2 MB | none | none |
| io.github.rsvzz.csven | yes | none | 2 MB | none | none |
| io.github.rsvzz.iconvwadw | yes | none | 2 MB | none | none |
| io.github.ryonakano.louper | yes | none | 2 MB | none | none |
| io.github.saeugetier.photobooth | yes | `~/Pictures/collage` (0 B)<br>`~/Pictures/raw` (0 B) | 3 MB | whole home (home) | none |
| io.github.sameboy.SameBoy | not known | none | 2 MB | whole home (home) | none |
| io.github.santiagocezar.maniatic-launcher | yes | none | 2 MB | ~/.var/app/io.github.santiagocezar.maniatic-launcher/. (persist) | none |
| io.github.savantsavior.lettersfall | yes | none | 3 MB | none | none |
| io.github.savantsavior.t-crisis4 | yes | none | 2 MB | ~/.var/app/io.github.savantsavior.t-crisis4/.tc4-tribute3 (persist) | none |
| io.github.savantsavior.t-story | yes | none | 3 MB | none | none |
| io.github.schwarzen.colormydesktop | not known | none | 3 MB | none | none |
| io.github.seadve.Breathing | yes | none | 2 MB | none | none |
| io.github.seadve.Delineate | exited | none | 2 MB | none | none |
| io.github.seadve.Kooha | not known | none | 4 MB | none | none |
| io.github.seadve.Mousai | not known | none | 4 MB | none | none |
| io.github.searchandrescue2.sar2 | yes | none | 2 MB | none | none |
| io.github.seinedkoda.kisel | not known | none | 303 KB | whole home (home) | none |
| io.github.seja_arctic_fox.vidcom | yes | none | 2 MB | none | none |
| io.github.sepehr_rs.Sudoku | not known | none | 2 MB | none | none |
| io.github.sgsaenger.vipster | yes | none | 2 MB | whole home (home) | none |
| io.github.sharkwouter.Minigalaxy | not known | `~/GOG Games` (0 B), empty, made by Flatpak at start | 94 KB | ~/GOG Games<br>~/.var/app/io.github.sharkwouter.Minigalaxy/. (persist) | none |
| io.github.sharkwouter.oceanpop | exited | none | 40 KB | none | none |
| io.github.shiftey.Desktop | not known | `~/.gitconfig` (126 B)<br>`~/.pki` (64 KB) | 4 MB | whole home (host) | none |
| io.github.shiiion.primehack | not known | none | 98 KB | none | none |
| io.github.shmmodbus.shm-modbus | yes | none | 77 KB | none | none |
| io.github.shonebinu.Brief | not known | none | 2 MB | none | none |
| io.github.shonebinu.Defuse | not known | none | 2 MB | none | none |
| io.github.shonebinu.Exchange | yes | none | 2 MB | none | none |
| io.github.shonebinu.Glyph | not known | none | 2 MB | ~/.local/share/fonts | ~/.local/share/fonts |
| io.github.shonubot.Spruce | not known | none | 2 MB | none | none |
| io.github.shundhammer.qdirstat | not known | none | 303 KB | whole home (host) | none |
| io.github.sigmasd.VirtAudio | yes | none | 2 MB | none | none |
| io.github.sigmasd.pingmonitor | not known | none | 2 MB | none | none |
| io.github.sigmasd.recordapps | not known | none | 2 MB | none | none |
| io.github.sigmasd.share | not known | none | 2 MB | none | none |
| io.github.sigmasd.stimulator | not known | none | 9 MB | none | none |
| io.github.signus_game.signus | exited | none | 42 KB | ~/.var/app/io.github.signus_game.signus/.signus (persist) | none |
| io.github.sil_car.SqueezeVid | exited | none | 40 KB | whole home (home) | none |
| io.github.simoonas.marca | yes | none | 2 MB | none | none |
| io.github.sithlord48.blackchocobo | yes | none | 78 KB | whole home (host) | none |
| io.github.sitraorg.sitra | not known | none | 2 MB | ~/.local/share/fonts | ~/.local/share/fonts |
| io.github.slgobinath.SafeEyes | not known | none | 2 MB | none | none |
| io.github.smallbasic.SmallBASIC | yes | none | 2 MB | none | none |
| io.github.smcameron.space-nerds-in-space | exited | none | 793 MB | none | none |
| io.github.smolblackcat.Progress | not known | none | 2 MB | none | none |
| io.github.snesrev.Zelda3 | not known | none | 222 MB | none | none |
| io.github.sniper1720.khushu | yes | none | 2 MB | none | none |
| io.github.sofusa.qobine | not known | none | 3 MB | none | none |
| io.github.sopaco.CLV3000-Plus | yes | none | 2 MB | whole home (home) | none |
| io.github.soumyak4.SWHub | yes | none | 2 MB | none | none |
| io.github.spacingbat3.webcord | not known | none | 5 MB | none | none |
| io.github.srb2.rphys | not known | none | 2 MB | ~/.var/app/io.github.srb2.rphys/.srb2 (persist) | none |
| io.github.srpvpn.pulse | yes | none | 2 MB | none | none |
| io.github.sss_says_snek.diurnals | yes | none | 2 MB | none | none |
| io.github.stella_emu.Stella | not known | none | 2 MB | whole home (home) | none |
| io.github.stephanecouturier.Katalog | not known | `~/.config/katalog_settings.ini` (26 B) | 2 MB | whole home (host) | none |
| io.github.streetpea.Chiaki4deck | not known | none | 80 KB | ~/.steam/steam | ~/.steam/steam |
| io.github.strikerx3.ymir | not known | none | 2 MB | none | none |
| io.github.subhra74.Muon | not known | none | 41 KB | ~/snowflake-ssh | ~/snowflake-ssh |
| io.github.subsoundorg.Subsound | yes | none | 4 MB | none | none |
| io.github.suchnsuch.Tangent | not known | none | 4 MB | none | none |
| io.github.sugarycandybar.Carabiner | yes | none | 2 MB | none | none |
| io.github.sugarycandybar.Crucible | not known | none | 2 MB | none | none |
| io.github.sugarycandybar.Hosty | not known | none | 2 MB | none | none |
| io.github.swordpuffin.hunt | yes | none | 2 MB | none | none |
| io.github.swordpuffin.rewaita | not known | `~/.config/autostart` (0 B), empty, made by Flatpak at start<br>`~/.config/gtk-3.0` (0 B), empty, made by Flatpak at start<br>`~/.config/gtk-4.0` (0 B), empty, made by Flatpak at start | 2 MB | ~/.var/app/org.mozilla.firefox/config/mozilla/firefox<br>~/.waterfox<br>~/.config/gtk-4.0<br>~/.config/autostart<br>~/snap/firefox/common/.mozilla/firefox<br>~/.librewolf<br>~/.var/app/io.gitlab.librewolf-community/.librewolf<br>~/.var/app/org.mozilla.firefox/.mozilla/firefox<br>~/.local/share/themes<br>~/.mozilla/firefox<br>~/.config/gtk-3.0<br>~/.local/share/gtksourceview-5<br>~/.var/app/net.waterfox.waterfox/.waterfox<br>~/.config/mozilla/firefox | ~/.var/app/org.mozilla.firefox/config/mozilla/firefox<br>~/.waterfox<br>~/snap/firefox/common/.mozilla/firefox<br>~/.librewolf<br>~/.var/app/io.gitlab.librewolf-community/.librewolf<br>~/.var/app/org.mozilla.firefox/.mozilla/firefox<br>~/.local/share/themes<br>~/.mozilla/firefox<br>~/.local/share/gtksourceview-5<br>~/.var/app/net.waterfox.waterfox/.waterfox<br>~/.config/mozilla/firefox |
| io.github.swordpuffin.splices | yes | none | 2 MB | none | none |
| io.github.swordpuffin.wardrobe | not known | none | 2 MB | whole home (home) | none |
| io.github.sxyazi.yazi | exited | none | 42 KB | whole home (host) | none |
| io.github.taboulet.BiggerTask | not known | none | 76 KB | none | none |
| io.github.tanaybhomia.DeepDive | exited | none | 2 MB | none | none |
| io.github.tanaybhomia.Whisp | not known | none | 2 MB | none | none |
| io.github.tangsangsimida.easykiconverter | yes | none | 2 MB | none | none |
| io.github.tapscodes.MuseAmp | not known | none | 77 KB | none | none |
| io.github.tareksander.StoryReader | yes | none | 2 MB | none | none |
| io.github.tcobbs.LDView | yes | none | 2 MB | none | none |
| io.github.teacond.Morse | not known | none | 2 MB | none | none |
| io.github.tfuxu.Halftone | not known | none | 2 MB | none | none |
| io.github.tfuxu.floodit | not known | none | 2 MB | none | none |
| io.github.theforceengine.tfe | exited | none | 40 KB | none | none |
| io.github.thetumultuousunicornofdarkness.cpu-x | not known | none | 41 KB | none | none |
| io.github.thiefmd.themegenerator | yes | none | 2 MB | none | none |
| io.github.timcharper.EmojiClu | yes | none | 4 MB | none | none |
| io.github.tlcfem.suanPan | exited | `~/.suanpan-history.sp` (0 B) | 42 KB | whole home (home) | none |
| io.github.tntwise.REAL-Video-Enhancer | not known | none | 586 KB | none | none |
| io.github.toCase.Birchflow | yes | none | 3 MB | none | none |
| io.github.tobagin.Draughts | not known | none | 4 MB | none | none |
| io.github.tobagin.Ntfyr | not known | none | 2 MB | none | none |
| io.github.tobagin.digger | not known | none | 2 MB | none | none |
| io.github.tobagin.karere | not known | none | 71 MB | none | none |
| io.github.tobagin.keysmith | not known | none | 2 MB | ~/.ssh | ~/.ssh |
| io.github.tobagin.scramble | not known | none | 2 MB | none | none |
| io.github.tobagin.sonar | yes | none | 2 MB | none | none |
| io.github.tobagin.tempo | not known | none | 4 MB | none | none |
| io.github.tobias_bucci.digitales_register | yes | none | 2 MB | none | none |
| io.github.tom94.tev | yes | none | 2 MB | none | none |
| io.github.tomluchowski.OpenDungeonsPlus | yes | none | 2 MB | none | none |
| io.github.torrent_file_editor.Torrent-file-editor | yes | none | 76 KB | whole home (home) | none |
| io.github.totoshko88.RustConn | not known | none | 2 MB | ~/.aws | ~/.aws |
| io.github.trackballs.Trackballs | exited | none | 41 KB | ~/.var/app/io.github.trackballs.Trackballs/.trackballs (persist) | none |
| io.github.trevorsandy.LPub3D | yes | none | 877 MB | whole home (home) | none |
| io.github.trigg.discover_overlay | not known | none | 45 KB | none | none |
| io.github.troyeguo.koodo-reader | not known | none | 4 MB | none | none |
| io.github.trufae.Parla | yes | none | 2 MB | none | none |
| io.github.trytonvanmeer.DungeonJournal | yes | none | 2 MB | none | none |
| io.github.tsmetana.mpk3-settings | exited | none | 41 KB | none | none |
| io.github.tuner_labs.tuner | not known | none | 3 MB | none | none |
| io.github.twanvl.MagicSetEditor2 | yes | none | 43 KB | whole home (home)<br>~/.var/app/io.github.twanvl.MagicSetEditor2/.magicseteditor (persist) | none |
| io.github.tyleruploads.mdez | yes | none | 77 KB | none | none |
| io.github.ungoogled_software.ungoogled_chromium | not known | none | 5 MB | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons<br>~/.var/app/io.github.ungoogled_software.ungoogled_chromium/.pki (persist) | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons |
| io.github.unicornyrainbow.secrets | yes | none | 2 MB | none | none |
| io.github.unknownskl.greenlight | not known | none | 2 MB | none | none |
| io.github.unrud.RecentFilter | yes | none | 2 MB | none | none |
| io.github.v81d.Wattage | not known | none | 2 MB | none | none |
| io.github.vallabhvidy.CubeTimer | yes | none | 2 MB | none | none |
| io.github.vani_tty1.memerist | not known | none | 2 MB | none | none |
| io.github.veusz.Veusz | yes | none | 110 KB | none | none |
| io.github.victoralvesf.aonsoku | yes | none | 4 MB | none | none |
| io.github.vikdevelop.SaveDesktop | not known | `~/.cinnamon` (0 B), empty, made by Flatpak at start<br>`~/.fonts` (0 B), empty, made by Flatpak at start<br>`~/.icons` (0 B), empty, made by Flatpak at start<br>`~/.themes` (0 B), empty, made by Flatpak at start<br>`~/.xfce4` (0 B), empty, made by Flatpak at start | 2 MB | ~/.fonts<br>~/.xfce4<br>~/.local/share<br>~/.icons<br>~/.themes<br>~/.config<br>~/.cinnamon | ~/.local/share<br>~/.config |
| io.github.vinser.burnfix | yes | none | 2 MB | none | none |
| io.github.vinser.pixyne | yes | none | 2 MB | none | none |
| io.github.vipaol.mobapp-game | yes | none | 2 MB | none | none |
| io.github.vireshwali.Bing-r | not known | none | 81 KB | none | none |
| io.github.vmkspv.lenspect | not known | none | 2 MB | none | none |
| io.github.vmkspv.netsleuth | not known | none | 2 MB | none | none |
| io.github.voidforce.qsprawl | yes | none | 3 MB | none | none |
| io.github.voidworks_interactive.DronefallGame | yes | none | 2 MB | ~/.var/app/io.github.voidworks_interactive.DronefallGame/.config/unity3d (persist) | none |
| io.github.voxelcubes.deepqt | yes | none | 78 KB | whole home (home) | none |
| io.github.voxelcubes.hand-tex | yes | none | 79 KB | none | none |
| io.github.voxelcubes.panelcleaner | yes | none | 82 KB | whole home (home) | none |
| io.github.wanglin2.mind-map | yes | none | 3 MB | none | none |
| io.github.wartybix.Constrict | not known | none | 2 MB | none | none |
| io.github.waylyrics.Waylyrics | exited | none | 45 KB | none | none |
| io.github.wazzaps.Fingerpaint | yes | none | 2 MB | none | none |
| io.github.wdaniau.fstl | not known | none | 2 MB | whole home (home) | none |
| io.github.webcamoid.Webcamoid | not known | none | 4 MB | none | none |
| io.github.weclaw1.ScoreTracker | yes | none | 2 MB | none | none |
| io.github.weiteck.Lyricade | not known | none | 2 MB | none | none |
| io.github.wesenseged.Amharic-bible | yes | none | 2 MB | none | none |
| io.github.wesenseged.Pagume | exited | none | 77 KB | none | none |
| io.github.wh201906.serialtest | not known | none | 64 KB | none | none |
| io.github.whelanh.scidCommunity | not known | none | 41 KB | ~/.var/app/io.github.whelanh.scidCommunity/.scidCommunity (persist) | none |
| io.github.wiiznokes.fan-control | not known | none | 2 MB | none | none |
| io.github.wivrn.wivrn | not known | `~/.config/openvr` (0 B), empty, made by Flatpak at start<br>`~/.config/openxr` (0 B), empty, made by Flatpak at start | 305 KB | ~/.config/openxr<br>~/.config/openvr<br>~/.local/share/dev.slimevr.SlimeVR | ~/.local/share/dev.slimevr.SlimeVR |
| io.github.woelper.Oculante | not known | none | 2 MB | whole home (home) | none |
| io.github.wojciech_graj.OrbVis | not known | none | 16 MB | none | none |
| io.github.word_sys.word-sys-pdf-editor | not known | none | 2 MB | none | none |
| io.github.wxmaxima_developers.wxMaxima | not known | `~/.maxima` (995 KB) | 47 KB | whole home (home) | none |
| io.github.xaos_project.XaoS | not known | none | 76 KB | none | none |
| io.github.xfuentes.smart-video-processor | not known | none | 4 MB | none | none |
| io.github.xiaoyifang.goldendict_ng | not known | none | 2 MB | none | none |
| io.github.xolatgames.marknpaul | yes | none | 3 MB | none | none |
| io.github.xyproto.zsnes | not known | none | 2 MB | whole home (host) | none |
| io.github.yairm210.unciv | not known | none | 2 MB | none | none |
| io.github.yamanqd.antware | yes | none | 2 MB | none | none |
| io.github.ychsue.nonblockinglife | yes | none | 2 MB | none | none |
| io.github.yesser_studios.BDGM | exited | none | 80 KB | none | none |
| io.github.yesser_studios.Pong | yes | none | 2 MB | none | none |
| io.github.yesser_studios.Yesser-Calculator | yes | none | 2 MB | none | none |
| io.github.yshurik.ynotbit | yes | none | 223 KB | none | none |
| io.github.yucling.open-orpheus | not known | none | 4 MB | none | none |
| io.github.yuxshao.ptcollab | exited | none | 64 KB | whole home (home) | none |
| io.github.zaedus.spider | not known | none | 45 KB | none | none |
| io.github.zaps166.QMPlay2 | not known | none | 2 MB | whole home (home) | none |
| io.github.zarestia_dev.rclone-manager | not known | none | 2 MB | none | none |
| io.github.zefr0x.hashes | not known | none | 2 MB | none | none |
| io.github.zerospades.ZeroSpades | not known | none | 2 MB | ~/.var/app/io.github.zerospades.ZeroSpades/.local/share/openspades (persist) | none |
| io.github.zhrexl.thisweekinmylife | not known | none | 2 MB | whole home (home) | none |
| io.github.zingytomato.netpeek | not known | none | 2 MB | none | none |
| io.github.zyedidia.micro | not known | none | 40 KB | whole home (host) | none |
| io.gitlab.ForTheCommunity.torrentsdigger | not known | none | 2 MB | none | none |
| io.gitlab.GCstar.GCstar | exited | none | 45 KB | none | none |
| io.gitlab.Goodvibes | not known | none | 3 MB | none | none |
| io.gitlab.JBeaumont81.Etesync-Knotes | yes | none | 76 KB | none | none |
| io.gitlab.LibreGames.jumpnbump | exited | none | 41 KB | none | none |
| io.gitlab.adhami3310.Converter | not known | none | 2 MB | none | none |
| io.gitlab.adhami3310.Footage | not known | none | 4 MB | none | none |
| io.gitlab.adhami3310.Impression | not known | none | 3 MB | none | none |
| io.gitlab.aimtrain.aimtrain | not known | none | 3 MB | none | none |
| io.gitlab.azymohliad.WatchMate | yes | none | 2 MB | none | none |
| io.gitlab.ballz.Ballz | yes | none | 42 KB | none | none |
| io.gitlab.bitseater.kmeteo | not known | none | 78 KB | none | none |
| io.gitlab.blahord.blarock | yes | none | 2 MB | none | none |
| io.gitlab.coolreader_ng.crqt-ng | yes | none | 77 KB | none | none |
| io.gitlab.cyberphantom52.sudoku_solver | yes | none | 2 MB | none | none |
| io.gitlab.daikhan.stable | not known | none | 4 MB | none | none |
| io.gitlab.dev_nis.one-click-backup | yes | none | 2 MB | whole home (host) | none |
| io.gitlab.elescoute.password | yes | none | 2 MB | none | none |
| io.gitlab.elescoute.spacelaunch | yes | none | 3 MB | none | none |
| io.gitlab.floodlight.Presenter | yes | none | 3 MB | none | none |
| io.gitlab.gjwu.pdf-tinkerer | not known | none | 2 MB | none | none |
| io.gitlab.guillermop.Counters | exited | none | 45 KB | none | none |
| io.gitlab.hinnerkm.Kairos | not known | none | 2 MB | none | none |
| io.gitlab.ilshat_apps.gitpulsar | yes | none | 2 MB | whole home (home) | none |
| io.gitlab.ilshat_apps.manuscript | not known | none | 2 MB | none | none |
| io.gitlab.jazztickets.choria | exited | none | 42 KB | none | none |
| io.gitlab.jazztickets.emptyclip | exited | none | 41 KB | none | none |
| io.gitlab.jazztickets.irrlamb | yes | none | 2 MB | none | none |
| io.gitlab.jazztickets.openflap | exited | none | 41 KB | none | none |
| io.gitlab.leesonwai.Sums | yes | none | 2 MB | none | none |
| io.gitlab.leesonwai.Tactics | yes | none | 2 MB | none | none |
| io.gitlab.lekernelpanic.sound-probe | yes | none | 3 MB | none | none |
| io.gitlab.librewolf-community | not known | none | 37 MB | ~/.var/app/io.gitlab.librewolf-community/.librewolf (persist) | none |
| io.gitlab.liferooter.TextPieces | not known | none | 2 MB | ~/.local/share/textpieces | ~/.local/share/textpieces |
| io.gitlab.metadatacleaner.metadatacleaner | not known | none | 2 MB | none | none |
| io.gitlab.news_flash.NewsFlash | not known | none | 4 MB | none | none |
| io.gitlab.persiangolf.voicegen | not known | none | 2 MB | whole home (home) | none |
| io.gitlab.secu_design.usb-imager | not known | none | 77 KB | none | none |
| io.gitlab.stone_kingdoms.StoneKingdoms | not known | none | 2 MB | none | none |
| io.gitlab.theevilskeleton.Upscaler | not known | none | 2 MB | none | none |
| io.gitlab.zulfian1732.jollpi-text-editor | yes | none | 2 MB | whole home (host) | none |
| io.gitlab.zulfian1732.munquet | yes | none | 2 MB | none | none |
| io.gpt4all.gpt4all | not known | none | 3 MB | none | none |
| io.greenfire.Greenery | yes | `~/.pki` (64 KB) | 4 MB | whole home (host) | none |
| io.howl.Editor | yes | none | 43 KB | whole home (host) | none |
| io.httpie.Httpie | yes | none | 3 MB | none | none |
| io.itch.amcsquad.amcsquad | yes | none | 122 MB | none | none |
| io.itch.azagaya.Laigter | yes | none | 2 MB | whole home (home) | none |
| io.itch.doctorm64.skippybot | yes | none | 2 MB | none | none |
| io.itch.domestique_baston.domestique_baston | yes | none | 2 MB | none | none |
| io.itch.domestique_baston.errore_404_sprint_non_trovato | yes | none | 3 MB | none | none |
| io.itch.domestique_baston.java_jolt | yes | none | 3 MB | none | none |
| io.itch.domestique_baston.kindergarten_massaker | yes | none | 2 MB | none | none |
| io.itch.itch | not known | none | 4 MB | ~/.var/app/io.itch.itch/.wine (persist)<br>~/.var/app/io.itch.itch/.wine64 (persist) | none |
| io.itch.keyikedalube_ndang.Type-Off | yes | none | 1 MB | none | none |
| io.itch.nordup.TheGates | yes | none | 3 MB | none | none |
| io.itch.tx00100xt.SeriousSamClassic-VK | yes | none | 266 KB | none | none |
| io.itch.tx00100xt.SeriousSamClassic | not known | none | 41 KB | none | none |
| io.itsterminal.WebPConverter | yes | none | 2 MB | none | none |
| io.jamulus.Jamulus | yes | none | 76 KB | none | none |
| io.jor.bugdom | yes | none | 41 KB | none | none |
| io.jor.bugdom2 | yes | none | 41 KB | none | none |
| io.jor.cromagrally | not known | none | 41 KB | none | none |
| io.jor.mightymike | yes | none | 41 KB | none | none |
| io.jor.nanosaur | yes | none | 41 KB | none | none |
| io.jor.nanosaur2 | yes | none | 41 KB | none | none |
| io.jor.ottomatic | yes | none | 40 KB | none | none |
| io.kapsa.drive | not known | `~/.cache/kapsa` (0 B) | 2 MB | whole home (host) | none |
| io.keet.Keet | not known | none | 4 MB | none | none |
| io.kinvolk.Headlamp | not known | none | 5 MB | ~/.kube/config<br>~/.azure<br>~/.aws<br>~/.config/gcloud<br>~/.config/doctl<br>~/.minikube<br>~/.config/Headlamp<br>~/.oci | ~/.kube/config<br>~/.azure<br>~/.aws<br>~/.config/gcloud<br>~/.config/doctl<br>~/.minikube<br>~/.config/Headlamp<br>~/.oci |
| io.kopia.KopiaUI | not known | none | 42 KB | ~/.var/app<br>whole home (host) | ~/.var/app |
| io.kurrent.navigator | yes | none | 4 MB | none | none |
| io.liri.Calculator | yes | none | 3 MB | none | none |
| io.liri.Text | yes | none | 2 MB | whole home (host) | none |
| io.lmms.LMMS | not known | none | 64 KB | whole home (home) | none |
| io.m51.Gelly | not known | none | 4 MB | none | none |
| io.mango3d.LycheeSlicer | not known | none | 42 KB | whole home (home) | none |
| io.mgba.mGBA | not known | none | 3 MB | whole home (host) | none |
| io.mimiri.notes | yes | none | 4 MB | none | none |
| io.missioncenter.MissionCenter | not known | none | 2 MB | none | none |
| io.moonfin.moonfin | not known | none | 2 MB | none | none |
| io.mpv.Mpv | not known | none | 44 KB | ~/.var/app/io.mpv.Mpv/config/mpv/scripts | none |
| io.mrarm.mcpelauncher | not known | none | 2 MB | none | none |
| io.naox.InnerBreeze | yes | none | 2 MB | none | none |
| io.neovim.nvim | not known | none | 77 KB | whole home (host) | none |
| io.onlykey.OnlyKey-App | yes | none | 23 MB | none | none |
| io.openrct2.OpenRCT2 | not known | none | 46 KB | none | none |
| io.osdn.simplesok | yes | none | 2 MB | none | none |
| io.ossia.score | yes | `~/Documents/ossia` (0 B) | 79 KB | whole home (host) | none |
| io.otsaloma.gaupol | yes | none | 4 MB | whole home (home) | none |
| io.otsaloma.nfoview | yes | none | 2 MB | whole home (home) | none |
| io.photoflare.photoflare | not known | none | 304 KB | whole home (home) | none |
| io.podman_desktop.PodmanDesktop | not known | `~/.redhat` (36 B) | 3 MB | whole home (home) | none |
| io.poez.Poezio | exited | none | 41 KB | none | none |
| io.pslab.PSLab | yes | none | 2 MB | none | none |
| io.qt.Designer | yes | none | 110 KB | ~/.var/app/io.qt.Designer/.designer (persist) | none |
| io.qt.Linguist | yes | none | 2 MB | whole home (host) | none |
| io.qt.QtCreator | not known | none | 544 KB | whole home (host) | none |
| io.qt.qdbusviewer | yes | none | 110 KB | none | none |
| io.qt.qtdesignstudio | not known | none | 4 MB | whole home (host) | none |
| io.scottlabs.reManager | not known | none | 2 MB | none | none |
| io.seamly.seamly2d | not known | `~/seamly2d` (0 B) | 78 KB | whole home (home) | none |
| io.sourceforge.Pixelitor | yes | `~/.java` (30 KB) | 41 KB | whole home (home)<br>~/.var/app/io.sourceforge.Pixelitor/.java (persist) | none |
| io.sourceforge.YSoccer | yes | none | 2 MB | none | none |
| io.sourceforge.clonekeenplus | exited | none | 42 KB | none | none |
| io.sourceforge.klatexformula.klatexformula | yes | none | 64 KB | none | none |
| io.sourceforge.pentobi | not known | none | 2 MB | none | none |
| io.sourceforge.pipewalker.PipeWalker | not known | none | 2 MB | none | none |
| io.sourceforge.pysolfc.PySolFC | not known | none | 41 KB | ~/.var/app/io.sourceforge.pysolfc.PySolFC/.PySolFC (persist) | none |
| io.sourceforge.trigger_rally.TriggerRally | not known | none | 2 MB | none | none |
| io.sourceforge.wsjt.wsjtx | not known | none | 65 KB | none | none |
| io.sourceforge.xtrkcad_fork.xtrkcad | yes | `~/.xtrkcad-fp` (6 KB) | 23 MB | whole home (home) | none |
| io.sourceforge.zaz | exited | none | 42 KB | none | none |
| io.speedofsound.SpeedOfSound | not known | none | 102 MB | none | none |
| io.stoplight.studio | yes | none | 3 MB | ~/Projects | ~/Projects |
| io.tdarr.Tdarr_Node | yes | none | 2 MB | none | none |
| io.tdarr.Tdarr_Server | yes | none | 5 MB | none | none |
| io.tether.QVAC.Workbench | not known | none | 4 MB | ~/.var/app/io.tether.QVAC.Workbench/.qvac (persist)<br>~/.var/app/io.tether.QVAC.Workbench/.qvac-workbench (persist) | none |
| io.thenexusavenger.Nexus-LU-Launcher | yes | none | 2 MB | ~/.local/share/Steam/userdata<br>~/.steam/debian-installation/userdata | ~/.local/share/Steam/userdata<br>~/.steam/debian-installation/userdata |
| io.thp.numptyphysics | yes | none | 2 MB | none | none |
| io.trezor.suite | not known | none | 4 MB | none | none |
| io.typora.Typora | not known | none | 5 MB | whole home (host) | none |
| io.unobserved.furtherance | yes | none | 2 MB | none | none |
| io.vikunja.Vikunja | not known | none | 6 MB | none | none |
| io.wavebox.Wavebox | yes | none | 110 MB | ~/.var/app/io.wavebox.Wavebox/.pki (persist) | none |
| io.webtorrent.WebTorrent | not known | none | 4 MB | none | none |
| io.welle.welle-gui | not known | none | 2 MB | none | none |
| ir.NonFree.VCMusic | not known | none | 4 MB | none | none |
| ir.imansalmani.IPlan | yes | none | 2 MB | none | none |
| it.andreafontana.hideout | not known | none | 2 MB | whole home (home) | none |
| it.astrogods.AstroGods | yes | none | 2 MB | none | none |
| it.belloworld.mercurygram | not known | none | 18 MB | none | none |
| it.cuteworks.pacmanlogviewer | yes | none | 77 KB | none | none |
| it.dottorblaster.cauldron | not known | none | 2 MB | none | none |
| it.fabiodistasio.AntaresSQL | not known | none | 4 MB | whole home (home) | none |
| it.mijorus.collector | yes | none | 2 MB | none | none |
| it.mijorus.gearlever | not known | none | 0 B | whole home (host) | none |
| it.mijorus.smile | not known | none | 2 MB | none | none |
| it.mijorus.whisper | not known | none | 2 MB | none | none |
| it.mq1.TinyWiiBackupManager | not known | none | 536 KB | whole home (host) | none |
| it.unibo.tuprolog.ide | yes | `~/.java` (20 KB) | 41 KB | whole home (home) | none |
| jp.nonbili.meron | not known | none | 64 MB | none | none |
| jp.nonbili.nora | not known | none | 4 MB | none | none |
| jp.nonbili.noutube | not known | none | 6 MB | none | none |
| jp.yvt.OpenSpades | not known | none | 2 MB | ~/.var/app/jp.yvt.OpenSpades/.local/share/openspades (persist) | none |
| la.ogri.strongbox | yes | `~/.openjfx` (593 KB) | 2 MB | whole home (host) | none |
| land.arcana.TarotCanvas | yes | none | 24 MB | none | none |
| life.bolls.bolls | not known | none | 4 MB | ~/.config | ~/.config |
| lol.janjic.Splitcat | yes | none | 2 MB | whole home (host) | none |
| lol.siembra.tuxtypeplus | not known | none | 3 MB | none | none |
| lv.martinsz.millionaire | not known | none | 2 MB | none | none |
| md.obsidian.Obsidian | not known | none | 4 MB | whole home (home)<br>~/.var/app/md.obsidian.Obsidian/~/.ssh (persist) | none |
| me.acristoffers.Lachesis | exited | none | 40 KB | none | none |
| me.ahola.aphototoollibre | not known | none | 76 KB | whole home (home) | none |
| me.amankhanna.opendeck | not known | none | 6 MB | none | none |
| me.anirudhsevugan.SimpliPlay | yes | none | 4 MB | none | none |
| me.breakgim.runa | yes | none | 2 MB | ~/.var/app/me.breakgim.runa/.runelite (persist)<br>~/.var/app/me.breakgim.runa/.local/share/runa (persist)<br>~/.var/app/me.breakgim.runa/hdos (persist)<br>~/.var/app/me.breakgim.runa/.java (persist) | none |
| me.broken_by.PdfMetadataEditor | not known | none | 41 KB | whole home (home) | none |
| me.drewol.Unnamed-SDVX-Clone | exited | none | 29 MB | none | none |
| me.dumke.Reinschrift | yes | none | 2 MB | none | none |
| me.dumke.deliveries | yes | none | 2 MB | none | none |
| me.dusansimic.DynamicWallpaper | not known | none | 2 MB | ~/.local/share/backgrounds<br>~/.local/share/gnome-background-properties | ~/.local/share/backgrounds<br>~/.local/share/gnome-background-properties |
| me.fouquet.Stencil | not known | none | 2 MB | whole home (home) | none |
| me.iepure.devtoolbox | not known | none | 2 MB | none | none |
| me.kozec.syncthingtk | not known | none | 47 KB | whole home (host) | none |
| me.mitya57.ReText | yes | none | 79 KB | whole home (home) | none |
| me.nathandyer.Kepublicity | yes | none | 2 MB | none | none |
| me.njean.shootingpactris | yes | none | 2 MB | none | none |
| me.proton.Authenticator | not known | none | 2 MB | none | none |
| me.proton.Lumo | not known | none | 2 MB | none | none |
| me.proton.Mail | not known | none | 5 MB | none | none |
| me.proton.Meet | not known | none | 5 MB | none | none |
| me.proton.Pass | not known | none | 4 MB | none | none |
| me.sanchezrodriguez.passes | yes | none | 2 MB | none | none |
| me.sergiotarxz.Exd | yes | none | 2 MB | none | none |
| me.sergiotarxz.JapaChar | not known | none | 45 KB | none | none |
| me.simakis.dropboxignore | exited | none | 40 KB | whole home (home) | none |
| me.spaceinbox.actioneer | yes | none | 2 MB | none | none |
| me.spaceinbox.swiftynotes | not known | none | 3 MB | whole home (home) | none |
| me.timschneeberger.GalaxyBudsClient | not known | none | 2 MB | none | none |
| me.timschneeberger.jdsp4linux | not known | none | 77 KB | none | none |
| media.emby.EmbyServer | not known | none | 4 MB | whole home (host) | none |
| media.emby.EmbyTheater | not known | none | 3 MB | none | none |
| menu.kando.Kando | not known | none | 2 MB | none | none |
| ml.prevete.Daty | yes | none | 45 KB | none | none |
| mobi.snowball.Snowball | exited | none | 40 KB | none | none |
| moe.clover.mm3d | yes | none | 2 MB | whole home (host) | none |
| moe.emmaexe.ntfyDesktop | yes | none | 132 KB | none | none |
| moe.karaokes.mugen | yes | `~/KaraokeMugen` (0 B), empty, made by Flatpak at start | 2 MB | ~/KaraokeMugen | none |
| moe.kopuz.kopuz | not known | none | 4 MB | none | none |
| moe.launcher.an-anime-game-launcher | not known | none | 2 MB | none | none |
| moe.launcher.honkers-launcher | yes | none | 2 MB | none | none |
| moe.launcher.sleepy-launcher | not known | none | 2 MB | none | none |
| moe.launcher.the-honkers-railway-launcher | not known | none | 2 MB | none | none |
| moe.liam.audimorf | not known | none | 4 MB | none | none |
| moe.nomm.Nomm | not known | none | 0 B | ~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>~/.local/share/citron/load<br>~/.var/app/io.github.ryubing.Ryujinx/config/Ryujinx<br>~/.local/share/eden/load<br>~/.steam/debian-installation | ~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>~/.local/share/citron/load<br>~/.var/app/io.github.ryubing.Ryujinx/config/Ryujinx<br>~/.local/share/eden/load<br>~/.steam/debian-installation |
| moe.sable.client | not known | none | 4 MB | none | none |
| moe.tsuna.tsukimi | not known | none | 4 MB | none | none |
| moe.tundra.Tundra | yes | none | 2 MB | none | none |
| ms.air.Air | yes | none | 6 MB | none | none |
| mx.pwmc.Svgvi | yes | none | 2 MB | none | none |
| net._86box._86Box | not known | none | 77 KB | none | none |
| net.agalwood.Motrix | not known | none | 4 MB | none | none |
| net.andyofniall.missingno | not known | none | 2 MB | none | none |
| net.ankiweb.Anki | not known | none | 327 KB | none | none |
| net.armatik.Kitsune | not known | none | 4 MB | none | none |
| net.atns.MegaMesh | yes | none | 2 MB | none | none |
| net.audiorelay.AudioRelay | not known | none | 30 MB | ~/.var/app/net.audiorelay.AudioRelay/.skiko (persist)<br>~/.var/app/net.audiorelay.AudioRelay/.java (persist) | none |
| net.bartkessels.getit | yes | none | 46 KB | none | none |
| net.base_art.Glide | not known | none | 4 MB | none | none |
| net.biniou.LeBiniou | exited | `~/.lebiniou` (0 B) | 41 KB | whole home (home) | none |
| net.blip.Blip | not known | none | 741 KB | none | none |
| net.blix.BlueMail | not known | none | 3 MB | none | none |
| net.blockattack.game | yes | none | 2 MB | none | none |
| net.blockbench.Blockbench | not known | none | 4 MB | none | none |
| net.blockout.BlockOutII | yes | none | 2 MB | ~/.var/app/net.blockout.BlockOutII/.bl2 (persist) | none |
| net.blumia.pineapple-notepad | yes | none | 77 KB | whole home (host) | none |
| net.blumia.pineapple-pictures | not known | none | 77 KB | whole home (host) | none |
| net.blumia.pineapple-steam-recording-exporter | not known | none | 2 MB | none | none |
| net.bontal.Catalyst | yes | none | 3 MB | none | none |
| net.carrotindustries.usbkvm | yes | none | 3 MB | none | none |
| net.casimirlab.frigoligo | yes | none | 2 MB | none | none |
| net.cebix.basilisk | yes | none | 42 KB | whole home (home) | none |
| net.charlesschaefer.addictiontracker | yes | none | 3 MB | none | none |
| net.christianbeier.Gromit-MPX | not known | none | 45 KB | none | none |
| net.christianbeier.MultiVNC | not known | none | 45 KB | whole home (home) | none |
| net.clonehero.CloneHero | not known | none | 3 MB | ~/.var/app/net.clonehero.CloneHero/.clonehero (persist) | none |
| net.code_industry.MasterPDFEditor | not known | none | 86 KB | none | none |
| net.codelogistics.clicker | not known | none | 2 MB | none | none |
| net.codelogistics.letters | not known | none | 2 MB | none | none |
| net.codelogistics.webapps | not known | none | 2 MB | none | none |
| net.conceptualspace.prunr | not known | none | 4 MB | none | none |
| net.corluma.Corluma | yes | none | 77 KB | none | none |
| net.cozic.joplin_desktop | not known | `~/.config/joplin-desktop` (17 MB)<br>`~/JoplinBackup` (483 KB) | 4 MB | ~/.config/joplin-desktop<br>~/JoplinBackup | none |
| net.cubers.assault.AssaultCube | not known | none | 2 MB | ~/.var/app/net.cubers.assault.AssaultCube/.assaultcube (persist) | none |
| net.danigm.loop | yes | none | 3 MB | none | none |
| net.danigm.timetrack | yes | none | 2 MB | none | none |
| net.darkradiant.DarkRadiant | yes | none | 266 KB | whole home (host) | none |
| net.dashbeam.DashBeam | yes | none | 3 MB | ~/.local/share/nautilus/scripts | ~/.local/share/nautilus/scripts |
| net.davidotek.pupgui2 | not known | `~/stl` (0 B), empty, made by Flatpak at start | 76 KB | ~/.var/app/com.heroicgameslauncher.hgl/config/heroic/gog_store<br>~/.var/app/net.lutris.Lutris/data/lutris/runners<br>~/.kshrc<br>~/.local/share/lutris/runners<br>~/.var/app/net.lutris.Lutris/data/lutris/runtime/dxvk<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/sideload_apps<br>~/.config/fish/fish_variables<br>~/snap/steam<br>~/.var/app/com.usebottles.bottles/data/bottles/runners<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>~/stl<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/GamesConfig<br>~/.zshrc<br>~/.config/lutris<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/tools<br>~/.var/app/com.heroicgameslauncher.hgl/config/legendary<br>~/.config/heroic<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/store_cache<br>~/.local/share/lutris/runtime/vkd3d<br>~/.local/share/Steam<br>~/.var/app/net.lutris.Lutris/data/lutris/runtime/vkd3d<br>~/.config/steamtinkerlaunch<br>~/.bashrc<br>~/.local/share/lutris/runtime/dxvk<br>~/.steam | ~/.var/app/com.heroicgameslauncher.hgl/config/heroic/gog_store<br>~/.var/app/net.lutris.Lutris/data/lutris/runners<br>~/.kshrc<br>~/.local/share/lutris/runners<br>~/.var/app/net.lutris.Lutris/data/lutris/runtime/dxvk<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/sideload_apps<br>~/.config/fish/fish_variables<br>~/snap/steam<br>~/.var/app/com.usebottles.bottles/data/bottles/runners<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/GamesConfig<br>~/.zshrc<br>~/.config/lutris<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/tools<br>~/.var/app/com.heroicgameslauncher.hgl/config/legendary<br>~/.config/heroic<br>~/.var/app/com.heroicgameslauncher.hgl/config/heroic/store_cache<br>~/.local/share/lutris/runtime/vkd3d<br>~/.local/share/Steam<br>~/.var/app/net.lutris.Lutris/data/lutris/runtime/vkd3d<br>~/.config/steamtinkerlaunch<br>~/.bashrc<br>~/.local/share/lutris/runtime/dxvk<br>~/.steam |
| net.dengine.Doomsday | not known | `~/.doomsday` (30 MB) | 2 MB | whole home (home) | none |
| net.displaycal.DisplayCAL | not known | none | 41 KB | none | none |
| net.donnybeelo.Convey | not known | none | 2 MB | none | none |
| net.drawpile.drawpile | not known | none | 5 MB | none | none |
| net.emulicious.Emulicious | yes | none | 41 KB | none | none |
| net.epson.epsonscan2 | not known | none | 64 KB | ~/.var/app/net.epson.epsonscan2/.epsonscan2 (persist) | none |
| net.eudic.dict | yes | none | 4 MB | none | none |
| net.exofactory.exofactorydemo | not known | none | 2 MB | none | none |
| net.fasterland.converseen | not known | none | 305 KB | whole home (home) | none |
| net.ffkkinos.Wildcard | not known | none | 2 MB | none | none |
| net.fhannenheim.musicfetch | not known | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| net.filebot.FileBot | not known | none | 57 KB | none | none |
| net.freerct.FreeRCT | yes | none | 2 MB | none | none |
| net.froemling.bombsquad | not known | none | 172 MB | none | none |
| net.fsuae.FS-UAE | not known | `~/FS-UAE` (2 MB) | 2 MB | whole home (home) | none |
| net.giuspen.cherrytree | not known | none | 53 KB | whole home (host) | none |
| net.goatattack.goatattack | exited | none | 41 KB | ~/.var/app/net.goatattack.goatattack/.goatattack (persist) | none |
| net.gpro.gproapp | yes | none | 4 MB | whole home (home) | none |
| net.gradator.gtkatlantic | yes | none | 41 KB | none | none |
| net.granjow.slowmovideo | yes | none | 65 KB | none | none |
| net.gwyddion.Gwyddion | yes | none | 46 KB | none | none |
| net.hhoney.candy | yes | none | 3 MB | none | none |
| net.hhoney.rota | yes | none | 2 MB | none | none |
| net.hhoney.tinycrate | exited | none | 40 KB | none | none |
| net.hovancik.Stretchly | not known | none | 4 MB | none | none |
| net.huitsi.ParallelOverhead | exited | none | 41 KB | none | none |
| net.huitsi.PhantomOverload | yes | none | 4 MB | none | none |
| net.imaginaryinfinity.Squiid | exited | none | 39 KB | none | none |
| net.jami.Jami | not known | none | 2 MB | none | none |
| net.jenyay.Outwiker | exited | none | 45 KB | whole home (host) | none |
| net.jockx.Kulki | yes | none | 2 MB | none | none |
| net.kirgroup.confy | yes | none | 2 MB | none | none |
| net.krafting.HexColordle | yes | none | 2 MB | none | none |
| net.krafting.Lovaflow | yes | none | 4 MB | none | none |
| net.krafting.PedantiK | yes | none | 2 MB | none | none |
| net.krafting.Playlifin | yes | none | 2 MB | none | none |
| net.krafting.PlaylifinVoyager | yes | none | 2 MB | none | none |
| net.krafting.PleasureDVR | yes | none | 2 MB | none | none |
| net.krafting.Reddy | yes | none | 2 MB | none | none |
| net.krafting.SemantiK | yes | none | 2 MB | none | none |
| net.kubux.Muehle | yes | none | 40 KB | none | none |
| net.kuribo64.melonDS | not known | none | 304 KB | whole home (home) | none |
| net.kvirc.KVIrc | yes | none | 77 KB | ~/.var/app/net.kvirc.KVIrc/.config/KVIrc (persist) | none |
| net.labymod.LabyMod | not known | `~/.minecraft` (0 B), empty, made by Flatpak at start | 4 MB | ~/.minecraft | none |
| net.launchpad.Gnuclad | exited | none | 27 KB | whole home (home) | none |
| net.leatherclient.LeatherClient | yes | none | 45 KB | ~/.local/share/LeatherClient | ~/.local/share/LeatherClient |
| net.line72.campcounselor | yes | none | 4 MB | none | none |
| net.lockbook.Lockbook | yes | none | 2 MB | ~/.var/app/net.lockbook.Lockbook/.lockbook (persist) | none |
| net.longturn.freeciv21 | not known | none | 64 KB | ~/.var/app/net.longturn.freeciv21/.local/share/freeciv21 (persist)<br>~/.var/app/net.longturn.freeciv21/.config/freeciv21 (persist) | none |
| net.lrclib.lrcget | not known | none | 2 MB | none | none |
| net.lugsole.bible_gui | not known | none | 2 MB | none | none |
| net.lutris.Lutris | not known | none | 1 MB | ~/.local/share/umu<br>whole home (home)<br>~/Games | ~/.local/share/umu<br>~/Games |
| net.mccompanion.MCCompanion | yes | none | 2 MB | none | none |
| net.mediaarea.AVIMetaEdit | yes | `~/.avimetaedit` (1 KB) | 63 KB | whole home (host) | none |
| net.mediaarea.BWFMetaEdit | yes | `~/.bwfmetaedit` (5 KB) | 2 MB | whole home (host) | none |
| net.mediaarea.DVAnalyzer | yes | none | 64 KB | whole home (host) | none |
| net.mediaarea.MOVMetaEdit | yes | none | 63 KB | whole home (host) | none |
| net.mediaarea.MediaConch | yes | none | 3 MB | whole home (host) | none |
| net.mediaarea.MediaInfo | not known | none | 307 KB | none | none |
| net.mediaarea.QCTools | yes | none | 2 MB | whole home (host) | none |
| net.meshlab.MeshLab | not known | none | 2 MB | whole home (host) | none |
| net.mkiol.Jupii | not known | none | 12 MB | none | none |
| net.mkiol.SpeechNote | not known | none | 178 MB | none | none |
| net.mullvad.MullvadBrowser | not known | none | 81 MB | ~/.var/app/net.mullvad.MullvadBrowser/.mullvad-browser (persist)<br>~/.var/app/net.mullvad.MullvadBrowser/.mullvad (persist) | none |
| net.natesales.Aviator | yes | none | 2 MB | whole home (host) | none |
| net.newpipe.NewPipe | not known | none | 3 MB | none | none |
| net.nmlgc.rec98.sh01 | yes | none | 2 MB | none | none |
| net.nogasgofast.adventure_wrench | yes | none | 200 KB | none | none |
| net.nokyan.Resources | not known | none | 2 MB | none | none |
| net.nymtech.NymVPN | not known | none | 2 MB | none | none |
| net.odamex.Odamex | not known | `~/.odamex` (0 B), empty, made by Flatpak at start | 42 KB | whole home (home)<br>~/.odamex | none |
| net.olofson.KoboDeluxe | yes | none | 2 MB | none | none |
| net.openbve_project.OpenBVE | yes | none | 40 KB | none | none |
| net.openhabittracker.OpenHabitTracker | yes | none | 134 KB | none | none |
| net.openra.OpenRA | not known | none | 2 MB | ~/.var/app/net.openra.OpenRA/.openra (persist) | none |
| net.opentabletdriver.OpenTabletDriver | not known | none | 110 KB | none | none |
| net.oz9aec.Gpredict | not known | none | 179 KB | ~/.var/app/net.oz9aec.Gpredict/.config/Gpredict (persist) | none |
| net.pcsx2.PCSX2 | not known | none | 90 KB | none | none |
| net.peercoin.peercoin-qt | yes | none | 16 MB | none | none |
| net.pioneerspacesim.Pioneer | not known | none | 2 MB | ~/.var/app/net.pioneerspacesim.Pioneer/.pioneer (persist) | none |
| net.pistegamez.PekkaKana2 | yes | none | 44 KB | ~/.var/app/net.pistegamez.PekkaKana2/.pekka-kana-2 (persist) | none |
| net.pixieditor.PixiEditor | not known | none | 2 MB | ~/.var/app/net.pixieditor.PixiEditor/.config/PixiEditor (persist)<br>~/.var/app/net.pixieditor.PixiEditor/.local/share/PixiEditor (persist) | none |
| net.poedit.Poedit | yes | none | 53 KB | whole home (home) | none |
| net.pokerth.PokerTH | not known | none | 2 MB | none | none |
| net.portswigger.BurpSuite-Community | not known | none | 59 KB | ~/.var/app/net.portswigger.BurpSuite-Community/.BurpSuite (persist)<br>~/.var/app/net.portswigger.BurpSuite-Community/.java (persist) | none |
| net.ptilouk.littlebrats | yes | none | 3 MB | none | none |
| net.ptilouk.nokta | yes | none | 3 MB | none | none |
| net.ptilouk.superfluous | exited | none | 40 KB | none | none |
| net.puddletag.puddletag | not known | none | 77 KB | none | none |
| net.purrdata.PurrData | yes | `~/.config/purr-data` (6 MB)<br>`~/.purr-data` (99 KB) | 2 MB | whole home (host) | none |
| net.qcde.QCDE | not known | none | 92 KB | ~/.var/app/net.qcde.QCDE/.config/zandronum (persist)<br>~/.var/app/net.qcde.QCDE/.config/doomseeker (persist) | none |
| net.qsl.QSSTV | yes | none | 64 KB | ~/.var/app/net.qsl.QSSTV/qsstv (persist) | none |
| net.redeclipse.RedEclipse | not known | none | 42 KB | ~/.var/app/net.redeclipse.RedEclipse/.redeclipse (persist) | none |
| net.retrodeck.retrodeck | not known | none | 309 KB | ~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam<br>whole home (host) | ~/.local/share/Steam<br>~/.var/app/com.valvesoftware.Steam |
| net.rpcs3.RPCS3 | not known | none | 318 KB | none | none |
| net.rpdev.OpenTodoList | yes | none | 2 MB | whole home (home) | none |
| net.runelite.RuneLite | not known | none | 47 KB | ~/.var/app/net.runelite.RuneLite/.runelite (persist) | none |
| net.sapples.LiveCaptions | not known | none | 2 MB | none | none |
| net.scribus.Scribus | not known | none | 76 KB | whole home (host) | none |
| net.sf.VICE | not known | none | 2 MB | whole home (home) | none |
| net.sf.metronomek | yes | none | 2 MB | none | none |
| net.sf.nootka | yes | none | 2 MB | whole home (home) | none |
| net.shadps4.shadPS4 | not known | none | 309 KB | whole home (home) | none |
| net.sonic_pi.SonicPi | not known | `~/.sonic-pi` (16 KB) | 78 KB | whole home (home) | none |
| net.sonobus.SonoBus | not known | none | 41 KB | ~/.var/app/net.sonobus.SonoBus/.config (persist) | none |
| net.sourceforge.Chessx | not known | none | 64 KB | none | none |
| net.sourceforge.DuneLegacy | not known | none | 41 KB | none | none |
| net.sourceforge.ExtremeTuxRacer | not known | none | 2 MB | ~/.var/app/net.sourceforge.ExtremeTuxRacer/.etr (persist) | none |
| net.sourceforge.Fillets | yes | none | 42 KB | ~/.var/app/net.sourceforge.Fillets/.fillets-ng (persist) | none |
| net.sourceforge.GrandOrgue | yes | `~/GrandOrgue` (9 KB) | 43 KB | whole home (home) | none |
| net.sourceforge.Hugin | not known | none | 2 MB | whole home (home) | none |
| net.sourceforge.Klavaro | not known | none | 41 KB | none | none |
| net.sourceforge.Lifeograph | yes | none | 2 MB | whole home (host) | none |
| net.sourceforge.OpenLieroX | exited | none | 2 MB | none | none |
| net.sourceforge.Pdfedit | not known | none | 40 KB | ~/.var/app/net.sourceforge.Pdfedit/.qt (persist)<br>~/.var/app/net.sourceforge.Pdfedit/.pdfedit (persist) | none |
| net.sourceforge.QtSpim | yes | none | 63 KB | none | none |
| net.sourceforge.Ri-li | yes | none | 41 KB | none | none |
| net.sourceforge.SDL-Ball | exited | none | 42 KB | none | none |
| net.sourceforge.Teo | yes | none | 45 KB | none | none |
| net.sourceforge.TuxFootball | yes | none | 2 MB | none | none |
| net.sourceforge.VMPK | not known | none | 304 KB | whole home (home) | none |
| net.sourceforge.artha.Artha | yes | none | 41 KB | none | none |
| net.sourceforge.atanks | yes | none | 42 KB | ~/.var/app/net.sourceforge.atanks/.atanks (persist) | none |
| net.sourceforge.audmes.audmes | yes | none | 41 KB | none | none |
| net.sourceforge.btanks | yes | none | 2 MB | ~/.var/app/net.sourceforge.btanks/.btanks (persist) | none |
| net.sourceforge.chromium-bsu | not known | none | 2 MB | none | none |
| net.sourceforge.ddrescueview | not known | none | 40 KB | none | none |
| net.sourceforge.dmidiplayer | not known | none | 77 KB | whole home (home) | none |
| net.sourceforge.efaxgtk | yes | none | 40 KB | whole home (home) | none |
| net.sourceforge.fretsonfire | exited | none | 42 KB | ~/.var/app/net.sourceforge.fretsonfire/.fretsonfire (persist) | none |
| net.sourceforge.fspclient | exited | none | 27 KB | whole home (home) | none |
| net.sourceforge.fuse_emulator.Fuse | not known | none | 41 KB | whole home (home) | none |
| net.sourceforge.jpdftweak.jPdfTweak | not known | none | 40 KB | none | none |
| net.sourceforge.kmetronome | yes | none | 77 KB | whole home (home) | none |
| net.sourceforge.kmidimon | yes | none | 77 KB | whole home (home) | none |
| net.sourceforge.lgames.Barrage | yes | none | 2 MB | none | none |
| net.sourceforge.lgames.LBreakoutHD | not known | none | 2 MB | ~/.var/app/net.sourceforge.lgames.LBreakoutHD/.lbreakouthd/themes (persist)<br>~/.var/app/net.sourceforge.lgames.LBreakoutHD/.lbreakouthd (persist)<br>~/.var/app/net.sourceforge.lgames.LBreakoutHD/.lbreakouthd/levels (persist) | none |
| net.sourceforge.lgames.LGeneral | exited | none | 41 KB | ~/.var/app/net.sourceforge.lgames.LGeneral/.lgames (persist) | none |
| net.sourceforge.lgames.LMarbles | yes | none | 2 MB | none | none |
| net.sourceforge.lgames.LPairs2 | yes | none | 2 MB | ~/.var/app/net.sourceforge.lgames.LPairs2/. (persist) | none |
| net.sourceforge.lgames.LTris | not known | none | 2 MB | none | none |
| net.sourceforge.liferea | not known | none | 3 MB | none | none |
| net.sourceforge.m64py.M64Py | not known | none | 73 KB | none | none |
| net.sourceforge.mars-game | yes | none | 2 MB | ~/.var/app/net.sourceforge.mars-game/.marsshooter (persist) | none |
| net.sourceforge.mcomix | not known | none | 96 KB | none | none |
| net.sourceforge.molsketch | yes | none | 98 KB | none | none |
| net.sourceforge.osmo | yes | none | 266 KB | none | none |
| net.sourceforge.pdfchain | not known | none | 41 KB | ~/.var/app/net.sourceforge.pdfchain/.java (persist) | none |
| net.sourceforge.projectM | not known | none | 2 MB | none | none |
| net.sourceforge.qtpfsgui.LuminanceHDR | yes | `~/.config/luminance-hdr` (0 B) | 2 MB | whole home (home) | none |
| net.sourceforge.quakespasm.Quakespasm | not known | none | 41 KB | none | none |
| net.sourceforge.roccat.roccat-tools | exited | none | 44 KB | none | none |
| net.sourceforge.scidavis | not known | none | 66 KB | whole home (home) | none |
| net.sourceforge.scidvspc.scidvspc | yes | none | 42 KB | ~/.var/app/net.sourceforge.scidvspc.scidvspc/.scidvspc (persist) | none |
| net.sourceforge.squirrel_sql | yes | none | 293 KB | none | none |
| net.sourceforge.tomatoes.IHaveNoTomatoes | exited | none | 42 KB | ~/.var/app/net.sourceforge.tomatoes.IHaveNoTomatoes/.tomatoes (persist) | none |
| net.sourceforge.torcs | not known | none | 2 MB | ~/.var/app/net.sourceforge.torcs/.torcs (persist) | none |
| net.sourceforge.uhexen2.uhexen2 | yes | none | 41 KB | ~/.var/app/net.sourceforge.uhexen2.uhexen2/.hexen2 (persist) | none |
| net.sourceforge.uqm_mods.UQM-MegaMod | exited | none | 2 MB | ~/.var/app/net.sourceforge.uqm_mods.UQM-MegaMod/.uqm-megamod (persist) | none |
| net.sourceforge.wavbreaker | yes | none | 40 KB | whole home (home) | none |
| net.sourceforge.wxEDID | yes | none | 41 KB | none | none |
| net.stabyourself.nottetris2 | not known | none | 2 MB | none | none |
| net.supertuxkart.SuperTuxKart | not known | none | 83 MB | none | none |
| net.tabletopclub.TabletopClub | not known | none | 118 MB | none | none |
| net.tedomum.CapBattleship | exited | none | 42 KB | none | none |
| net.tidycustoms.Publii | yes | none | 4 MB | none | none |
| net.trowell.kotoba | not known | none | 2 MB | none | none |
| net.trowell.mojitori | not known | none | 2 MB | none | none |
| net.trowell.typesetter | not known | none | 2 MB | none | none |
| net.unvanquished.Unvanquished | not known | none | 9 MB | none | none |
| net.veloren.airshipper | not known | none | 2 MB | none | none |
| net.veloren.veloren | not known | none | 2 MB | none | none |
| net.vistava.vistava | yes | none | 5 MB | none | none |
| net.warsow.Warsow | yes | none | 2 MB | none | none |
| net.waterfox.waterfox | not known | none | 62 MB | ~/.var/app/net.waterfox.waterfox/.waterfox (persist) | none |
| net.werwolv.ImHex | not known | none | 12 MB | none | none |
| net.windower.Lumoria | not known | none | 2 MB | none | none |
| net.worldofpadman.WoP | yes | none | 2 MB | ~/.var/app/net.worldofpadman.WoP/.padman (persist) | none |
| net.wz2100.wz2100 | not known | none | 2 MB | none | none |
| net.xm1math.Texmaker | yes | none | 80 KB | none | none |
| net.xmind.XMind | not known | `~/.pki` (64 KB) | 4 MB | whole home (home) | none |
| net.xmind.XMind8 | not known | none | 160 MB | none | none |
| net.zdechov.app.AcronymDecoder | yes | none | 65 KB | none | none |
| net.zdechov.app.C-evo | yes | none | 2 MB | none | none |
| net.zdechov.app.LazFuck | yes | none | 71 KB | none | none |
| net.zdechov.app.TransLines | yes | none | 67 KB | none | none |
| net.zdechov.app.Tunneler | yes | none | 69 KB | none | none |
| net.zdechov.app.vCardStudio | not known | none | 66 KB | none | none |
| net.zdechov.app.x2048 | not known | none | 76 KB | none | none |
| net.zdechov.app.xTactics | yes | none | 65 KB | none | none |
| net.zgcoder.skycheckers | yes | none | 2 MB | none | none |
| network.bisq.Bisq | not known | none | 2 MB | ~/.var/app/network.bisq.Bisq/.local/share/Bisq (persist) | none |
| network.loki.Session | not known | `~/.pki` (64 KB) | 6 MB | whole home (home) | none |
| nl.andreasknoben.Laser | not known | none | 4 MB | none | none |
| nl.brixit.powersupply | yes | none | 44 KB | none | none |
| nl.brixit.wiremapper | yes | none | 45 KB | none | none |
| nl.emphisia.icon | not known | none | 2 MB | none | none |
| nl.euro_office.desktopeditors | not known | none | 4 MB | none | none |
| nl.g4d.Girens | yes | none | 2 MB | none | none |
| nl.hjdskes.gcolor3 | not known | none | 41 KB | none | none |
| nl.jknaapen.fladder | not known | none | 2 MB | none | none |
| nl.lostboys.rollemup | not known | none | 41 KB | none | none |
| nl.openoffice.bluefish | not known | none | 81 KB | whole home (host) | none |
| nl.sarine.gpx-viewer | yes | none | 2 MB | whole home (home) | none |
| nl.v0yd.Capsule | yes | none | 2 MB | none | none |
| no.bragefuglseth.Keypunch | not known | none | 2 MB | none | none |
| no.mifi.losslesscut | not known | none | 4 MB | none | none |
| one.ablaze.floorp | not known | none | 43 MB | ~/.local/share/applications<br>~/.local/share/icons<br>~/.var/app/one.ablaze.floorp/.floorp (persist) | ~/.local/share/applications<br>~/.local/share/icons |
| one.alynx.FlipClock | not known | none | 2 MB | none | none |
| one.flipperzero.qFlipper | not known | none | 3 MB | none | none |
| one.jwr.interstellar | yes | none | 2 MB | none | none |
| one.k8ie.Identities | yes | none | 2 MB | none | none |
| one.mixin.messenger | exited | none | 45 KB | whole home (home) | none |
| one.naiara.Kuychi | yes | none | 2 MB | none | none |
| online.hatsune_miku.tachidesk-vaadinui | yes | none | 233 KB | ~/.var/app/online.hatsune_miku.tachidesk-vaadinui/.TachideskVaadinUI (persist) | none |
| org.DolphinEmu.dolphin-emu | not known | none | 333 KB | none | none |
| org._2006Scape.Launcher | yes | `~/2006Scape` (41 B) | 41 KB | ~/2006Scape | none |
| org._2009scape.Launcher | not known | none | 2 MB | none | none |
| org._3fz.mtoc | not known | none | 5 MB | none | none |
| org._99managers.futsal-edition | yes | none | 3 MB | none | none |
| org.adishatz.Screenshot | not known | none | 2 MB | none | none |
| org.aegisub.Aegisub | not known | none | 62 KB | ~/.var/app/org.aegisub.Aegisub/.aegisub (persist) | none |
| org.ajsmith.RegistrySpy | exited | none | 77 KB | none | none |
| org.alienarena.alienarena | not known | none | 2 MB | none | none |
| org.altaqwaa.Altaqwaa | yes | none | 512 MB | none | none |
| org.altlinux.Tailor | not known | none | 2 MB | none | none |
| org.altlinux.Tuner | not known | none | 2 MB | ~/.config/dconf | ~/.config/dconf |
| org.americanmonk.TipitakaPaliReader | exited | none | 2 MB | none | none |
| org.angryip.ipscan | not known | none | 1 MB | ~/.var/app/org.angryip.ipscan/.swt (persist)<br>~/.var/app/org.angryip.ipscan/.java (persist) | none |
| org.apache.directory.studio | not known | none | 11 MB | ~/.var/app/org.apache.directory.studio/.ApacheDirectoryStudio (persist)<br>~/.var/app/org.apache.directory.studio/.eclipse (persist) | none |
| org.apache.jmeter | yes | none | 50 KB | ~/.var/app/org.apache.jmeter/.java/.userPrefs (persist) | none |
| org.apache.netbeans | not known | `~/.cache/netbeans` (20 MB)<br>`~/.java` (30 KB)<br>`~/.netbeans` (88 KB) | 76 KB | whole home (host) | none |
| org.archivekeep.ArchiveKeep | yes | none | 2 MB | whole home (home) | none |
| org.ardour.Ardour | not known | none | 44 KB | whole home (home) | none |
| org.armagetronad.ArmagetronAdvanced | not known | none | 2 MB | none | none |
| org.arrl.trustedqsl | yes | `~/.tqsl` (12 KB) | 43 KB | whole home (home) | none |
| org.artisan_scope.artisan | yes | none | 139 KB | none | none |
| org.artsoft.rocksndiamonds | yes | none | 2 MB | none | none |
| org.asamk.SignalCli | exited | none | 41 KB | whole home (home) | none |
| org.asc_hq.ASC | yes | none | 2 MB | none | none |
| org.astermail.Mail | not known | none | 407 KB | none | none |
| org.atheme.audacious | not known | none | 323 KB | none | none |
| org.audacityteam.Audacity | not known | `~/Documents/Audacity4` (0 B) | 3 MB | whole home (home) | none |
| org.audiveris.audiveris | not known | none | 41 KB | ~/.var/app/org.audiveris.audiveris/~/.audiveris (persist) | none |
| org.avidemux.Avidemux | not known | `~/.avidemux6` (2 KB) | 66 KB | whole home (host)<br>~/.var/app/org.avidemux.Avidemux/.avidemux6 (persist) | none |
| org.azahar_emu.Azahar | not known | none | 2 MB | ~/.local/share/applications | ~/.local/share/applications |
| org.b3log.siyuan | not known | none | 42 KB | ~/.var/app/org.b3log.siyuan/.config/siyuan (persist)<br>~/.var/app/org.b3log.siyuan/.config/SiYuan (persist)<br>~/.var/app/org.b3log.siyuan/.config/SiYuan-Electron (persist)<br>~/.var/app/org.b3log.siyuan/SiYuan (persist) | none |
| org.babelserver.spekter | yes | none | 2 MB | none | none |
| org.beagleboard.imagingutility | yes | none | 4 MB | none | none |
| org.beeref.BeeRef | not known | none | 112 KB | whole home (host) | none |
| org.biblemulti.thelife | not known | none | 210 MB | none | none |
| org.bino3d.bino | not known | none | 2 MB | ~/.local/share/Steam/logs | ~/.local/share/Steam/logs |
| org.bionus.Grabber | not known | none | 2 MB | whole home (host) | none |
| org.bitcoin_safe.BitcoinSafe | yes | none | 84 KB | none | none |
| org.bitcoincore.bitcoin-qt | not known | none | 16 MB | none | none |
| org.bitfighter.Bitfighter | yes | none | 2 MB | none | none |
| org.blackfennec.app | yes | none | 2 MB | none | none |
| org.bleachbit.BleachBit | not known | `~/.config/bleachbit` (660 B) | 45 KB | whole home (home)<br>~/.var/app | ~/.var/app |
| org.blender.Blender | not known | none | 4 MB | whole home (host) | none |
| org.blue_nebula.BlueNebula | yes | none | 42 KB | ~/.var/app/org.blue_nebula.BlueNebula/.blue-nebula (persist) | none |
| org.bluej.BlueJ | not known | none | 2 MB | ~/.var/app/org.bluej.BlueJ/.bluej (persist) | none |
| org.bluesabre.MenuLibre | not known | `~/.gnome` (0 B) | 45 KB | ~/.local/share/applications<br>~/.gnome | ~/.local/share/applications |
| org.briarproject.Briar | not known | none | 2 MB | ~/.var/app/org.briarproject.Briar/.briar (persist)<br>~/.var/app/org.briarproject.Briar/.java (persist) | none |
| org.bunkus.mkvtoolnix-gui | not known | none | 2 MB | whole home (host) | none |
| org.bzflag.BZFlag | exited | none | 2 MB | ~/.var/app/org.bzflag.BZFlag/.bzf (persist) | none |
| org.caione.GScope | yes | none | 40 KB | whole home (host) | none |
| org.cataclysmbn.CataclysmBN | not known | none | 43 KB | none | none |
| org.cataclysmdda.CataclysmDDA | not known | none | 42 KB | none | none |
| org.chessmd.chessmd | not known | none | 76 KB | none | none |
| org.chipass.ChiPass | not known | none | 78 KB | ~/.config/chromium<br>~/.config/BraveSoftware/Brave-Browser<br>~/.local/share/torbrowser/tbb/x86_64/tor-browser_en-US/Browser/TorBrowser/Data/Browser/.mozilla<br>~/.config/microsoft-edge<br>~/.config/google-chrome<br>~/.mozilla<br>~/.config/vivaldi | ~/.config/chromium<br>~/.config/BraveSoftware/Brave-Browser<br>~/.local/share/torbrowser/tbb/x86_64/tor-browser_en-US/Browser/TorBrowser/Data/Browser/.mozilla<br>~/.config/microsoft-edge<br>~/.config/google-chrome<br>~/.mozilla<br>~/.config/vivaldi |
| org.chocolate_doom.ChocolateDoom | not known | none | 2 MB | none | none |
| org.chrisoft.qmidiplayer | not known | none | 77 KB | whole home (host) | none |
| org.chromium.Chromium | not known | none | 90 MB | whole home (home) | none |
| org.claws_mail.Claws-Mail | not known | `~/.claws-mail` (7 KB) | 44 KB | whole home (home) | none |
| org.clementine_player.Clementine | not known | none | 5 MB | none | none |
| org.cloudcompare.CloudCompare | not known | none | 79 KB | whole home (home) | none |
| org.cockpit_project.CockpitClient | not known | none | 2 MB | none | none |
| org.codeblocks.codeblocks | not known | none | 78 KB | whole home (home) | none |
| org.communitybig.ashyterm | not known | `~/.config/ashyterm` (0 B) | 2 MB | whole home (host) | none |
| org.contourterminal.Contour | not known | none | 3 MB | none | none |
| org.cosmic_utils.enroll | not known | none | 41 KB | ~/.config/cosmic | ~/.config/cosmic |
| org.cryptomator.Cryptomator | not known | `~/.config/Cryptomator` (790 B) | 2 MB | whole home (home) | none |
| org.cubocore.CoreAction | yes | `~/.config/cubocore` (433 B) | 76 KB | whole home (home) | none |
| org.cubocore.CoreArchiver | not known | `~/.config/cubocore` (261 B) | 76 KB | whole home (home) | none |
| org.cubocore.CoreFM | not known | `~/.config/cubocore` (309 B) | 76 KB | whole home (host) | none |
| org.cubocore.CoreHunt | yes | `~/.config/cubocore` (257 B) | 76 KB | whole home (home) | none |
| org.cubocore.CoreImage | yes | `~/.config/cubocore` (291 B) | 76 KB | whole home (host) | none |
| org.cubocore.CoreInfo | yes | `~/.config/cubocore` (257 B) | 77 KB | whole home (home) | none |
| org.cubocore.CoreKeyboard | not known | `~/.config/cubocore` (344 B) | 76 KB | whole home (home) | none |
| org.cubocore.CorePDF | yes | `~/.config/cubocore` (290 B) | 77 KB | whole home (home) | none |
| org.cubocore.CorePad | yes | `~/.config/cubocore` (372 B) | 76 KB | whole home (home) | none |
| org.cubocore.CorePaint | yes | `~/.config/cubocore` (258 B) | 76 KB | whole home (home) | none |
| org.cubocore.CoreRenamer | yes | `~/.config/cubocore` (260 B) | 76 KB | whole home (host) | none |
| org.cubocore.CoreShot | yes | `~/.config/cubocore` (329 B)<br>`~/Pictures/Screenshots` (0 B) | 76 KB | whole home (home) | none |
| org.cubocore.CoreStats | yes | `~/.config/cubocore` (258 B) | 77 KB | whole home (home) | none |
| org.cubocore.CoreTime | yes | `~/.config/cubocore` (257 B) | 76 KB | whole home (home) | none |
| org.cutwire.Drift | not known | none | 2 MB | none | none |
| org.cutwire.Prism | not known | none | 2 MB | none | none |
| org.cvfosammmm.Lemma | yes | none | 2 MB | whole home (home) | none |
| org.cvfosammmm.Setzer | yes | none | 2 MB | whole home (host) | none |
| org.cznic.Datovka | yes | none | 256 KB | none | none |
| org.d3cod3.Mosaic | yes | none | 4 MB | whole home (host) | none |
| org.damask_multiphysics.DAMASK_grid | exited | none | 42 KB | none | none |
| org.damask_multiphysics.DAMASK_mesh | exited | none | 42 KB | none | none |
| org.darktable.Darktable | not known | none | 4 MB | whole home (host) | none |
| org.dash.dash-core | yes | `~/.dashcore` (0 B), empty, made by Flatpak at start | 266 KB | ~/.dashcore | none |
| org.davmail.DavMail | not known | none | 48 KB | none | none |
| org.dbgate.DbGate | not known | none | 4 MB | ~/.var/app/org.dbgate.DbGate/.dbgate (persist) | none |
| org.debian.TuxPuck | yes | none | 41 KB | none | none |
| org.deidentifier.arx | yes | none | 46 KB | none | none |
| org.deluge_torrent.deluge | not known | none | 52 KB | none | none |
| org.denemo.Denemo | yes | `~/.denemo-2.6.49` (3 KB) | 1 MB | whole home (home) | none |
| org.deskflow.deskflow | not known | none | 307 KB | none | none |
| org.desktop_plus.desktop-plus | not known | `~/.gitconfig` (126 B) | 4 MB | whole home (host) | none |
| org.desmume.DeSmuME | not known | none | 41 KB | none | none |
| org.develz.Crawl | not known | `~/.crawl` (11 MB) | 2 MB | ~/.crawl | none |
| org.dhewm3.Dhewm3 | not known | none | 41 KB | none | none |
| org.diasurgical.DevilutionX | not known | none | 2 MB | none | none |
| org.dpsoftware.FireflyLuciferin | yes | `~/.config/systemd` (280 B) | 2 MB | ~/.config/systemd/user | none |
| org.duckdns.bugfreeblog.mldonkeynext | yes | none | 2 MB | none | none |
| org.duckstation.DuckStation | not known | none | 51 KB | none | none |
| org.dune3d.dune3d | not known | none | 2 MB | whole home (home) | none |
| org.dupot.beatmatchtopass | yes | none | 3 MB | none | none |
| org.dupot.easyflatpak | not known | none | 46 MB | none | none |
| org.dupot.littleadventure | yes | none | 3 MB | ~/.var/app/org.dupot.littleadventure/.local/share/godot/app_userdata/LittleAdventure (persist) | none |
| org.dupot.littleescape | yes | none | 3 MB | none | none |
| org.dupot.savethesheep | yes | none | 3 MB | none | none |
| org.dupot.typetofight | yes | none | 3 MB | none | none |
| org.easycoding.TunedSwitcher | yes | none | 77 KB | none | none |
| org.easyrpg.player | not known | none | 40 KB | whole home (home) | none |
| org.eclipse.Java | not known | none | 3 MB | whole home (host)<br>~/.var/app/org.eclipse.Java/.eclipse (persist) | none |
| org.eclipse.iot.fourdiac.Ide | yes | `~/.eclipse` (3 MB) | 45 KB | whole home (host)<br>~/.var/app/org.eclipse.iot.fourdiac.Ide//app/ (persist) | none |
| org.eclipse.sumo | yes | none | 60 KB | whole home (home) | none |
| org.ecosia.Browser | not known | none | 16 MB | ~/.config/kioslaverc<br>~/.var/app/org.ecosia.Browser/.pki (persist) | ~/.config/kioslaverc |
| org.electroncash.ElectronCash | yes | none | 75 MB | ~/.var/app/org.electroncash.ElectronCash/.electron-cash (persist) | none |
| org.electrum.electrum | not known | none | 74 MB | ~/.var/app/org.electrum.electrum/.electrum (persist) | none |
| org.emptyflow.ArdorQuery | yes | none | 2 MB | whole home (host) | none |
| org.endlessaccess.threadbare | yes | none | 3 MB | none | none |
| org.endlessos.Key | not known | none | 2 MB | none | none |
| org.enjoyingfoss.FOSStriangulator | yes | none | 40 KB | whole home (home) | none |
| org.entangle_photo.Manager | not known | none | 4 MB | none | none |
| org.equeim.Tremotesf | yes | none | 79 KB | none | none |
| org.equicord.equibop | not known | none | 4 MB | ~/.steam | ~/.steam |
| org.eu.getcatalyst.Catalyst | yes | none | 4 MB | none | none |
| org.eu.wabarc.wayback | exited | none | 40 KB | none | none |
| org.exaile.Exaile | exited | none | 3 MB | none | none |
| org.exbin.BinEd | not known | `~/.config/ExBin Project` (2 KB)<br>`~/.java` (19 KB) | 40 KB | whole home (home) | none |
| org.expresslrs.ExpressLRSConfigurator | yes | none | 4 MB | ~/.var/app/org.expresslrs.ExpressLRSConfigurator/.platformio (persist) | none |
| org.eyecreate.qiflora | yes | none | 2 MB | none | none |
| org.eyecreate.vehiclevoyage | yes | none | 2 MB | none | none |
| org.famistudio.FamiStudio | not known | none | 2 MB | whole home (home) | none |
| org.fcast.Receiver | not known | none | 2 MB | none | none |
| org.fcast.Sender | not known | none | 4 MB | none | none |
| org.fcitx.Fcitx5 | not known | `~/.cache/ibus` (0 B), empty, made by Flatpak at start<br>`~/.config/fcitx` (0 B), empty, made by Flatpak at start<br>`~/.config/ibus` (64 B) | 391 KB | ~/.config/ibus<br>~/.cache/ibus<br>~/.config/kxkbrc<br>~/.config/fcitx | ~/.config/kxkbrc |
| org.fedoraproject.MediaWriter | not known | none | 2 MB | whole home (host) | none |
| org.feichtmeier.Musicpod | not known | none | 2 MB | none | none |
| org.ferdium.Ferdium | not known | none | 4 MB | none | none |
| org.filezillaproject.Filezilla | not known | none | 94 KB | whole home (host) | none |
| org.filmulator.Filmulator | yes | none | 3 MB | whole home (home) | none |
| org.firestormviewer.FirestormViewer | not known | `~/.firestorm_x64` (17 KB) | 92 KB | ~/.firestorm_x64 | none |
| org.firo.firo-qt | yes | none | 41 KB | none | none |
| org.fkoehler.KTailctl | not known | none | 2 MB | none | none |
| org.flameshot.Flameshot | not known | none | 77 KB | none | none |
| org.flarerpg.Flare | not known | none | 41 KB | none | none |
| org.flathub.electron-sample-app | not known | none | 4 MB | none | none |
| org.flathub.flatpak-external-data-checker | exited | none | 82 KB | whole home (home) | none |
| org.flatpak.Builder | exited | none | 81 KB | whole home (host)<br>~/.local/share/flatpak | ~/.local/share/flatpak |
| org.flatpak.qtdemo | not known | none | 2 MB | whole home (host) | none |
| org.flightgear.FlightGear | not known | none | 310 KB | ~/.var/app/org.flightgear.FlightGear/.fgfs (persist) | none |
| org.flowkeeper.Flowkeeper | yes | none | 79 KB | none | none |
| org.flozz.calcleaner | yes | none | 45 KB | none | none |
| org.flozz.yoga-image-optimizer | yes | none | 40 KB | whole home (host) | none |
| org.flycast.Flycast | not known | none | 2 MB | none | none |
| org.fontforge.FontForge | not known | none | 42 KB | whole home (host) | none |
| org.fooyin.fooyin | not known | none | 493 KB | none | none |
| org.fossasia.BadgeMagic | yes | none | 2 MB | none | none |
| org.freac.freac | not known | none | 43 KB | whole home (host) | none |
| org.free_astro.ser_player | yes | none | 77 KB | none | none |
| org.freecad.FreeCAD | not known | none | 2 MB | whole home (host) | none |
| org.freeciv.gtk322 | yes | `~/.freeciv` (0 B), empty, made by Flatpak at start | 41 KB | ~/.freeciv | none |
| org.freeciv.gtk4 | yes | `~/.freeciv` (0 B), empty, made by Flatpak at start | 2 MB | ~/.freeciv | none |
| org.freeciv.qt | yes | `~/.freeciv` (0 B), empty, made by Flatpak at start | 77 KB | ~/.freeciv | none |
| org.freeciv.sdl2 | yes | `~/.freeciv` (13 KB) | 2 MB | ~/.freeciv | none |
| org.freecol.FreeCol | yes | none | 49 KB | none | none |
| org.freedesktop.Bustle | not known | none | 2 MB | none | none |
| org.freedesktop.GstDebugViewer | yes | none | 45 KB | none | none |
| org.freedesktop.Piper | not known | none | 45 KB | none | none |
| org.freedesktop.Tuhi | yes | none | 45 KB | none | none |
| org.freedesktop.adriconf | yes | none | 2 MB | whole home (host) | none |
| org.freedesktop.appstream-glib | exited | none | 28 KB | whole home (host) | none |
| org.freedesktop.appstream.cli | exited | none | 41 KB | whole home (host) | none |
| org.freedesktop.appstream.generator | exited | none | 41 KB | whole home (host) | none |
| org.freedesktop.fwupd | exited | none | 46 KB | none | none |
| org.freedownloadmanager.Manager | not known | none | 5 MB | none | none |
| org.freefilesync.FreeFileSync | not known | none | 53 KB | ~/.var/app<br>whole home (host) | ~/.var/app |
| org.freeorion.FreeOrion | yes | none | 2 MB | none | none |
| org.freeplane.App | not known | `~/.java` (19 KB) | 53 KB | whole home (home) | none |
| org.frescobaldi.Frescobaldi | not known | none | 81 KB | whole home (home) | none |
| org.frozen_bubble.frozen-bubble | not known | none | 43 KB | ~/.var/app/org.frozen_bubble.frozen-bubble/.frozen-bubble (persist) | none |
| org.gabmus.hydrapaper | not known | none | 2 MB | none | none |
| org.gabmus.notorious | yes | `~/Documents/Notes` (0 B)<br>`~/Projects` (0 B)<br>`~/Public` (0 B)<br>`~/Templates` (0 B) | 75 KB | whole home (home) | none |
| org.gabmus.swatch | yes | none | 2 MB | none | none |
| org.gabmus.whatip | not known | none | 2 MB | none | none |
| org.gahshomar.Gahshomar | yes | none | 45 KB | none | none |
| org.gajim.Gajim | not known | none | 4 MB | ~/.gnupg | ~/.gnupg |
| org.gaphor.Gaphor | not known | none | 2 MB | whole home (home) | none |
| org.garudalinux.firedragon | not known | none | 39 MB | ~/.var/app/org.garudalinux.firedragon/.firedragon (persist) | none |
| org.geany.Geany | not known | none | 84 KB | whole home (host) | none |
| org.geeqie.Geeqie | not known | none | 2 MB | whole home (host) | none |
| org.gemrb.gemrb | exited | none | 2 MB | none | none |
| org.genivi.DLTViewer | yes | none | 76 KB | ~/.var/app/org.genivi.DLTViewer/.dlt (persist) | none |
| org.geogebra.GeoGebra | not known | `~/.pki` (64 KB) | 3 MB | whole home (home) | none |
| org.gephi.Gephi | not known | `~/.cache/gephi` (24 MB)<br>`~/.gephi` (37 KB)<br>`~/.java` (20 KB) | 2 MB | whole home (home) | none |
| org.getmonero.Monero | not known | none | 2 MB | ~/.var/app/org.getmonero.Monero/Monero (persist)<br>~/.var/app/org.getmonero.Monero/.p2pool (persist)<br>~/.var/app/org.getmonero.Monero/.bitmonero (persist) | none |
| org.getoutline.OutlineClient | yes | none | 3 MB | none | none |
| org.getoutline.OutlineManager | yes | none | 4 MB | none | none |
| org.getzola.zola | exited | none | 40 KB | whole home (host) | none |
| org.ghidra_sre.Ghidra | not known | `~/.java` (20 KB) | 85 KB | whole home (home) | none |
| org.gimp.GIMP | not known | `~/.config/GIMP` (306 KB) | 52 KB | ~/.config/GIMP<br>whole home (host) | none |
| org.gitfourchette.gitfourchette | not known | none | 77 KB | whole home (host) | none |
| org.gna.Warmux | yes | none | 44 KB | none | none |
| org.gnome.Aisleriot | not known | none | 45 KB | none | none |
| org.gnome.Boxes | not known | none | 2 MB | whole home (host) | none |
| org.gnome.Brasero | not known | none | 3 MB | whole home (home) | none |
| org.gnome.BreakTimer | yes | none | 2 MB | none | none |
| org.gnome.Builder | not known | `~/.cache/font-dirs.xml` (105 B)<br>`~/Projects` (9 MB) | 2 MB | ~/.local/share/flatpak<br>whole home (host) | ~/.local/share/flatpak |
| org.gnome.Calculator | not known | none | 2 MB | none | none |
| org.gnome.Calendar | not known | none | 2 MB | none | none |
| org.gnome.Calls | not known | none | 2 MB | none | none |
| org.gnome.Characters | not known | none | 2 MB | none | none |
| org.gnome.Chess | not known | none | 2 MB | none | none |
| org.gnome.ColorViewer | yes | none | 45 KB | none | none |
| org.gnome.Connections | not known | none | 47 KB | none | none |
| org.gnome.Contacts | not known | none | 4 MB | ~/.local/share/pixmaps/faces | ~/.local/share/pixmaps/faces |
| org.gnome.Crosswords.Editor | yes | none | 2 MB | none | none |
| org.gnome.Crosswords | not known | none | 2 MB | none | none |
| org.gnome.Decibels | not known | none | 4 MB | none | none |
| org.gnome.DejaDup | not known | none | 2 MB | ~/.var/app<br>whole home (host) | ~/.var/app |
| org.gnome.EasyTAG | not known | none | 46 KB | none | none |
| org.gnome.Epiphany | not known | none | 23 MB | none | none |
| org.gnome.Evince | not known | none | 47 KB | none | none |
| org.gnome.Evolution | not known | none | 2 MB | ~/.config/gnupg<br>~/.gnupg<br>~/.pki<br>~/.config/pki | ~/.config/gnupg<br>~/.gnupg<br>~/.pki<br>~/.config/pki |
| org.gnome.Extensions | not known | none | 2 MB | none | none |
| org.gnome.FileRoller | not known | none | 2 MB | whole home (home) | none |
| org.gnome.Firmware | not known | none | 2 MB | none | none |
| org.gnome.Four-in-a-row | yes | none | 46 KB | none | none |
| org.gnome.Fractal | not known | none | 4 MB | none | none |
| org.gnome.GHex | not known | none | 2 MB | whole home (host) | none |
| org.gnome.GTG | yes | none | 74 KB | none | none |
| org.gnome.Geary | not known | none | 2 MB | none | none |
| org.gnome.Genius | not known | none | 40 KB | ~/.var/app/org.gnome.Genius/.genius (persist)<br>~/.var/app/org.gnome.Genius/.gnome2 (persist) | none |
| org.gnome.Gnote | not known | none | 2 MB | none | none |
| org.gnome.Gtranslator | not known | none | 2 MB | whole home (home) | none |
| org.gnome.Hamster | exited | none | 2 MB | none | none |
| org.gnome.HexGL | yes | none | 42 KB | none | none |
| org.gnome.Hitori | yes | none | 45 KB | none | none |
| org.gnome.Keysign | yes | none | 3 MB | none | none |
| org.gnome.Klotski | yes | none | 46 KB | none | none |
| org.gnome.LightsOff | yes | none | 2 MB | none | none |
| org.gnome.Logs | not known | none | 2 MB | none | none |
| org.gnome.Lollypop | not known | none | 4 MB | none | none |
| org.gnome.Loupe | not known | none | 2 MB | whole home (host) | none |
| org.gnome.Mahjongg | not known | none | 2 MB | none | none |
| org.gnome.Manuals | not known | none | 2 MB | ~/.local/share/flatpak | ~/.local/share/flatpak |
| org.gnome.Maps | not known | none | 2 MB | none | none |
| org.gnome.Mines | not known | none | 2 MB | none | none |
| org.gnome.Music | not known | none | 5 MB | none | none |
| org.gnome.NetworkDisplays | not known | none | 4 MB | none | none |
| org.gnome.Nibbles | not known | none | 2 MB | none | none |
| org.gnome.Notes | not known | none | 2 MB | none | none |
| org.gnome.OCRFeeder | not known | none | 55 KB | whole home (home) | none |
| org.gnome.OfficeRunner | exited | none | 45 KB | none | none |
| org.gnome.Papers | not known | none | 2 MB | none | none |
| org.gnome.Pinpoint | yes | none | 3 MB | whole home (home) | none |
| org.gnome.Podcasts | not known | none | 4 MB | none | none |
| org.gnome.Polari | not known | none | 2 MB | ~/.local/share/TpLogger | ~/.local/share/TpLogger |
| org.gnome.PowerStats | not known | none | 2 MB | none | none |
| org.gnome.Quadrapassel | not known | none | 2 MB | none | none |
| org.gnome.Recipes | not known | none | 45 KB | none | none |
| org.gnome.Reversi | not known | none | 2 MB | none | none |
| org.gnome.Rhythmbox3 | not known | none | 3 MB | none | none |
| org.gnome.Robots | yes | none | 4 MB | none | none |
| org.gnome.Shotwell | not known | none | 4 MB | none | none |
| org.gnome.Showtime | not known | none | 4 MB | none | none |
| org.gnome.SimpleScan | not known | none | 2 MB | none | none |
| org.gnome.Snapshot | not known | none | 4 MB | none | none |
| org.gnome.Solanum | not known | none | 4 MB | none | none |
| org.gnome.SoundJuicer | not known | none | 3 MB | none | none |
| org.gnome.SoundRecorder | not known | none | 4 MB | ~/Recordings | ~/Recordings |
| org.gnome.Sudoku | not known | none | 2 MB | none | none |
| org.gnome.SwellFoop | not known | none | 2 MB | none | none |
| org.gnome.Tali | yes | none | 46 KB | none | none |
| org.gnome.Taquin | yes | none | 46 KB | none | none |
| org.gnome.Tetravex | not known | none | 45 KB | none | none |
| org.gnome.TextEditor | not known | none | 2 MB | whole home (host) | none |
| org.gnome.Todo | not known | none | 2 MB | none | none |
| org.gnome.Totem | not known | none | 3 MB | none | none |
| org.gnome.TwentyFortyEight | not known | none | 2 MB | none | none |
| org.gnome.Weather | not known | none | 2 MB | none | none |
| org.gnome.World.Citations | not known | none | 2 MB | none | none |
| org.gnome.World.Iotas | not known | none | 2 MB | none | none |
| org.gnome.World.PikaBackup | not known | none | 2 MB | ~/.var/app<br>whole home (host) | ~/.var/app |
| org.gnome.World.Secrets | not known | none | 2 MB | none | none |
| org.gnome.atomix | yes | none | 46 KB | none | none |
| org.gnome.baobab | not known | none | 2 MB | ~/.var/app<br>whole home (host) | ~/.var/app |
| org.gnome.clocks | not known | none | 2 MB | none | none |
| org.gnome.design.AppIconPreview | yes | none | 2 MB | none | none |
| org.gnome.design.Contrast | yes | none | 2 MB | none | none |
| org.gnome.design.Emblem | not known | none | 2 MB | none | none |
| org.gnome.design.IconLibrary | not known | none | 2 MB | none | none |
| org.gnome.design.Lorem | not known | none | 2 MB | none | none |
| org.gnome.design.Palette | yes | none | 2 MB | none | none |
| org.gnome.design.SymbolicPreview | yes | none | 2 MB | whole home (home) | none |
| org.gnome.design.Typography | yes | none | 2 MB | none | none |
| org.gnome.dspy | not known | none | 2 MB | none | none |
| org.gnome.eog | not known | none | 46 KB | whole home (host) | none |
| org.gnome.five-or-more | not known | none | 45 KB | none | none |
| org.gnome.font-viewer | not known | none | 2 MB | ~/.local/share/fonts | ~/.local/share/fonts |
| org.gnome.frogr | yes | none | 4 MB | none | none |
| org.gnome.gThumb | not known | none | 4 MB | whole home (home) | none |
| org.gnome.gedit | not known | none | 46 KB | whole home (host) | none |
| org.gnome.gitg | not known | none | 46 KB | whole home (host) | none |
| org.gnome.gitlab.TitouanReal.Era | not known | none | 47 KB | none | none |
| org.gnome.gitlab.YaLTeR.Identity | not known | none | 4 MB | none | none |
| org.gnome.gitlab.YaLTeR.VideoTrimmer | not known | none | 4 MB | none | none |
| org.gnome.gitlab.bazylevnik0.Convolution | not known | none | 2 MB | none | none |
| org.gnome.gitlab.cheywood.Buffer | not known | none | 2 MB | none | none |
| org.gnome.gitlab.cheywood.Pulp | not known | none | 2 MB | none | none |
| org.gnome.gitlab.dqpb.GMetronome | not known | none | 46 KB | none | none |
| org.gnome.gitlab.ilhooq.Bookup | yes | none | 2 MB | whole home (home) | none |
| org.gnome.gitlab.johannesjh.favagtk | yes | none | 2 MB | whole home (host) | none |
| org.gnome.gitlab.msduman.MeshMC | yes | none | 2 MB | none | none |
| org.gnome.gitlab.powimod.aion-task | yes | none | 41 KB | none | none |
| org.gnome.gitlab.somas.Apostrophe | not known | none | 2 MB | whole home (host) | none |
| org.gnome.gitlab.wwarner.Solitaire | not known | none | 2 MB | none | none |
| org.gnome.glabels-3 | not known | none | 46 KB | whole home (home) | none |
| org.gnome.meld | not known | none | 46 KB | whole home (host) | none |
| org.gnome.moserial | yes | none | 45 KB | none | none |
| org.gnome.seahorse.Application | not known | `~/.gnupg` (1 KB)<br>`~/.ssh` (0 B), empty, made by Flatpak at start | 45 KB | ~/.ssh<br>~/.gnupg | none |
| org.gnu.emacs | not known | `~/.emacs.d` (0 B) | 76 KB | whole home (host) | none |
| org.gnu.liquidwar6 | yes | none | 2 MB | ~/.var/app/org.gnu.liquidwar6/.liquidwar6 (persist) | none |
| org.gnu.pspp | not known | none | 42 KB | whole home (home) | none |
| org.gnucash.GnuCash | not known | none | 77 KB | whole home (host) | none |
| org.gnuhealth.mygnuhealth | yes | none | 2 MB | none | none |
| org.gnumeric.Gnumeric | not known | none | 42 KB | whole home (home) | none |
| org.gnunet.Messenger | yes | none | 3 MB | none | none |
| org.godotengine.Godot | not known | none | 3 MB | whole home (host) | none |
| org.godotengine.Godot3 | not known | none | 2 MB | whole home (host) | none |
| org.godotengine.Godot3Sharp | yes | none | 1 MB | whole home (host) | none |
| org.godotengine.GodotSharp | not known | none | 2 MB | whole home (host) | none |
| org.goldcoinproject.goldcoin-qt | yes | none | 16 MB | none | none |
| org.gottcode.Connectagram | yes | none | 77 KB | none | none |
| org.gottcode.CuteMaze | yes | none | 77 KB | none | none |
| org.gottcode.FocusWriter | not known | none | 352 KB | whole home (home) | none |
| org.gottcode.Gottet | yes | none | 77 KB | none | none |
| org.gottcode.Hexalate | yes | none | 77 KB | none | none |
| org.gottcode.Kapow | yes | none | 77 KB | none | none |
| org.gottcode.NovProg | yes | none | 77 KB | none | none |
| org.gottcode.Peg-E | yes | none | 77 KB | none | none |
| org.gottcode.Simsu | yes | none | 77 KB | none | none |
| org.gottcode.Tanglet | yes | none | 77 KB | none | none |
| org.gottcode.Tetzle | yes | none | 77 KB | none | none |
| org.gpodder.gpodder-adaptive | yes | none | 46 KB | ~/gPodder | ~/gPodder |
| org.gpodder.gpodder | not known | `~/gPodder` (64 KB) | 46 KB | whole home (home) | none |
| org.gpxsee.GPXSee | not known | none | 77 KB | none | none |
| org.gramps_project.Gramps | not known | none | 90 KB | whole home (home) | none |
| org.greenfoot.Greenfoot | yes | `~/.greenfoot` (706 B) | 2 MB | whole home (host) | none |
| org.grisbi.Grisbi | yes | none | 46 KB | whole home (home) | none |
| org.groestlcoin.electrum-grs | yes | none | 483 MB | ~/.var/app/org.groestlcoin.electrum-grs/.electrum-grs (persist) | none |
| org.groestlcoin.groestlcoin-qt | yes | none | 16 MB | none | none |
| org.gtimelog.GTimeLog | yes | none | 46 KB | none | none |
| org.gtkhash.gtkhash | not known | none | 45 KB | none | none |
| org.guerinoni.qTsConverter | yes | none | 2 MB | none | none |
| org.guitarix.Guitarix | not known | none | 55 KB | whole home (home) | none |
| org.gustavoperedo.FontDownloader | not known | none | 2 MB | ~/.local/share/fonts | ~/.local/share/fonts |
| org.gweatherrouting.gweatherrouting | yes | none | 85 KB | none | none |
| org.hdfgroup.HDFCompass | yes | none | 76 KB | none | none |
| org.hdfgroup.HDFView | yes | none | 41 KB | none | none |
| org.hedgewars.Hedgewars | not known | none | 82 KB | ~/.var/app/org.hedgewars.Hedgewars/.hedgewars (persist) | none |
| org.hikounomizu.HikouNoMizu | exited | none | 40 KB | none | none |
| org.hlwd.sonofman | exited | none | 208 MB | none | none |
| org.hnefatafl.hnefatafl_client | yes | none | 2 MB | none | none |
| org.horizon_eda.HorizonEDA | yes | none | 138 KB | whole home (home) | none |
| org.hydrogenmusic.Hydrogen | not known | `~/.hydrogen` (80 KB) | 77 KB | whole home (home) | none |
| org.icculus.tennix | yes | none | 2 MB | none | none |
| org.imitationpickles.barbie | yes | none | 2 MB | none | none |
| org.indii.mendingwall | not known | `~/.config/autostart` (0 B), empty, made by Flatpak at start<br>`~/.config/gtk-3.0` (0 B), empty, made by Flatpak at start<br>`~/.config/gtk-4.0` (0 B), empty, made by Flatpak at start<br>`~/.config/plasma-workspace` (0 B), empty, made by Flatpak at start<br>`~/.config/xsettingsd` (0 B), empty, made by Flatpak at start | 2 MB | ~/.config/gtk-4.0<br>~/.config/plasma-workspace/env<br>~/.config/dconf<br>~/.local/share/applications<br>~/.config/gtk-3.0<br>~/.config/autostart<br>~/.config/xsettingsd | ~/.config/dconf<br>~/.local/share/applications |
| org.inkscape.Inkscape | not known | none | 68 KB | ~/.config/gtk-3.0<br>whole home (host) | ~/.config/gtk-3.0 |
| org.ioquake3.ioquake3 | not known | none | 41 KB | none | none |
| org.jabref.jabref | yes | `~/.java` (5 KB)<br>`~/.openjfx` (2 MB) | 2 MB | whole home (home) | none |
| org.jacktrip.JackTrip | yes | none | 3 MB | none | none |
| org.jamovi.jamovi | not known | `~/.jamovi` (0 B)<br>`~/.pki` (64 KB) | 8 MB | whole home (home) | none |
| org.jaspstats.JASP | not known | `~/.pki` (64 KB)<br>`~/Documents/JASP_Sandbox` (0 B) | 4 MB | whole home (home) | none |
| org.jdownloader.JDownloader | not known | none | 78 MB | none | none |
| org.jeffvli.feishin | not known | none | 4 MB | none | none |
| org.jellyfin.JellyfinDesktop | not known | none | 4 MB | none | none |
| org.jellyfin.JellyfinServer | not known | `~/Jellyfin Server Media` (0 B) | 633 KB | ~/Jellyfin Server Media | none |
| org.jflap.JFLAP | yes | none | 40 KB | none | none |
| org.jitsi.jitsi-meet | not known | none | 4 MB | none | none |
| org.jjazzlab.JJazzLab | yes | none | 44 KB | ~/JJazzLab | ~/JJazzLab |
| org.jousse.vincent.Pomodorolm | not known | none | 2 MB | none | none |
| org.jreleaser.cli | exited | `~/.jreleaser` (2 B) | 40 KB | whole home (host) | none |
| org.karapulse.Karapulse | yes | none | 4 MB | whole home (host) | none |
| org.kartkrew.RingRacers | not known | none | 2 MB | ~/.var/app/org.kartkrew.RingRacers/.ringracers (persist) | none |
| org.kde.CrowTranslate | not known | none | 2 MB | none | none |
| org.kde.SymbolEditor | yes | none | 10 MB | none | none |
| org.kde.akregator | not known | none | 2 MB | none | none |
| org.kde.alligator | yes | none | 2 MB | none | none |
| org.kde.amarok | not known | none | 5 MB | whole home (home) | none |
| org.kde.angelfish | not known | none | 4 MB | ~/.local/share/applications | ~/.local/share/applications |
| org.kde.arianna | not known | none | 2 MB | none | none |
| org.kde.ark | not known | none | 304 KB | whole home (host) | none |
| org.kde.artikulate | yes | none | 2 MB | none | none |
| org.kde.atlantik | not known | none | 77 KB | none | none |
| org.kde.audex | not known | none | 82 KB | none | none |
| org.kde.audiotube | not known | none | 4 MB | none | none |
| org.kde.blinken | not known | none | 2 MB | none | none |
| org.kde.bomber | not known | none | 3 MB | none | none |
| org.kde.bovo | not known | none | 77 KB | none | none |
| org.kde.calindori | not known | none | 3 MB | none | none |
| org.kde.calligra | not known | none | 2 MB | none | none |
| org.kde.cantor | yes | none | 2 MB | none | none |
| org.kde.chessament | yes | none | 2 MB | none | none |
| org.kde.digikam | not known | none | 88 KB | whole home (home) | none |
| org.kde.dolphin | not known | none | 583 KB | whole home (home)<br>~/.var/app | ~/.var/app |
| org.kde.dragonplayer | not known | none | 2 MB | none | none |
| org.kde.drawy | not known | none | 304 KB | none | none |
| org.kde.elisa | not known | none | 2 MB | none | none |
| org.kde.falkon | not known | none | 4 MB | none | none |
| org.kde.filelight | not known | none | 2 MB | none | none |
| org.kde.francis | not known | none | 2 MB | none | none |
| org.kde.gcompris-teachers | yes | none | 4 MB | none | none |
| org.kde.gcompris | not known | none | 5 MB | none | none |
| org.kde.ghostwriter | not known | none | 80 KB | none | none |
| org.kde.glaxnimate | not known | none | 77 KB | whole home (host) | none |
| org.kde.granatier | yes | none | 9 MB | none | none |
| org.kde.gwenview | not known | none | 86 KB | ~/.cache/thumbnails<br>whole home (host)<br>~/.local/share/Trash | ~/.cache/thumbnails<br>~/.local/share/Trash |
| org.kde.hana | yes | none | 2 MB | whole home (home) | none |
| org.kde.haruna | not known | none | 2 MB | whole home (home)<br>~/.local/share/Trash | ~/.local/share/Trash |
| org.kde.iconexplorer | not known | none | 2 MB | none | none |
| org.kde.index | not known | none | 2 MB | whole home (host) | none |
| org.kde.isoimagewriter | not known | none | 303 KB | whole home (host) | none |
| org.kde.itinerary | not known | none | 2 MB | none | none |
| org.kde.juk | yes | none | 2 MB | none | none |
| org.kde.kaffeine | not known | none | 11 MB | whole home (home) | none |
| org.kde.kalgebra | not known | none | 2 MB | none | none |
| org.kde.kalk | not known | none | 2 MB | none | none |
| org.kde.kalm | yes | none | 2 MB | none | none |
| org.kde.kalzium | not known | none | 304 KB | whole home (home) | none |
| org.kde.kamoso | not known | none | 2 MB | none | none |
| org.kde.kanagram | yes | none | 2 MB | none | none |
| org.kde.kapman | not known | none | 77 KB | none | none |
| org.kde.kasts | not known | none | 3 MB | none | none |
| org.kde.kate | not known | none | 87 KB | whole home (host) | none |
| org.kde.katomic | yes | none | 3 MB | none | none |
| org.kde.kbackup | not known | none | 77 KB | whole home (host) | none |
| org.kde.kbibtex | yes | none | 11 MB | none | none |
| org.kde.kblackbox | yes | none | 77 KB | none | none |
| org.kde.kblocks | not known | none | 77 KB | none | none |
| org.kde.kbounce | yes | none | 3 MB | none | none |
| org.kde.kbreakout | not known | none | 2 MB | none | none |
| org.kde.kbruch | not known | none | 77 KB | none | none |
| org.kde.kcachegrind | yes | none | 111 KB | whole home (host) | none |
| org.kde.kcalc | not known | none | 304 KB | none | none |
| org.kde.kcharselect | not known | none | 77 KB | none | none |
| org.kde.kclock | not known | none | 18 MB | none | none |
| org.kde.kcolorchooser | not known | none | 77 KB | none | none |
| org.kde.kdenlive | not known | none | 4 MB | whole home (host) | none |
| org.kde.kdevelop | not known | none | 118 KB | whole home (host) | none |
| org.kde.kdf | not known | none | 303 KB | none | none |
| org.kde.kdiamond | not known | none | 10 MB | none | none |
| org.kde.kdiff3 | not known | none | 81 KB | none | none |
| org.kde.kdominate | yes | none | 77 KB | none | none |
| org.kde.keepsecret | not known | none | 2 MB | none | none |
| org.kde.keysmith | yes | none | 2 MB | none | none |
| org.kde.kfind | not known | none | 303 KB | whole home (host) | none |
| org.kde.kfourinline | yes | none | 77 KB | none | none |
| org.kde.kgeography | not known | none | 77 KB | none | none |
| org.kde.kgeotag | yes | none | 2 MB | none | none |
| org.kde.kget | not known | none | 77 KB | none | none |
| org.kde.kgoldrunner | yes | none | 3 MB | none | none |
| org.kde.kgraphviewer | yes | none | 77 KB | none | none |
| org.kde.khangman | not known | none | 2 MB | none | none |
| org.kde.kid3 | not known | none | 4 MB | none | none |
| org.kde.kig | yes | none | 77 KB | none | none |
| org.kde.kigo | not known | none | 77 KB | none | none |
| org.kde.kile | not known | `~/.lyx` (65 B)<br>`~/.lyxpipe.in` (28 B)<br>`~/.lyxpipe.out` (29 B) | 87 KB | whole home (home) | none |
| org.kde.killbots | yes | none | 3 MB | none | none |
| org.kde.kimagemapeditor | yes | none | 80 KB | none | none |
| org.kde.kiriki | yes | none | 77 KB | none | none |
| org.kde.kiten | not known | none | 83 KB | none | none |
| org.kde.kjournaldbrowser | not known | none | 2 MB | none | none |
| org.kde.kjumpingcube | yes | none | 77 KB | none | none |
| org.kde.kleopatra | not known | `~/.gnupg` (1 KB) | 81 KB | ~/.gnupg | none |
| org.kde.klettres | yes | none | 2 MB | none | none |
| org.kde.klevernotes | yes | none | 2 MB | none | none |
| org.kde.klickety | yes | none | 3 MB | none | none |
| org.kde.klines | yes | none | 3 MB | none | none |
| org.kde.kmahjongg | not known | none | 304 KB | none | none |
| org.kde.kmines | not known | none | 3 MB | none | none |
| org.kde.kmplot | not known | none | 77 KB | none | none |
| org.kde.kmymoney | not known | `~/.aqbanking` (0 B) | 318 KB | whole home (home) | none |
| org.kde.knavalbattle | not known | none | 3 MB | none | none |
| org.kde.knetwalk | yes | none | 2 MB | none | none |
| org.kde.knights | not known | none | 3 MB | none | none |
| org.kde.kodaskanna | yes | none | 77 KB | none | none |
| org.kde.koko | not known | none | 2 MB | whole home (home) | none |
| org.kde.kolf | not known | none | 77 KB | none | none |
| org.kde.kollision | yes | none | 77 KB | none | none |
| org.kde.kolourpaint | not known | none | 305 KB | whole home (home) | none |
| org.kde.kommit | yes | none | 77 KB | whole home (home) | none |
| org.kde.komodo | not known | none | 2 MB | none | none |
| org.kde.kompare | not known | none | 77 KB | none | none |
| org.kde.kongress | yes | none | 2 MB | ~/.var/app/org.kde.kongress/path (persist) | none |
| org.kde.konquest | yes | none | 1 MB | none | none |
| org.kde.konsole | not known | none | 304 KB | none | none |
| org.kde.kontact | not known | `~/.gnupg` (0 B), empty, made by Flatpak at start | 4 MB | ~/.gnupg | none |
| org.kde.kontrast | yes | none | 2 MB | none | none |
| org.kde.konversation | not known | none | 77 KB | none | none |
| org.kde.kpat | not known | none | 304 KB | none | none |
| org.kde.kphotoalbum | not known | none | 81 KB | none | none |
| org.kde.krdc | not known | none | 306 KB | none | none |
| org.kde.krecorder | not known | none | 2 MB | none | none |
| org.kde.krename | not known | none | 10 MB | whole home (host) | none |
| org.kde.kreversi | yes | none | 2 MB | none | none |
| org.kde.krita | not known | none | 84 MB | whole home (host) | none |
| org.kde.kronometer | not known | none | 10 MB | none | none |
| org.kde.kruler | not known | none | 77 KB | none | none |
| org.kde.kshisen | not known | none | 77 KB | none | none |
| org.kde.ksirk | yes | none | 2 MB | none | none |
| org.kde.ksnakeduel | yes | none | 3 MB | none | none |
| org.kde.ksquares | yes | none | 77 KB | none | none |
| org.kde.kst | yes | none | 78 KB | none | none |
| org.kde.kstars | not known | none | 5 MB | ~/.cache/sentry<br>~/.indi | ~/.cache/sentry<br>~/.indi |
| org.kde.ksudoku | not known | none | 1 MB | none | none |
| org.kde.kteatime | yes | none | 77 KB | none | none |
| org.kde.ktimetracker | yes | none | 77 KB | none | none |
| org.kde.ktorrent | not known | none | 84 KB | whole home (host) | none |
| org.kde.ktouch | not known | none | 3 MB | none | none |
| org.kde.ktrip | yes | none | 2 MB | none | none |
| org.kde.ktuberling | not known | none | 2 MB | none | none |
| org.kde.kturtle | not known | none | 77 KB | none | none |
| org.kde.kubrick | yes | none | 2 MB | none | none |
| org.kde.kuiviewer | yes | none | 77 KB | none | none |
| org.kde.kwalletmanager | not known | none | 304 KB | none | none |
| org.kde.kwave | not known | none | 78 KB | none | none |
| org.kde.kweather | not known | none | 2 MB | none | none |
| org.kde.kwi | not known | none | 2 MB | none | none |
| org.kde.kwordquiz | not known | none | 2 MB | none | none |
| org.kde.kwrite | not known | none | 305 KB | whole home (host) | none |
| org.kde.kxstitch | yes | none | 77 KB | none | none |
| org.kde.labplot | not known | none | 85 KB | whole home (home) | none |
| org.kde.lokalize | not known | none | 77 KB | whole home (host) | none |
| org.kde.lskat | yes | none | 3 MB | none | none |
| org.kde.marble | not known | none | 2 MB | none | none |
| org.kde.marknote | not known | none | 2 MB | none | none |
| org.kde.massif-visualizer | yes | none | 83 KB | none | none |
| org.kde.merkuro | not known | `~/.gnupg` (0 B), empty, made by Flatpak at start | 3 MB | ~/.gnupg | none |
| org.kde.minuet | not known | none | 2 MB | none | none |
| org.kde.neochat | not known | none | 2 MB | none | none |
| org.kde.okteta | not known | none | 10 MB | none | none |
| org.kde.okular | not known | none | 79 KB | whole home (host) | none |
| org.kde.okular.kirigami | not known | none | 2 MB | none | none |
| org.kde.optiimage | not known | none | 2 MB | whole home (home) | none |
| org.kde.palapeli | not known | none | 13 MB | none | none |
| org.kde.parley | yes | none | 80 KB | none | none |
| org.kde.peruse | yes | none | 103 MB | none | none |
| org.kde.picmi | yes | none | 77 KB | none | none |
| org.kde.pix | not known | none | 2 MB | whole home (home) | none |
| org.kde.plasmatube | not known | none | 2 MB | none | none |
| org.kde.qmlkonsole | yes | none | 2 MB | none | none |
| org.kde.qrca | not known | none | 2 MB | none | none |
| org.kde.rocs | yes | none | 2 MB | none | none |
| org.kde.ruqola | yes | none | 92 KB | none | none |
| org.kde.skanlite | not known | none | 304 KB | none | none |
| org.kde.skanpage | not known | none | 3 MB | none | none |
| org.kde.skrooge | not known | none | 2 MB | whole home (host) | none |
| org.kde.subtitlecomposer | not known | none | 2 MB | whole home (host) | none |
| org.kde.tellico | not known | none | 2 MB | none | none |
| org.kde.telly-skout | yes | none | 2 MB | none | none |
| org.kde.tokodon | not known | none | 2 MB | none | none |
| org.kde.umbrello | yes | none | 78 KB | none | none |
| org.kde.vvave | yes | none | 2 MB | whole home (home) | none |
| org.kde.yakuake | not known | none | 304 KB | none | none |
| org.keepassxc.KeePassXC | not known | none | 78 KB | whole home (host) | none |
| org.kekikakademi.eFatura | yes | none | 2 MB | none | none |
| org.keyoxide.Keyoxide | yes | none | 4 MB | none | none |
| org.keystore_explorer.KeyStoreExplorer | yes | none | 69 KB | ~/.var/app/org.keystore_explorer.KeyStoreExplorer/.java (persist) | none |
| org.kicad.KiCad | not known | none | 0 B | whole home (home) | none |
| org.kiwix.desktop | not known | none | 1 MB | none | none |
| org.koderoots.chatqt | not known | none | 2 MB | none | none |
| org.koderoots.musik | yes | none | 4 MB | none | none |
| org.kryogenix.hushboard | exited | none | 45 KB | none | none |
| org.ksnip.ksnip | not known | none | 64 KB | whole home (host) | none |
| org.lamport.tla.toolbox | yes | `~/.eclipse` (4 MB)<br>`~/.tlaplus` (42 KB) | 40 KB | whole home (home) | none |
| org.learningequality.Kolibri | not known | none | 2 MB | none | none |
| org.leocad.LeoCAD | not known | none | 3 MB | whole home (home) | none |
| org.librecad.librecad | not known | none | 63 KB | whole home (home) | none |
| org.libreoffice.LibreOffice | not known | none | 474 KB | whole home (host) | none |
| org.librepcb.LibrePCB | not known | none | 80 KB | whole home (home) | none |
| org.libretrainsim.Libre-TrainSim | not known | none | 2 MB | ~/.local/share/godot/app_userdata/libre-trainsim | ~/.local/share/godot/app_userdata/libre-trainsim |
| org.libretro.RetroArch | not known | none | 2 MB | whole home (host) | none |
| org.libsdl.Maelstrom | yes | none | 41 KB | none | none |
| org.libvips.nip4 | yes | `~/.nip4-9.2.3` (0 B) | 2 MB | whole home (host) | none |
| org.libvips.vipsdisp | not known | none | 2 MB | whole home (home) | none |
| org.lightning_matrix.Lightning | not known | none | 4 MB | none | none |
| org.linux_hardware.hw-probe | not known | none | 328 KB | none | none |
| org.linuxshowplayer.LinuxShowPlayer | not known | none | 1 MB | whole home (home) | none |
| org.localsend.localsend_app | not known | none | 2 MB | none | none |
| org.love2d.love2d | not known | none | 2 MB | none | none |
| org.luanti.luanti | not known | none | 2 MB | none | none |
| org.lvnauth.LVNAuth | exited | none | 41 KB | whole home (home) | none |
| org.lyx.LyX | not known | `~/.lyx` (641 KB)<br>`~/.tmplyx` (0 B) | 108 KB | whole home (home)<br>~/.var/app/org.lyx.LyX/.lyx (persist) | none |
| org.mamedev.MAME | not known | none | 2 MB | whole home (home)<br>~/.var/app/org.mamedev.MAME/.mame (persist) | none |
| org.manasource.Mana | yes | none | 2 MB | ~/.var/app/org.manasource.Mana/.config/mana (persist)<br>~/.var/app/org.manasource.Mana/.local/share/mana (persist) | none |
| org.mapeditor.Tiled | not known | none | 77 KB | whole home (host) | none |
| org.mattdm.icebreaker | yes | none | 2 MB | none | none |
| org.mavlink.qgroundcontrol | not known | `~/Documents/QGroundControl` (0 B) | 6 MB | whole home (home) | none |
| org.mediaharbor.MediaHarbor | not known | none | 14 MB | none | none |
| org.megaglest.MegaGlest | exited | none | 42 KB | ~/.var/app/org.megaglest.MegaGlest/.megaglest (persist) | none |
| org.megamek.MegaMek | not known | `~/.java` (20 KB) | 53 KB | whole home (home) | none |
| org.mersenne.mprime | exited | none | 40 KB | none | none |
| org.meshtastic.MeshtasticDesktop | not known | none | 2 MB | none | none |
| org.meshtastic.meshtasticd | not known | none | 85 KB | none | none |
| org.metamuffin.hurrycurry.client | yes | none | 4 MB | none | none |
| org.mfek.MFEKglif | yes | none | 41 KB | whole home (home) | none |
| org.milkytracker.MilkyTracker | yes | `~/BACKUP00.XM` (886 B) | 2 MB | whole home (home) | none |
| org.mintguide.WebAppReader | yes | none | 4 MB | whole home (home) | none |
| org.mitmproxy.mitmproxy | exited | none | 41 KB | none | none |
| org.mixxx.Mixxx | not known | none | 544 KB | ~/.var/app/org.mixxx.Mixxx/.mixxx (persist) | none |
| org.moneymanagerex.MMEX | not known | `~/.mmex` (24 KB) | 45 KB | whole home (home) | none |
| org.mosh.mosh | exited | none | 39 KB | ~/.var/app/org.mosh.mosh/.ssh (persist) | none |
| org.mozilla.firefox | not known | none | 89 MB | ~/.var/app/org.mozilla.firefox/.mozilla (persist) | none |
| org.mozilla.thunderbird | not known | none | 42 KB | ~/.gnupg<br>~/.var/app/org.mozilla.thunderbird/.thunderbird (persist) | ~/.gnupg |
| org.mozilla.thunderbird_esr | not known | none | 15 MB | ~/.gnupg<br>~/.var/app/org.mozilla.thunderbird_esr/.thunderbird (persist) | ~/.gnupg |
| org.mozilla.vpn | not known | none | 3 MB | none | none |
| org.mpz_player.mpz | not known | none | 2 MB | whole home (home) | none |
| org.msweet.htmldoc | yes | none | 40 KB | none | none |
| org.mume.MMapper | yes | none | 2 MB | none | none |
| org.munadi.Munadi | yes | none | 2 MB | none | none |
| org.musacad.MusaCAD | not known | none | 2 MB | none | none |
| org.musescore.MuseScore | not known | `~/Documents/MuseScore4` (0 B) | 2 MB | whole home (home) | none |
| org.musicbrainz.Picard | not known | none | 2 MB | whole home (home) | none |
| org.muttum.muttum | yes | none | 2 MB | none | none |
| org.mypaint.MyPaint | not known | none | 53 KB | whole home (home) | none |
| org.naev.Naev | yes | none | 2 MB | none | none |
| org.neverball.Neverball | not known | none | 42 KB | ~/.var/app/org.neverball.Neverball/.neverball (persist) | none |
| org.nickvision.tagger | not known | none | 2 MB | whole home (home) | none |
| org.nickvision.tubeconverter | not known | none | 2 MB | none | none |
| org.nicotine_plus.Nicotine | not known | none | 2 MB | whole home (home) | none |
| org.nmap.Zenmap | not known | `~/.zenmap` (3 KB) | 45 KB | whole home (home) | none |
| org.nomacs.ImageLounge | not known | none | 306 KB | whole home (home) | none |
| org.nongnu.Xlog | yes | none | 42 KB | ~/.var/app/org.nongnu.Xlog/.xlog (persist) | none |
| org.nongnu.enigma | yes | `~/.enigma` (7 KB) | 2 MB | ~/.enigma | none |
| org.nongnu.gsequencer.gsequencer | yes | none | 4 MB | whole home (host) | none |
| org.nongnu.lingot | not known | none | 41 KB | none | none |
| org.notepadng.Notepadng | not known | none | 77 KB | none | none |
| org.nsnam.NetAnim | yes | none | 76 KB | none | none |
| org.nuicpp.nui_sftp | not known | none | 5 MB | whole home (host) | none |
| org.nuspell.Nuspell | exited | none | 41 KB | none | none |
| org.octave.Octave | not known | none | 116 KB | whole home (host) | none |
| org.okstar.ok-msg | exited | none | 0 B | none | none |
| org.olivevideoeditor.Olive | not known | none | 2 MB | whole home (host) | none |
| org.omegat.OmegaT | yes | none | 65 KB | none | none |
| org.onionshare.OnionShare | not known | `~/OnionShare` (0 B), empty, made by Flatpak at start | 304 KB | ~/OnionShare | none |
| org.onlyoffice.desktopeditors | not known | none | 3 MB | ~/.local/share/gtk-3.0<br>whole home (host) | ~/.local/share/gtk-3.0 |
| org.openandroidinstaller.OpenAndroidInstaller | not known | none | 2 MB | none | none |
| org.openchemistry.Avogadro2 | not known | none | 2 MB | none | none |
| org.openclonk.OpenClonk | exited | none | 65 KB | ~/.var/app/org.openclonk.OpenClonk/.clonk (persist) | none |
| org.opencpn.OpenCPN | not known | none | 115 KB | whole home (home) | none |
| org.openfodder.OpenFodder | exited | none | 40 KB | none | none |
| org.openhantek.OpenHantek6022 | yes | none | 63 KB | none | none |
| org.openjkdf2.OpenJKDF2 | yes | none | 2 MB | none | none |
| org.openkj.OpenKJ | yes | `~/Documents/OpenKJ_Logs` (60 B) | 2 MB | whole home (host) | none |
| org.openmsx.openMSX | not known | `~/.openMSX` (6 KB) | 2 MB | whole home (home) | none |
| org.openmw.OpenMW | not known | none | 306 KB | whole home (host) | none |
| org.openomf.OpenOMF | yes | none | 2 MB | none | none |
| org.openomsi.openOMSI | yes | none | 2 MB | ~/.var/app/org.openomsi.openOMSI/.openomsi (persist) | none |
| org.openrgb.OpenRGB | not known | none | 179 KB | none | none |
| org.openscad.OpenSCAD | not known | none | 65 KB | whole home (home) | none |
| org.openscopeproject.TrguiNG | yes | none | 58 KB | whole home (home) | none |
| org.openshot.OpenShot | not known | `~/.openshot_qt` (44 KB)<br>`~/Videos/.openshot-tmp` (0 B) | 2 MB | whole home (host) | none |
| org.openstreetmap.josm | not known | none | 42 KB | none | none |
| org.opensurge2d.OpenSurge | not known | none | 2 MB | none | none |
| org.openttd.OpenTTD | not known | none | 2 MB | whole home (home) | none |
| org.otfried.Ipe | yes | none | 134 KB | ~/.var/app/org.otfried.Ipe/.ipe (persist) | none |
| org.pairinteraction.Pairinteraction | exited | none | 137 KB | none | none |
| org.paraview.ParaView | not known | none | 2 MB | whole home (home) | none |
| org.pdfstitcher.pdfstitcher | yes | none | 266 KB | none | none |
| org.pegasus_frontend.Pegasus | not known | none | 2 MB | none | none |
| org.pencil2d.Pencil2D | not known | none | 80 KB | whole home (host) | none |
| org.pgadmin.pgadmin4 | not known | none | 21 MB | none | none |
| org.photoqt.PhotoQt | not known | none | 510 KB | whole home (host) | none |
| org.pipewire.Helvum | not known | none | 2 MB | none | none |
| org.pitivi.Pitivi | not known | none | 2 MB | whole home (host) | none |
| org.pjbroad.EternallandsClient | not known | `~/.elc` (2 MB) | 2 MB | ~/.elc | none |
| org.plomgrading.PlomClient | yes | none | 77 KB | none | none |
| org.polymc.PolyMC | not known | none | 79 KB | none | none |
| org.ppsspp.PPSSPP | not known | none | 41 KB | none | none |
| org.praat.Praat | yes | none | 40 KB | whole home (home) | none |
| org.previewqt.PreviewQt | not known | none | 2 MB | whole home (host) | none |
| org.prismlauncher.PrismLauncher | not known | none | 99 KB | none | none |
| org.processing.processingide | not known | `~/.java` (20 KB)<br>`~/sketchbook` (0 B) | 46 KB | whole home (home) | none |
| org.profex_xrd.Profex | yes | none | 77 KB | none | none |
| org.projecttick.MeshMC | yes | none | 11 MB | none | none |
| org.pulseaudio.pavucontrol | not known | none | 2 MB | none | none |
| org.purei.Play | not known | none | 2 MB | none | none |
| org.pvermeer.WebAppHub | not known | none | 2 MB | ~/.var/app<br>~/.local/share/applications | ~/.var/app<br>~/.local/share/applications |
| org.pwmt.zathura | not known | none | 2 MB | none | none |
| org.pwsafe.pwsafe | not known | none | 42 KB | none | none |
| org.pydpainter.PyDPainter | yes | none | 2 MB | none | none |
| org.pymol.PyMOL | yes | none | 2 MB | none | none |
| org.pyzo.pyzo | yes | none | 76 KB | whole home (host) | none |
| org.qbittorrent.qBittorrent | not known | none | 77 KB | whole home (host) | none |
| org.qelectrotech.QElectroTech | not known | none | 108 KB | whole home (host) | none |
| org.qgis.qgis | yes | none | 1 MB | whole home (host) | none |
| org.qownnotes.QOwnNotes | not known | none | 336 KB | whole home (home) | none |
| org.quadrahq.Quadra | not known | none | 3 MB | none | none |
| org.quassel_irc.QuasselClient | yes | none | 4 MB | none | none |
| org.quelea.Quelea | yes | `~/.java` (20 KB)<br>`~/.org.quelea.windows.main.Main` (0 B)<br>`~/.quelea` (80 MB) | 3 MB | whole home (home) | none |
| org.quetoo.Quetoo | not known | none | 2 MB | none | none |
| org.qxmledit.QXmlEdit | yes | none | 124 KB | whole home (home) | none |
| org.raceintospace.Raceintospace | exited | none | 45 KB | ~/.var/app/org.raceintospace.Raceintospace/.raceintospace (persist) | none |
| org.racket_lang.Racket | yes | none | 41 KB | whole home (home) | none |
| org.radare.iaito | yes | none | 83 KB | none | none |
| org.raspberrypi.rpi-imager | not known | none | 2 MB | none | none |
| org.rayforge.rayforge | not known | none | 2 MB | none | none |
| org.recoll.recoll | not known | `~/.recoll` (3 KB) | 3 MB | whole home (home) | none |
| org.regular_dev.biplanes_revival | yes | none | 2 MB | none | none |
| org.remmina.Remmina | not known | `~/.config/autostart` (217 B) | 52 KB | whole home (home) | none |
| org.rncbc.qpwgraph | not known | none | 303 KB | none | none |
| org.rncbc.qsynth | not known | none | 77 KB | whole home (home) | none |
| org.rncbc.qtractor | not known | none | 80 KB | whole home (home) | none |
| org.robocode.Robocode | yes | none | 7 MB | none | none |
| org.rolisteam.rolisteam | yes | none | 2 MB | none | none |
| org.roojs.roobuilder | yes | none | 28 MB | whole home (home) | none |
| org.sabnzbd.sabnzbd | not known | none | 92 KB | ~/.var/app/org.sabnzbd.sabnzbd/.sabnzbd (persist) | none |
| org.sasview.sasview | not known | none | 110 KB | ~/.var/app/org.sasview.sasview/. (persist) | none |
| org.sauerbraten.Sauerbraten | not known | none | 41 KB | ~/.var/app/org.sauerbraten.Sauerbraten/.sauerbraten (persist) | none |
| org.scantailor.ScanTailor | yes | none | 43 KB | whole home (host) | none |
| org.scilab.Scilab | not known | `~/.Scilab` (139 MB) | 2 MB | whole home (home) | none |
| org.scintilla.SciTE | yes | none | 81 KB | whole home (host) | none |
| org.scratchmark.Scratchmark | not known | none | 2 MB | none | none |
| org.scummvm.ScummVM | not known | none | 2 MB | whole home (home) | none |
| org.seekfast.SeekFast | yes | none | 2 MB | none | none |
| org.selfprivacy.selfprivacy | yes | none | 2 MB | none | none |
| org.seul.crimson | yes | none | 2 MB | none | none |
| org.shadered.SHADERed | exited | none | 41 KB | whole home (home) | none |
| org.shotcut.Shotcut | not known | none | 80 KB | whole home (host) | none |
| org.signal.Signal | not known | none | 42 KB | none | none |
| org.sigxcpu.Livi | not known | none | 4 MB | none | none |
| org.sil.dictionary-app-builder | yes | `~/.java` (20 KB)<br>`~/App Builder` (0 B) | 2 MB | whole home (host) | none |
| org.sil.keyboard-app-builder | yes | `~/.java` (20 KB)<br>`~/App Builder` (0 B) | 2 MB | whole home (host) | none |
| org.sil.reading-app-builder | yes | `~/.java` (20 KB)<br>`~/App Builder` (0 B) | 2 MB | whole home (host) | none |
| org.sil.scripture-app-builder | yes | `~/.java` (20 KB)<br>`~/App Builder` (0 B) | 2 MB | whole home (host) | none |
| org.simondalvai.ball2box | yes | none | 2 MB | none | none |
| org.simondalvai.pocket-broomball | yes | none | 2 MB | none | none |
| org.sinzala.silori | yes | none | 3 MB | none | none |
| org.siril.Siril | not known | none | 109 MB | whole home (host) | none |
| org.skaven.ratic | exited | none | 4 MB | none | none |
| org.soapui.SoapUI | yes | none | 42 KB | ~/.var/app/org.soapui.SoapUI/.soapuios (persist) | none |
| org.solarus_games.solarus.Launcher | yes | none | 78 KB | none | none |
| org.sonic3air.Sonic3AIR | not known | none | 41 KB | none | none |
| org.soundconverter.SoundConverter | not known | none | 4 MB | none | none |
| org.speed_dreams.SpeedDreams | not known | none | 387 KB | ~/.var/app/org.speed_dreams.SpeedDreams/.speed-dreams-2 (persist) | none |
| org.speedcrunch.SpeedCrunch | not known | none | 82 KB | none | none |
| org.speedynote.SpeedyNote | not known | none | 77 KB | none | none |
| org.spotube.spotube | not known | none | 2 MB | none | none |
| org.spyder_ide.spyder | not known | `~/.ipython` (28 KB) | 2 MB | whole home (home) | none |
| org.sqlitebrowser.sqlitebrowser | not known | none | 64 KB | whole home (home) | none |
| org.squey.Squey | yes | none | 98 KB | ~/.squey<br>~/.var/app/org.squey.Squey/.squey (persist) | ~/.squey |
| org.squidowl.halloy | not known | none | 2 MB | none | none |
| org.srb2.SRB2 | not known | none | 2 MB | ~/.var/app/org.srb2.SRB2/.srb2 (persist) | none |
| org.srb2.SRB2Kart | not known | none | 2 MB | ~/.var/app/org.srb2.SRB2Kart/.srb2kart (persist) | none |
| org.srb2.SRB2Persona | not known | none | 2 MB | ~/.var/app/org.srb2.SRB2Persona/.srb2 (persist) | none |
| org.standardnotes.standardnotes | not known | none | 4 MB | ~/.var/app/org.standardnotes.standardnotes/Documents (persist)<br>~/.var/app/org.standardnotes.standardnotes/Standard Notes Backups (persist) | none |
| org.stellarium.Stellarium | not known | `~/.stellarium` (6 MB) | 3 MB | whole home (home) | none |
| org.stochas.Stochas | yes | `~/AudioVitamins` (0 B), empty, made by Flatpak at start | 41 KB | ~/AudioVitamins<br>~/.var/app/org.stochas.Stochas/.config (persist) | none |
| org.strawberrymusicplayer.strawberry | not known | none | 4 MB | none | none |
| org.subsurface_divelog.Subsurface | yes | none | 2 MB | ~/.var/app/org.subsurface_divelog.Subsurface/~/.subsurface (persist) | none |
| org.subtitld.Subtitld | not known | none | 304 KB | whole home (home) | none |
| org.sugarlabs.AbacusActivity | yes | none | 45 KB | none | none |
| org.sugarlabs.Calculate | yes | none | 45 KB | none | none |
| org.sugarlabs.CellGame | yes | none | 2 MB | none | none |
| org.sugarlabs.Chart | yes | none | 45 KB | none | none |
| org.sugarlabs.Chess | yes | none | 45 KB | none | none |
| org.sugarlabs.ColorDeducto | yes | none | 45 KB | none | none |
| org.sugarlabs.Dimensions | yes | none | 45 KB | none | none |
| org.sugarlabs.Falabracman | yes | none | 2 MB | none | none |
| org.sugarlabs.Finance | exited | none | 45 KB | none | none |
| org.sugarlabs.FlipSticks | yes | none | 45 KB | none | none |
| org.sugarlabs.FotoToon | yes | none | 3 MB | none | none |
| org.sugarlabs.FractionBounce | yes | none | 3 MB | none | none |
| org.sugarlabs.ImplodeActivity | yes | none | 45 KB | none | none |
| org.sugarlabs.MakeThemFall | yes | none | 45 KB | none | none |
| org.sugarlabs.MathHurdler | exited | none | 45 KB | none | none |
| org.sugarlabs.Maze | yes | none | 45 KB | none | none |
| org.sugarlabs.Measure | yes | none | 3 MB | none | none |
| org.sugarlabs.Memorize | yes | none | 3 MB | none | none |
| org.sugarlabs.MusicBlocks | yes | `~/.pki` (64 KB) | 3 MB | whole home (home) | none |
| org.sugarlabs.MusicKeyboard | not known | none | 3 MB | none | none |
| org.sugarlabs.Paint | not known | none | 3 MB | none | none |
| org.sugarlabs.Physics | yes | none | 2 MB | none | none |
| org.sugarlabs.Pippy | yes | none | 45 KB | none | none |
| org.sugarlabs.Pukllanapac | yes | none | 45 KB | none | none |
| org.sugarlabs.ReadETexts | yes | none | 3 MB | none | none |
| org.sugarlabs.Sliderule | yes | none | 45 KB | none | none |
| org.sugarlabs.SolarSystem | yes | none | 2 MB | none | none |
| org.sugarlabs.Speak | yes | none | 3 MB | none | none |
| org.sugarlabs.StoryActivity | yes | none | 3 MB | none | none |
| org.sugarlabs.SwiftFeet | yes | none | 3 MB | none | none |
| org.sugarlabs.TurtlePondActivity | yes | none | 45 KB | none | none |
| org.sugarlabs.TypingTurtle | yes | none | 45 KB | none | none |
| org.sugarlabs.Words | yes | none | 3 MB | none | none |
| org.supertuxproject.SuperTux | not known | none | 2 MB | none | none |
| org.surge_synth_team.surge-xt | not known | none | 41 KB | ~/.var/app/org.surge_synth_team.surge-xt/.config (persist) | none |
| org.svxlink.Qtel | yes | none | 64 KB | none | none |
| org.swi_prolog.swipl | not known | `~/.config/swi-prolog` (0 B) | 2 MB | whole home (host) | none |
| org.synfig.SynfigStudio | not known | `~/.config/synfig` (27 KB) | 47 KB | whole home (host) | none |
| org.syntalos.syntalos | yes | none | 4 MB | whole home (host) | none |
| org.tabos.bloodpressure | yes | none | 2 MB | none | none |
| org.tabos.maxcontrol | yes | none | 2 MB | none | none |
| org.tabos.roger | not known | none | 3 MB | whole home (host) | none |
| org.tabos.saldo | yes | none | 2 MB | none | none |
| org.tabos.stamp | not known | none | 4 MB | ~/.gnupg<br>~/.pki/nssdb | ~/.gnupg<br>~/.pki/nssdb |
| org.tabos.twofun | yes | none | 2 MB | none | none |
| org.taisei_project.Taisei | not known | none | 10 MB | none | none |
| org.telegram.desktop | not known | none | 17 MB | none | none |
| org.temple.Bible | not known | none | 349 MB | none | none |
| org.tenacityaudio.Tenacity | not known | none | 141 KB | none | none |
| org.texmacs.TeXmacs | yes | none | 3 MB | ~/.var/app/org.texmacs.TeXmacs/.TeXmacs (persist) | none |
| org.texstudio.TeXstudio | not known | none | 304 KB | whole home (host) | none |
| org.thentrythis.Samplebrain | exited | none | 64 KB | none | none |
| org.thonny.Thonny | not known | none | 77 KB | whole home (home) | none |
| org.tibirna.qgit | yes | none | 76 KB | whole home (home) | none |
| org.tigervnc.vncviewer | not known | none | 41 KB | ~/.var/app/org.tigervnc.vncviewer/vnc (persist) | none |
| org.tildearrow.furnace | not known | none | 2 MB | whole home (home) | none |
| org.torproject.torbrowser-launcher | not known | none | 535 MB | none | none |
| org.trelby.Trelby | not known | none | 47 KB | whole home (host) | none |
| org.tribler.Tribler | not known | none | 153 KB | ~/.var/app/org.tribler.Tribler/.Tribler (persist) | none |
| org.triliumnotes.Trilium | not known | none | 6 MB | none | none |
| org.tropy.Tropy | yes | `~/.pki` (64 KB) | 4 MB | whole home (home) | none |
| org.tryton.Tryton-70 | yes | none | 45 KB | none | none |
| org.tryton.Tryton-78 | yes | none | 45 KB | none | none |
| org.tryton.Tryton-80 | yes | none | 45 KB | none | none |
| org.tryton.Tryton-82 | yes | none | 45 KB | none | none |
| org.tug.texworks | yes | none | 209 KB | whole home (host) | none |
| org.turbowarp.TurboWarp | not known | none | 4 MB | none | none |
| org.tuxfamily.StuntRally | not known | none | 2 MB | none | none |
| org.tuxfamily.XMoto | not known | none | 13 MB | none | none |
| org.tuxfamily.hatari | not known | none | 2 MB | none | none |
| org.tuxpaint.Tuxpaint | not known | none | 2 MB | ~/.var/app/org.tuxpaint.Tuxpaint/.tuxpaint (persist) | none |
| org.tvbrowser.TVBrowser | not known | none | 42 KB | ~/.var/app/org.tvbrowser.TVBrowser/.config/tvbrowser (persist) | none |
| org.twinery.Twine | not known | none | 4 MB | none | none |
| org.ultimatepp.TheIDE | yes | none | 51 KB | whole home (host) | none |
| org.unifiedpush.Troubleshooter | yes | none | 2 MB | none | none |
| org.unofficialrevport.REVHubInterface | yes | none | 40 KB | none | none |
| org.upbge.UPBGE | yes | none | 3 MB | whole home (host) | none |
| org.upnproutercontrol.UPnPRouterControl | yes | none | 45 KB | none | none |
| org.upscayl.Upscayl | not known | `~/.pki` (64 KB) | 3 MB | whole home (home) | none |
| org.v1993.NXDumpClient | yes | none | 2 MB | none | none |
| org.vanillaos.ApxGUI | not known | none | 2 MB | none | none |
| org.vassalengine.vassal | not known | `~/.VASSAL` (8 KB)<br>`~/.java` (30 KB) | 41 KB | whole home (home) | none |
| org.verapdf.veraPDF | yes | `~/.java` (19 KB) | 44 KB | whole home (home)<br>~/.var/app/org.verapdf.veraPDF/.java (persist) | none |
| org.vergecurrency.verge-qt | exited | none | 24 MB | none | none |
| org.vertcoin.vertcoin-qt | yes | none | 737 MB | none | none |
| org.videolan.VLC | not known | none | 0 B | whole home (host) | none |
| org.viking.Viking | yes | none | 45 KB | whole home (host) | none |
| org.vim.Vim | not known | none | 76 KB | whole home (host) | none |
| org.vinegarhq.Sober | not known | none | 2 MB | none | none |
| org.vinegarhq.Vinegar | not known | none | 2 MB | none | none |
| org.virt_manager.virt-manager | not known | none | 45 KB | ~/.ssh | ~/.ssh |
| org.virt_manager.virt-viewer | not known | none | 46 KB | none | none |
| org.virtualxt.VirtualXT | exited | none | 10 MB | whole home (home) | none |
| org.waywallen.waywallen | not known | none | 3 MB | ~/snap/steam<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>~/.steam<br>~/.local/share/Steam | ~/snap/steam<br>~/.var/app/com.valvesoftware.Steam/data/Steam<br>~/.steam<br>~/.local/share/Steam |
| org.wesnoth.Wesnoth | not known | none | 3 MB | none | none |
| org.wezfurlong.wezterm | not known | none | 2 MB | ~/.config/wezterm | ~/.config/wezterm |
| org.wfview.wfview | yes | none | 64 KB | none | none |
| org.widelands.Widelands | not known | none | 2 MB | ~/.var/app/org.widelands.Widelands/.widelands (persist) | none |
| org.winehq.Wine | exited | none | 44 KB | none | none |
| org.wireshark.Wireshark | not known | none | 79 KB | none | none |
| org.wxhexeditor.wxHexEditor | not known | `~/.wxHexEditor` (24 B) | 267 KB | whole home (home) | none |
| org.x.Warpinator | not known | `~/Warpinator` (0 B) | 44 KB | whole home (home) | none |
| org.xfce.mousepad | not known | none | 50 KB | whole home (host) | none |
| org.xfce.ristretto | not known | none | 42 KB | whole home (host) | none |
| org.xiphos.Xiphos | not known | none | 54 KB | ~/.var/app/org.xiphos.Xiphos/.xiphos (persist)<br>~/.var/app/org.xiphos.Xiphos/.sword (persist) | none |
| org.xnec2c.Xnec2c | yes | none | 44 KB | ~/.var/app/org.xnec2c.Xnec2c/.xnec2c (persist) | none |
| org.xonotic.Xonotic | not known | none | 2 MB | ~/.var/app/org.xonotic.Xonotic/.xonotic (persist) | none |
| org.yacas.yacas-gui | yes | none | 3 MB | none | none |
| org.yamagi.YamagiQ2 | not known | none | 40 KB | ~/.var/app/org.yamagi.YamagiQ2/.yq2 (persist) | none |
| org.zaproxy.ZAP | not known | `~/.ZAP` (183 MB)<br>`~/.cache/selenium` (0 B)<br>`~/.java` (22 KB) | 106 KB | whole home (host)<br>~/.var/app/org.zaproxy.ZAP/.ZAP (persist) | none |
| org.zdoom.Raze | yes | none | 52 KB | ~/.var/app/org.zdoom.Raze/.config/raze (persist) | none |
| org.zdoom.UZDoom | not known | none | 2 MB | none | none |
| org.zealdocs.Zeal | not known | none | 2 MB | none | none |
| org.zim_wiki.Zim | not known | none | 47 KB | whole home (home) | none |
| org.zotero.Zotero | not known | `~/.mozilla` (0 B)<br>`~/.zotero` (1 MB)<br>`~/Zotero` (39 MB) | 2 MB | whole home (home)<br>~/.var/app/org.zotero.Zotero/Zotero (persist)<br>~/.var/app/org.zotero.Zotero/.zotero (persist) | none |
| org.zulip.Zulip | not known | none | 4 MB | none | none |
| page.codeberg.DrRac27.Karoto | yes | none | 76 KB | none | none |
| page.codeberg.Imaginer.Imaginer | not known | none | 2 MB | none | none |
| page.codeberg.JakobDev.CCLite | yes | none | 2 MB | none | none |
| page.codeberg.JakobDev.jdAnimatedImageEditor | yes | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdAppStreamEdit | yes | none | 78 KB | none | none |
| page.codeberg.JakobDev.jdDBusDebugger | yes | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdDesktopEntryEdit | yes | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdDiff | yes | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdEolConverter | yes | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdFlatpakSnapshot | yes | none | 77 KB | ~/.var/app | ~/.var/app |
| page.codeberg.JakobDev.jdMacroPlayer | yes | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdMinecraftLauncher | not known | `~/.minecraft` (0 B), empty, made by Flatpak at start | 81 KB | ~/.minecraft<br>~/.local/share/applications | ~/.local/share/applications |
| page.codeberg.JakobDev.jdMrpackInstaller | yes | `~/.minecraft` (0 B), empty, made by Flatpak at start | 77 KB | ~/.minecraft | none |
| page.codeberg.JakobDev.jdNBTExplorer | not known | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdPermissionStoreEdit | yes | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdPixelUpscaler | yes | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdProcessFileWatcher | yes | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdReplace | yes | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdSimpleAutostart | yes | `~/.config/autostart` (0 B), empty, made by Flatpak at start | 77 KB | ~/.config/autostart | none |
| page.codeberg.JakobDev.jdSystemMonitor | not known | none | 77 KB | none | none |
| page.codeberg.JakobDev.jdTextEdit | yes | none | 110 KB | whole home (host) | none |
| page.codeberg.M23Snezhok.Vinyl | not known | none | 4 MB | none | none |
| page.codeberg.bjawebos.Filmbook | yes | none | 2 MB | none | none |
| page.codeberg.censor.Censor | not known | none | 2 MB | none | none |
| page.codeberg.cozyowl.OpaqueFiles | yes | `~/.java` (19 KB) | 40 KB | whole home (host) | none |
| page.codeberg.dnkl.foot | not known | none | 41 KB | none | none |
| page.codeberg.dudenix.escritoire | yes | none | 2 MB | none | none |
| page.codeberg.elly_code.cherrypick | not known | none | 2 MB | none | none |
| page.codeberg.elly_code.inscriptions | not known | none | 2 MB | none | none |
| page.codeberg.elly_code.jorts | not known | none | 46 KB | none | none |
| page.codeberg.elly_code.reminduck | yes | none | 2 MB | none | none |
| page.codeberg.elth0r0.iqpuzzle | yes | none | 77 KB | none | none |
| page.codeberg.foolish.Flipbook | yes | none | 2 MB | none | none |
| page.codeberg.friedrich.DND-Dice-Roller | yes | none | 2 MB | none | none |
| page.codeberg.grinka.Transition | not known | none | 4 MB | none | none |
| page.codeberg.gwync.glerm | exited | none | 40 KB | none | none |
| page.codeberg.ilijaculap.snux | yes | none | 3 MB | none | none |
| page.codeberg.impromptux.ytdl-gui | not known | none | 303 KB | none | none |
| page.codeberg.jaerrib.RNGremlin | yes | none | 3 MB | none | none |
| page.codeberg.jaerrib.attack-vector-alpha | yes | none | 2 MB | none | none |
| page.codeberg.jaerrib.wightwatch_keep | yes | none | 3 MB | none | none |
| page.codeberg.lazyt.ubpm | yes | none | 929 KB | whole home (home) | none |
| page.codeberg.libre_menu_editor.LibreMenuEditor | not known | none | 2 MB | ~/.local/share/applications | ~/.local/share/applications |
| page.codeberg.lk108.deltatouch | yes | none | 4 MB | none | none |
| page.codeberg.lo_vely.Nucleus | not known | none | 2 MB | none | none |
| page.codeberg.maerchenfeeimgarten.AntiBillard | yes | none | 3 MB | none | none |
| page.codeberg.maerchenfeeimgarten.Pfeilspiel | yes | none | 40 KB | none | none |
| page.codeberg.maerchenfeeimgarten.doors_app | yes | none | 2 MB | none | none |
| page.codeberg.n_malo.Luppolo | yes | none | 2 MB | none | none |
| page.codeberg.ostfriese4.Untis | yes | none | 2 MB | none | none |
| page.codeberg.outfly.outfly | yes | none | 2 MB | none | none |
| page.codeberg.papojari.Find_Billy | yes | none | 2 MB | none | none |
| page.codeberg.petsoi.coronet | yes | none | 2 MB | none | none |
| page.codeberg.petsoi.griddle | yes | none | 2 MB | none | none |
| page.codeberg.petsoi.pully | yes | none | 2 MB | none | none |
| page.codeberg.petsoi.scribble | not known | `~/Scribble Documents` (0 B), empty, made by Flatpak at start | 2 MB | ~/Scribble Documents | none |
| page.codeberg.petsoi.words | yes | none | 2 MB | none | none |
| page.codeberg.sesivany.Meshy | not known | none | 2 MB | none | none |
| page.codeberg.snensmens.Chapterize | not known | none | 2 MB | none | none |
| page.codeberg.tahoso.azul-box | not known | none | 2 MB | none | none |
| page.codeberg.terratactician_expandoria.game | yes | none | 2 MB | none | none |
| page.codeberg.tpikonen.geobug | yes | none | 2 MB | none | none |
| page.codeberg.tpikonen.satellite | yes | none | 2 MB | none | none |
| page.codeberg.vendillah.GamepadMirror | not known | none | 2 MB | none | none |
| page.codeberg.yeldham.Librerama | yes | none | 3 MB | none | none |
| page.kramo.Cartridges | not known | none | 2 MB | whole home (host) | none |
| page.kramo.Sly | not known | none | 2 MB | none | none |
| page.tesk.Refine | not known | none | 2 MB | ~/.config/dconf | ~/.config/dconf |
| page.wisha.platen | yes | `~/.cache/platen-paste-files` (0 B), empty, made by Flatpak at start | 2 MB | ~/.cache/platen-paste-files | none |
| pl.fuzjajadrowa.pulsar | yes | none | 2 MB | none | none |
| pl.ksefinvoice.KsefInvoice | yes | none | 41 KB | none | none |
| pl.nieto.fityk | yes | none | 42 KB | none | none |
| pl.suve.colorful | yes | none | 2 MB | none | none |
| place.derpy.ketchup | yes | none | 2 MB | none | none |
| pm.mirko.Atoms | yes | none | 2 MB | none | none |
| pro.saladin.Eeman | yes | none | 2 MB | none | none |
| pw.mmk.OpenFreebuds | yes | none | 80 KB | none | none |
| radio.k0swe.Kel_Agent | yes | none | 41 KB | none | none |
| re.fossplant.hammerfest | yes | none | 2 MB | none | none |
| re.fossplant.pbtk | not known | none | 2 MB | none | none |
| re.fossplant.songrec | not known | none | 2 MB | none | none |
| re.fossplant.vmlinux-to-elf | not known | none | 2 MB | none | none |
| re.rizin.cutter | not known | none | 86 KB | none | none |
| re.sonny.Commit | not known | none | 2 MB | whole home (host) | none |
| re.sonny.Eloquent | not known | none | 2 MB | none | none |
| re.sonny.Junction | not known | none | 2 MB | none | none |
| re.sonny.OhMySVG | yes | none | 2 MB | none | none |
| re.sonny.Playhouse | not known | none | 3 MB | none | none |
| re.sonny.Retro | not known | none | 2 MB | none | none |
| re.sonny.Tangram | not known | none | 2 MB | none | none |
| re.sonny.Workbench | not known | none | 2 MB | none | none |
| rest.insomnia.Insomnia | not known | none | 4 MB | none | none |
| ro.fxdata.taskmonitor.viewer | yes | none | 2 MB | none | none |
| ro.go.hmlendea.DL-Desktop | not known | none | 4 MB | none | none |
| ro.go.hmlendea.SokoGrump | yes | none | 2 MB | none | none |
| ro.hume.cosmin.ShoppingList | yes | none | 2 MB | none | none |
| rocks.koreader.KOReader | not known | none | 2 MB | whole home (host) | none |
| rocks.noise.qspeakers | yes | none | 191 KB | none | none |
| rocks.poopjournal.librelinkupdesktop | yes | none | 4 MB | none | none |
| rocks.shy.VacuumTube | not known | none | 4 MB | none | none |
| rocks.syng.Syng | yes | none | 621 KB | none | none |
| rs.ilijaruzic.loopa | not known | none | 2 MB | none | none |
| rs.ruffle.Ruffle | not known | none | 2 MB | whole home (home) | none |
| ru.linux_gaming.PortProton | not known | `~/Desktop/PortProton.desktop` (481 B)<br>`~/PortProton` (0 B) | 635 MB | whole home (host) | none |
| ru.max.MAX | not known | none | 45 KB | none | none |
| ru.proninyaroslav.libretrack | exited | none | 2 MB | ~/.var/app/ru.proninyaroslav.libretrack/.dart_tool (persist) | none |
| ru.sview.sView | yes | none | 2 MB | none | none |
| ru.toxblh.KeeneticManager | yes | none | 2 MB | none | none |
| ru.yandex.Browser | not known | none | 12 MB | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons<br>~/.var/app/ru.yandex.Browser/.pki (persist) | ~/.config/kioslaverc<br>~/.local/share/applications<br>~/.local/share/icons |
| run.chameleon.chameleonultragui | yes | none | 2 MB | none | none |
| sa.sy.bluerecorder | not known | none | 0 B | whole home (home) | none |
| se.cendio.tlclient | yes | `~/.thinlinc` (373 B) | 41 KB | whole home (host)<br>~/.var/app/se.cendio.tlclient/.thinlinc (persist) | none |
| se.manyver.Manyverse | yes | none | 3 MB | none | none |
| se.sjoerd.GIScan | yes | none | 111 KB | whole home (home) | none |
| se.sjoerd.Graphs | not known | none | 0 B | none | none |
| se.sjoerd.lockpicker | not known | none | 2 MB | none | none |
| se.trixon.Mapollage | yes | `~/.java` (19 KB) | 12 MB | whole home (home) | none |
| sh.cider.Cider | not known | none | 57 MB | none | none |
| sh.fhs.ksre | yes | none | 1 GB | ~/.var/app/sh.fhs.ksre/mods (persist)<br>~/.var/app/sh.fhs.ksre/.renpy (persist) | none |
| sh.ppy.osu | not known | none | 49 MB | none | none |
| sh.tat.bpmdetect | yes | none | 76 KB | none | none |
| site.someones.Lonewolf | yes | none | 2 MB | whole home (home) | none |
| sm.puri.Chatty | not known | `~/.purple` (93 KB) | 2 MB | ~/.purple | none |
| so.libdb.dissent | not known | none | 2 MB | none | none |
| so.onekey.Wallet | yes | none | 4 MB | none | none |
| software.haven.HavenDesktop | yes | none | 4 MB | none | none |
| space.bigrat.mocktail | not known | none | 3 GB | none | none |
| space.f1nn.chorus | not known | none | 2 MB | none | none |
| space.fips.Fips | yes | none | 76 KB | none | none |
| space.gaiasky.GaiaSky | not known | none | 2 MB | none | none |
| space.nouspiro.tenmon | yes | none | 5 MB | whole home (host) | none |
| space.oolite.Oolite | not known | none | 2 MB | none | none |
| space.rirusha.Cassette | not known | none | 4 MB | none | none |
| space.x1z53.iris | yes | none | 2 MB | none | none |
| studio.assetmanager.ams | yes | `~/Unreal Vault` (0 B) | 4 MB | whole home (host) | none |
| studio.eufonia.EufoniaClient | yes | none | 2 MB | none | none |
| studio.kx.carla | not known | none | 64 KB | whole home (home) | none |
| studio.okcode.open_alert_viewer | yes | none | 4 MB | none | none |
| studio.planetpeanut.Bobby | not known | none | 2 MB | none | none |
| systems.tranquil.Map | yes | none | 2 MB | none | none |
| tech.digiroad.Convertidor | not known | none | 2 MB | none | none |
| tech.digiroad.ImageFlow | not known | none | 2 MB | none | none |
| tech.dongdongbh.mindwtr | not known | none | 3 MB | none | none |
| tech.emendir.QR-ScanGen | not known | none | 2 MB | none | none |
| tech.feliciano.pocket-casts | not known | none | 42 KB | none | none |
| tech.keyforge.keyforge_master | yes | none | 4 MB | none | none |
| tf.harmony.UnCSO2 | yes | none | 76 KB | none | none |
| to.bnt.sendworm | yes | none | 2 MB | none | none |
| top.akizip.akizip | not known | none | 2 MB | none | none |
| tr.com.ikooskar.ikoOSKAR | yes | none | 76 KB | none | none |
| tr.gov.adalet.eimza-tray | yes | none | 234 KB | ~/.var/app/tr.gov.adalet.eimza-tray/.sertifikadeposu (persist)<br>~/.var/app/tr.gov.adalet.eimza-tray/.java (persist) | none |
| tr.gov.uyap.Editor | yes | none | 61 KB | ~/.var/app/tr.gov.uyap.Editor/. (persist) | none |
| tr.org.pardus.pen | yes | none | 77 KB | none | none |
| tv.kodi.Kodi | not known | none | 9 MB | none | none |
| tv.plex.PlexDesktop | not known | none | 4 MB | none | none |
| tv.plex.PlexHTPC | not known | none | 2 MB | none | none |
| tw.ddnet.ddnet | not known | none | 2 MB | ~/.var/app/tw.ddnet.ddnet/.teeworlds (persist) | none |
| ua.org.brezblock.q4wine | not known | none | 160 KB | ~/.var/app/ua.org.brezblock.q4wine/.wine (persist) | none |
| uk.co._69_studios.kublit | yes | none | 2 MB | none | none |
| uk.co.cappsy.Tesseract | yes | none | 2 MB | ~/.config/cosmic | ~/.config/cosmic |
| uk.co.easysmartapps.WeatherWidget | not known | none | 46 KB | none | none |
| uk.co.electronstudio.ComicReaderUltimate | yes | none | 2 MB | ~/.var/app/uk.co.electronstudio.ComicReaderUltimate/.prefs (persist) | none |
| uk.co.mangobrain.Infector | yes | none | 42 KB | none | none |
| uk.co.parallelrealities.games.edgar | exited | none | 42 KB | none | none |
| uk.co.piggz.amazfish | yes | none | 2 MB | none | none |
| uk.co.powdertoy.tpt | not known | none | 2 MB | none | none |
| uk.co.studiopond.spiderbro | yes | none | 72 MB | none | none |
| uk.co.studiopond.spiderbro2 | yes | none | 443 MB | none | none |
| uk.me.doof.Lander | exited | none | 42 KB | none | none |
| uk.org.greenend.chiark.sgtatham.putty | not known | none | 41 KB | ~/.var/app/uk.org.greenend.chiark.sgtatham.putty/.putty (persist) | none |
| uk.org.greenend.chiark.sgtatham.puzzles | yes | none | 39 KB | none | none |
| uk.org.zint.zint-qt | yes | none | 77 KB | none | none |
| uno.platform.uno-calculator | not known | none | 2 MB | none | none |
| us.acei.AbsoluteInfinity | yes | none | 2 MB | none | none |
| us.ihmc.cmap.CmapTools | yes | none | 51 KB | ~/.var/app/us.ihmc.cmap.CmapTools/.cmaptools (persist) | none |
| us.materialio.Materialious | not known | none | 4 MB | none | none |
| us.pixls.art.ART | not known | none | 91 KB | whole home (home) | none |
| us.zoom.Zoom | not known | none | 14 MB | ~/.var/app/us.zoom.Zoom/.zoom (persist) | none |
| vc.dion.Dion | yes | none | 2 MB | none | none |
| vet.rsc.OpenRSC.Launcher | yes | none | 42 KB | none | none |
| vn.hoabinh.quan.CoBang | not known | none | 4 MB | none | none |
| vn.suika3.engine | exited | none | 40 KB | none | none |
| website.i2pd.i2pd | not known | none | 76 KB | none | none |
| work.openpaper.Paperwork | not known | none | 628 KB | whole home (host)<br>~/.var/app/work.openpaper.Paperwork/.python-eggs (persist) | none |
| work.worklog.worklog | yes | none | 12 MB | none | none |
| xyz.aguno.CubeTimer | yes | none | 2 MB | none | none |
| xyz.ketok.Speedtest | not known | none | 2 MB | none | none |
| xyz.mx_moment.moment | yes | none | 3 MB | none | none |
| xyz.nokarin.FrameExtractor | yes | none | 2 MB | none | none |
| xyz.nokarin.aqloss | yes | none | 2 MB | none | none |
| xyz.parlatype.Parlatype | yes | none | 4 MB | none | none |
| xyz.rescribe.rescribe | not known | none | 2 MB | whole home (home) | none |
| xyz.riothedev.emojify | not known | none | 2 MB | none | none |
| xyz.rust4diva.Rust4Diva | yes | none | 73 KB | whole home (host) | none |
| xyz.safeworlds.hiit | not known | none | 2 MB | none | none |
| xyz.safeworlds.midiconn | yes | none | 2 MB | none | none |
| xyz.slothlife.Diveboard | yes | none | 13 MB | none | none |
| xyz.slothlife.Jogger | yes | none | 2 MB | none | none |
| xyz.splashmapper.Splash | yes | none | 2 MB | whole home (host) | none |
| xyz.stuerz.BilligSweeper | yes | none | 2 MB | none | none |
| xyz.tytanium.DoorKnocker | exited | none | 2 MB | none | none |
| xyz.woxel.Woxel | yes | none | 2 MB | whole home (home) | none |
| xyz.xclicker.xclicker | not known | none | 40 KB | none | none |
| xyz.z3ntu.razergenie | not known | none | 304 KB | none | none |
| zone.dos.Browser | not known | none | 4 MB | none | none |
