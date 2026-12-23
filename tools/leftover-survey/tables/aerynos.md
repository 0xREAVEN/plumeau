# Raw results: AerynOS packages, `survey_small_distros.py aerynos report`

Generated from the JSON results in
`data/raw-results-small-distros-2026-12-23.tar.gz`; see FINDINGS-small-distros.md
for the method, the limits and what it means.

| Package | Ran | Left in the home after uninstall (observed) | Also written, shared with other apps | Left in the system |
|---|---|---|---|---|
| aerynos-gaming | stopped (error 127) | none | none | `/etc/systemd/system/default.target.wants` |
| akonadi-import-wizard | yes | `~/.config/akonadi` (541 B)<br>`~/.config/akonadi_indexing_agentrc` (91 B)<br>`~/.config/emaildefaults` (107 B)<br>`~/.config/emailidentities` (244 B)<br>`~/.local/share/akonadi` (762 KB) | none | none |
| akonadiconsole | yes | `~/.config/akonadi` (541 B)<br>`~/.config/akonadi_indexing_agentrc` (91 B)<br>`~/.local/share/akonadi` (751 KB)<br>`~/.local/share/phishingurl` (0 B) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/gravatar` (0 B) | none |
| akregator | yes | `~/.cache/akregator` (16 KB)<br>`~/.config/akregatorrc` (709 B)<br>`~/.local/share/akregator` (4 KB)<br>`~/.local/share/phishingurl` (0 B)<br>`~/.local/state/UserFeedback.org.kde.akregator` (496 B)<br>`~/.local/state/akregatorstaterc` (237 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| alacritty | yes | none | `~/.cache/mesa_shader_cache` (2 MB) | none |
| alligator | stopped (error 255) | none | `~/.cache/KDE` (0 B)<br>`~/.local/share/KDE` (28 KB) | none |
| amberol | yes | none | `~/.cache/gstreamer-1.0` (1000 KB)<br>`~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (236 B) | none |
| amdgpu_top | stopped (error 101) | none | none | none |
| ark | yes | none | none | none |
| asusd | stopped (error 1) | none | none | none |
| baobab | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| bazaar | yes | `~/.cache/io.github.kolunmi.Bazaar` (10 B) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| bitwarden | yes | `~/.cache/com.bitwarden.desktop` (0 B)<br>`~/.config/Bitwarden` (4 MB) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/autostart` (160 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| bluejay | yes | `~/.cache/EbonJaeger` (403 KB)<br>`~/.local/state/bluejaystaterc` (63 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| bottom | yes | `~/.config/bottom` (16 KB) | none | none |
| btop | yes | `~/.config/btop` (0 B)<br>`~/.local/state/btop.log` (6 KB) | none | none |
| budgie-control-center | yes | none | `~/.cache/glycin` (0 B)<br>`~/.config/dconf` (255 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | `/var/lib/fprint` |
| budgie-desktop | exited | none | none | `/etc/ssh`<br>`/var/lib/colord` |
| cardwire | yes | none | `~/.cache/mesa_shader_cache` (2 MB) | `/etc/systemd/system/multi-user.target.wants/cardwired.service` |
| celluloid | yes | `~/.config/celluloid` (0 B) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (336 B) | none |
| cinny-desktop | yes | `~/.local/share/in.cinny.app` (136 KB) | `~/.cache/glycin` (0 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| cmake-gui | yes | `~/.config/Kitware` (66 B) | none | none |
| cosmic-edit | yes | none | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/cosmic` (0 B)<br>`~/.local/state/cosmic` (0 B) | none |
| cosmic-ext-calculator | yes | none | `~/.config/cosmic` (0 B) | none |
| cosmic-ext-calendar | yes | `~/.local/share/calendar` (318 B) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/cosmic` (0 B) | none |
| cosmic-files | yes | none | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.cache/thumbnails` (0 B)<br>`~/.config/cosmic` (0 B)<br>`~/.local/state/cosmic` (0 B) | none |
| cosmic-monitor | yes | none | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/cosmic` (0 B) | none |
| cosmic-player | yes | none | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/cosmic` (0 B)<br>`~/.local/state/cosmic` (0 B) | none |
| cosmic-screenshot | stopped (error 134) | none | none | none |
| cosmic-settings | yes | none | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/cosmic` (6 B)<br>`~/.local/state/cosmic` (9 B) | none |
| cosmic-store | yes | `~/.cache/cosmic-store` (20 B) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/cosmic` (0 B) | none |
| cosmic-term | yes | none | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/cosmic` (0 B) | none |
| cosmic-viewer | yes | none | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/cosmic` (0 B) | none |
| cups | stopped (error 127) | none | none | `/etc/cups`<br>`/etc/systemd/system/sockets.target.wants/cups.socket`<br>`/var/cache/cups`<br>`/var/lib/colord`<br>`/var/spool/cups` |
| dconf-editor | yes | none | `~/.cache/glycin` (0 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| decibels | yes | none | `~/.cache/gstreamer-1.0` (1000 KB)<br>`~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| discord | yes | `~/.config/discord` (12 KB) | none | none |
| discover | yes | `~/.cache/discover` (1 MB)<br>`~/.local/state/UserFeedback.org.kde.discover` (39 B)<br>`~/.local/state/discoverstaterc` (86 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| dolphin | yes | `~/.config/dolphinrc` (113 B)<br>`~/.local/share/dolphin` (0 B)<br>`~/.local/state/UserFeedback.org.kde.dolphin` (39 B)<br>`~/.local/state/dolphinstaterc` (532 B) | `~/.cache/ksycoca6_en-POSIX_E01BRl8kfwF1W1THfJU1yqCIokc=` (263 KB)<br>`~/.local/share/Trash` (0 B)<br>`~/.local/share/baloo` (0 B)<br>`~/.local/share/user-places.xbel` (4 KB)<br>`~/.local/share/user-places.xbel.bak` (4 KB)<br>`~/.local/share/user-places.xbel.tbcache` (0 B) | none |
| dragon | yes | `~/.cache/dragonplayer` (235 KB)<br>`~/.local/state/dragonplayerstaterc` (69 B) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/kde.org` (22 B) | none |
| drkonqi | yes | `~/.cache/drkonqi` (313 KB)<br>`~/.local/state/drkonqistaterc` (69 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| dux-calendar | yes | `~/.cache/dank-calendar` (0 B)<br>`~/.cache/dankcal` (0 B)<br>`~/.config/dankcal` (0 B)<br>`~/.local/share/dankcal` (136 KB)<br>`~/.local/state/dankcal` (0 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| dux-edit | yes | `~/.cache/dux` (0 B)<br>`~/.cache/quickshell` (0 B)<br>`~/.config/dux` (0 B)<br>`~/.local/state/dux` (349 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| dux-files | yes | `~/.cache/dfiles` (0 B)<br>`~/.cache/quickshell` (0 B)<br>`~/.config/dfiles` (0 B)<br>`~/.local/state/dfiles` (305 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| easyeffects | stopped (error 134) | `~/.config/easyeffects` (0 B) | none | none |
| elisa | yes | `~/.cache/elisa` (413 KB)<br>`~/.config/elisarc` (44 B)<br>`~/.local/share/elisa` (168 KB)<br>`~/.local/state/elisastaterc` (69 B) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/kde.org` (289 B) | none |
| emacs | yes | none | `~/.cache/glycin` (0 B)<br>`~/.emacs.d` (0 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| enter-tex | yes | `~/.config/enter-tex` (0 B)<br>`~/.local/share/enter-tex` (0 B) | `~/.cache/glycin` (0 B)<br>`~/.config/dconf` (416 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| envision | yes | `~/.cache/envision` (1010 B)<br>`~/.local/share/envision` (0 B) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| evince | yes | none | `~/.cache/glycin` (0 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| evolution | yes | `~/.cache/evolution` (0 B)<br>`~/.cache/org.gnome.Evolution` (8 B)<br>`~/.config/evolution` (50 KB)<br>`~/.local/share/evolution` (267 KB)<br>`~/.local/share/org.gnome.Evolution` (12 KB) | `~/.cache/glycin` (0 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (1 KB)<br>`~/.config/gtk-3.0` (0 B)<br>`~/.local/share/gvfs-metadata` (64 KB)<br>`~/.local/share/pki` (57 KB)<br>`~/.local/share/recently-used.xbel` (218 B) | none |
| falkon | yes | `~/.cache/falkon` (16 KB)<br>`~/.config/falkon` (2 MB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| faugus-launcher | yes | `~/.config/faugus-launcher` (3 KB)<br>`~/.local/share/Steam` (0 B)<br>`~/.local/share/faugus-launcher` (0 B)<br>`~/.local/state/faugus-launcher` (2 B) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| fcitx5-configtool | yes | none | none | none |
| fcitx5 | yes | none | none | none |
| file-roller | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (275 B) | none |
| filelight | yes | `~/.local/state/filelightstaterc` (69 B) | `~/.cache/KDE` (355 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| firefox | yes | `~/.cache/mozilla` (20 MB)<br>`~/.config/mozilla` (20 MB)<br>`~/.mozilla` (0 B) | `~/.cache/fontconfig` (3 KB)<br>`~/.cache/glycin` (0 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| firewalld-config | yes | none | `~/.cache/glycin` (0 B)<br>`~/.config/dconf` (307 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | `/etc/firewalld`<br>`/etc/systemd/system/dbus-org.fedoraproject.FirewallD1.service`<br>`/etc/systemd/system/multi-user.target.wants/firewalld.service` |
| focuswriter | yes | `~/.config/GottCode` (77 B)<br>`~/.local/share/GottCode` (270 KB) | none | none |
| foot | yes | none | none | none |
| francis | yes | `~/.local/state/francisstaterc` (69 B) | `~/.cache/KDE` (215 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| fresh | yes | `~/.cache/fresh` (7 MB)<br>`~/.config/fresh` (417 KB)<br>`~/.local/share/fresh` (80 B)<br>`~/.local/state/fresh` (218 KB) | none | none |
| gammastep-indicator | yes | none | `~/.config/autostart` (651 B) | none |
| ghostty | yes | `~/.config/ghostty` (2 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| ghostwriter | yes | `~/.cache/ghostwriter` (16 KB)<br>`~/.local/share/ghostwriter` (0 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| gitte | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (320 B) | none |
| gnome-calculator | yes | `~/.cache/gnome-calculator` (0 B) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| gnome-calendar | yes | `~/.cache/evolution` (0 B)<br>`~/.config/evolution` (9 KB)<br>`~/.local/share/evolution` (92 KB) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (236 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| gnome-characters | stopped (error 127) | none | none | none |
| gnome-clocks | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| gnome-console | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| gnome-contacts | yes | `~/.cache/evolution` (0 B)<br>`~/.cache/folks` (0 B)<br>`~/.config/evolution` (3 KB)<br>`~/.local/share/evolution` (92 KB)<br>`~/.local/share/folks` (0 B) | `~/.cache/gstreamer-1.0` (203 KB)<br>`~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| gnome-control-center | stopped (error 1) | none | none | `/etc/gnome-remote-desktop`<br>`/etc/systemd/user/dbus-org.bluez.obex.service`<br>`/var/lib/colord`<br>`/var/lib/gnome-remote-desktop` |
| gnome-disk-utility | stopped (error 134) | none | none | none |
| gnome-font-viewer | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| gnome-online-accounts-gtk | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| gnome-software | yes | `~/.cache/gnome-software` (235 KB)<br>`~/.local/state/gnome-software` (52 B) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (232 B) | none |
| gnome-system-monitor | yes | none | `~/.cache/glycin` (0 B)<br>`~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (455 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| gnome-text-editor | yes | `~/.local/share/org.gnome.TextEditor` (386 B) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| gnome-tweaks | stopped (error 1) | none | `~/.config/gtk-3.0` (0 B)<br>`~/.config/gtk-4.0` (0 B) | none |
| gnome-weather | stopped (error 1) | none | none | none |
| godot | yes | `~/.cache/godot` (0 B)<br>`~/.config/godot` (0 B)<br>`~/.local/share/godot` (1 MB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| gparted | stopped (error 127) | none | none | `/etc/systemd/system/timers.target.wants/xfs_scrub_all.timer` |
| gram | yes | `~/.cache/gram` (0 B)<br>`~/.config/gram` (0 B)<br>`~/.local/share/gram` (320 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| gtk-4-demos | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| gvim | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.viminfo` (532 B) | none |
| gwenview | yes | `~/.config/gwenviewrc` (30 B)<br>`~/.local/state/gwenviewstaterc` (237 B) | `~/.cache/thumbnails` (0 B)<br>`~/.local/share/baloo` (0 B)<br>`~/.local/share/user-places.xbel` (4 KB)<br>`~/.local/share/user-places.xbel.bak` (4 KB)<br>`~/.local/share/user-places.xbel.tbcache` (0 B) | none |
| halloy | yes | `~/.config/halloy` (213 B)<br>`~/.local/share/halloy` (71 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| haruna | yes | `~/.local/share/haruna` (44 KB) | `~/.cache/KDE` (350 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| heaptrack | yes | none | none | none |
| helix | yes | `~/.cache/helix` (0 B)<br>`~/.config/helix` (0 B) | none | none |
| heroic-games-launcher | yes | `~/.cache/heroic_gogdl` (123 KB)<br>`~/.cache/legendary` (6 MB)<br>`~/.config/heroic` (2 MB)<br>`~/.local/state/Heroic` (10 KB) | `~/.cache/glycin` (0 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| htop | yes | `~/.config/htop` (0 B) | none | `/etc/systemd/system/multi-user.target.wants/lm_sensors.service` |
| ibus-setup | yes | none | `~/.config/ibus` (0 B) | `/var/cache/ibus` |
| isoimagewriter | yes | none | none | none |
| kaddressbook | yes | `~/.cache/akonadi_ical_resource_0` (48 B)<br>`~/.config/akonadi` (2 KB)<br>`~/.config/akonadi-firstrunrc` (151 B)<br>`~/.config/akonadi_contactrc` (20 B)<br>`~/.config/akonadi_contacts_resource_0rc` (28 B)<br>`~/.config/akonadi_ical_resource_0rc` (62 B)<br>`~/.config/akonadi_indexing_agentrc` (91 B)<br>`~/.config/akonadi_maildir_resource_0rc` (74 B)<br>`~/.config/emaildefaults` (107 B)<br>`~/.config/emailidentities` (242 B)<br>`~/.config/kaddressbookrc` (1 KB)<br>`~/.config/specialmailcollectionsrc` (66 B)<br>`~/.local/share/akonadi` (2 MB)<br>`~/.local/share/akonadi_migration_agent` (360 B)<br>`~/.local/share/apps` (142 B)<br>`~/.local/share/contacts` (122 B)<br>`~/.local/share/local-mail` (0 B)<br>`~/.local/state/UserFeedback.org.kde.kaddressbook` (496 B)<br>`~/.local/state/kaddressbookstaterc` (200 B) | none | none |
| kalarm | yes | `~/.config/akonadi` (108 B)<br>`~/.config/emaildefaults` (107 B)<br>`~/.config/emailidentities` (244 B)<br>`~/.config/kalarmrc` (234 B)<br>`~/.config/kalarmresources` (922 B)<br>`~/.local/share/akonadi` (253 KB)<br>`~/.local/share/kalarm` (144 B)<br>`~/.local/state/kalarmstaterc` (237 B) | `~/.config/autostart` (5 KB) | none |
| kalk | yes | `~/.cache/kalk` (341 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| kalm | yes | `~/.cache/kalm` (355 KB)<br>`~/.local/state/kalmstaterc` (63 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| kamoso | yes | `~/.cache/kamoso` (549 KB) | `~/.cache/gstreamer-1.0` (619 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| kasts | stopped (error 255) | none | `~/.cache/KDE` (0 B)<br>`~/.local/share/KDE` (64 KB) | none |
| kate | yes | `~/.config/kate` (5 KB)<br>`~/.config/kate-externaltoolspluginrc` (26 B)<br>`~/.config/katerc` (742 B)<br>`~/.config/katevirc` (419 B)<br>`~/.local/share/kate` (4 KB)<br>`~/.local/state/UserFeedback.org.kde.kate` (437 B)<br>`~/.local/state/katestaterc` (361 B) | none | none |
| kbackup | yes | `~/.config/kbackuprc` (752 B)<br>`~/.local/state/kbackupstaterc` (69 B) | none | none |
| kcachegrind | yes | `~/.local/state/kcachegrindstaterc` (497 B) | none | none |
| kcalc | yes | `~/.local/state/kcalcstaterc` (237 B) | none | none |
| kcharselect | yes | `~/.local/share/kcharselect` (0 B)<br>`~/.local/state/kcharselectstaterc` (237 B) | none | none |
| kclock | stopped (error 139) | `~/.cache/kclock` (0 B) | none | none |
| kcolorchooser | yes | none | none | none |
| kdebugsettings | yes | `~/.config/QtProject` (0 B) | none | none |
| kdeconnect | yes | `~/.cache/kdeconnect.app` (397 KB)<br>`~/.local/state/kdeconnect.appstaterc` (69 B) | `~/.cache/mesa_shader_cache` (2 MB) | `/etc/ssh` |
| kdf | yes | none | none | none |
| kdiff3 | yes | none | none | none |
| keepassxc | yes | `~/.config/keepassxc` (79 B)<br>`~/.local/state/keepassxc` (463 B) | none | none |
| keepsecret | stopped (error 255) | none | none | none |
| keysmith | yes | `~/.config/org.kde.keysmith` (0 B) | `~/.cache/KDE` (388 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| kfind | yes | none | none | none |
| kget | yes | none | none | none |
| kgpg | yes | none | `~/.gnupg` (61 KB) | none |
| kgraphviewer | yes | none | none | none |
| khelpcenter | yes | `~/.cache/khelpcenter` (32 KB)<br>`~/.local/share/khelpcenter` (0 B)<br>`~/.local/state/khelpcenterstaterc` (237 B) | `~/.cache/ksycoca6_en-POSIX_E01BRl8kfwF1W1THfJU1yqCIokc=` (260 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| kinfocenter | yes | `~/.cache/kinfocenter` (436 KB) | `~/.cache/ksycoca6_en-POSIX_E01BRl8kfwF1W1THfJU1yqCIokc=` (264 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | `/etc/systemd/system/multi-user.target.wants/lm_sensors.service`<br>`/var/lib/arpd` |
| kitty | yes | `~/.cache/kitty` (54 B)<br>`~/.config/kitty` (0 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| kjournald | yes | `~/.local/state/kjournaldstaterc` (75 B) | `~/.cache/KDE` (188 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| klassy | yes | `~/.config/klassy` (117 KB) | none | none |
| kleopatra | yes | `~/.local/state/kleopatrastaterc` (37 B) | `~/.gnupg` (0 B) | none |
| kmag | yes | none | `~/.config/dconf` (288 B) | none |
| kmahjongg | yes | `~/.config/kmahjonggrc` (199 B)<br>`~/.local/state/kmahjonggstaterc` (237 B) | none | none |
| kmail | yes | none | none | none |
| kmenuedit | yes | `~/.local/state/kmenueditstaterc` (297 B) | `~/.cache/ksycoca6_en-POSIX_E01BRl8kfwF1W1THfJU1yqCIokc=` (260 KB) | none |
| kmines | yes | `~/.cache/kgamerenderer-kmines-themes` (3 MB)<br>`~/.local/state/kminesstaterc` (237 B) | none | none |
| kmix | yes | none | none | none |
| koko | yes | `~/.local/share/koko` (116 KB) | none | none |
| kolourpaint | yes | `~/.config/kolourpaintrc` (605 B)<br>`~/.local/state/kolourpaintstaterc` (433 B) | none | none |
| kompare | yes | none | none | none |
| konsole | yes | `~/.config/konsolerc` (53 B)<br>`~/.local/share/konsole` (0 B)<br>`~/.local/state/konsolestaterc` (469 B) | none | none |
| kontact | yes | `~/.cache/akonadi_ical_resource_0` (48 B)<br>`~/.cache/kontact` (9 KB)<br>`~/.config/akonadi` (3 KB)<br>`~/.config/akonadi-firstrunrc` (107 B)<br>`~/.config/akonadi_contacts_resource_0rc` (28 B)<br>`~/.config/akonadi_ical_resource_0rc` (62 B)<br>`~/.config/akonadi_indexing_agentrc` (91 B)<br>`~/.config/akonadi_maildir_resource_0rc` (90 B)<br>`~/.config/akonadi_snooze_agentrc` (31 B)<br>`~/.config/defaultcalendarrc` (65 B)<br>`~/.config/emaildefaults` (107 B)<br>`~/.config/emailidentities` (244 B)<br>`~/.config/kmail2rc` (13 KB)<br>`~/.config/kmailsearchindexingrc` (30 B)<br>`~/.config/kontact_summaryrc` (132 B)<br>`~/.config/kontactrc` (64 B)<br>`~/.config/specialmailcollectionsrc` (66 B)<br>`~/.local/share/akonadi` (2 MB)<br>`~/.local/share/akonadi_migration_agent` (360 B)<br>`~/.local/share/apps` (142 B)<br>`~/.local/share/contacts` (122 B)<br>`~/.local/share/kontact` (12 KB)<br>`~/.local/share/local-mail` (0 B)<br>`~/.local/share/phishingurl` (0 B)<br>`~/.local/state/UserFeedback.org.kde.kmail` (39 B)<br>`~/.local/state/UserFeedback.org.kde.kontact` (39 B)<br>`~/.local/state/kontactstaterc` (836 B) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/akonadi_maildir_resource_0` (0 B)<br>`~/.local/share/gravatar` (0 B) | none |
| konversation | yes | none | none | none |
| korganizer | yes | `~/.cache/akonadi_ical_resource_0` (48 B)<br>`~/.config/akonadi` (2 KB)<br>`~/.config/akonadi-firstrunrc` (151 B)<br>`~/.config/akonadi_contacts_resource_0rc` (28 B)<br>`~/.config/akonadi_ical_resource_0rc` (62 B)<br>`~/.config/akonadi_indexing_agentrc` (91 B)<br>`~/.config/akonadi_maildir_resource_0rc` (74 B)<br>`~/.config/emaildefaults` (107 B)<br>`~/.config/emailidentities` (244 B)<br>`~/.config/eventviewsrc` (220 B)<br>`~/.config/korganizerrc` (2 KB)<br>`~/.config/specialmailcollectionsrc` (66 B)<br>`~/.local/share/akonadi` (2 MB)<br>`~/.local/share/akonadi_migration_agent` (360 B)<br>`~/.local/share/apps` (142 B)<br>`~/.local/share/contacts` (122 B)<br>`~/.local/share/local-mail` (0 B)<br>`~/.local/state/UserFeedback.org.kde.korganizer` (39 B) | none | none |
| krdc | yes | `~/.local/share/krdc` (420 B) | none | none |
| krfb | yes | `~/.config/krfbrc` (44 B) | none | none |
| ksudoku | yes | `~/.cache/ksudoku-cache.kcache` (1 MB)<br>`~/.config/ksudokurc` (38 B)<br>`~/.local/state/ksudokustaterc` (305 B) | none | none |
| ksystemlog | yes | none | none | none |
| ktorrent | yes | `~/.config/ktorrent_infowidgetrc` (47 B)<br>`~/.config/ktorrentrc` (6 KB)<br>`~/.local/share/ktorrent` (2 B)<br>`~/.local/state/ktorrentstaterc` (268 B) | none | none |
| kvantum | yes | none | none | none |
| kwalletmanager | yes | `~/.local/state/kwalletmanagerstaterc` (113 B) | none | none |
| kwave | yes | `~/.config/kwaverc` (352 B)<br>`~/.local/state/kwavestaterc` (437 B) | none | none |
| kwrite | yes | `~/.config/katevirc` (419 B)<br>`~/.config/kwriterc` (535 B)<br>`~/.local/share/kwrite` (92 B)<br>`~/.local/state/UserFeedback.org.kde.kwrite` (437 B)<br>`~/.local/state/kwritestaterc` (297 B) | none | none |
| lact | yes | none | `~/.cache/glycin` (0 B)<br>`~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/gvfs-metadata` (32 KB) | `/etc/systemd/system/multi-user.target.wants/lactd.service` |
| lftp | yes | `~/.config/lftp` (0 B)<br>`~/.local/share/lftp` (0 B) | none | none |
| libadwaita-demos | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| lichen-installer | stopped (error 1) | none | none | `/etc/systemd/system/timers.target.wants/xfs_scrub_all.timer` |
| lichen | yes | none | none | `/etc/systemd/system/timers.target.wants/xfs_scrub_all.timer` |
| localsend | yes | `~/.local/share/org.localsend.localsend_app` (4 KB) | `~/.cache/glycin` (0 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| lokalize | yes | `~/.config/emaildefaults` (58 B)<br>`~/.config/lokalizerc` (32 B)<br>`~/.local/state/lokalizestaterc` (313 B) | none | none |
| loupe | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| lsp-plugins-standalone | yes | `~/.config/lsp-plugins` (5 KB) | none | none |
| luciole | yes | `~/.cache/luciole` (3 KB)<br>`~/.local/state/luciole` (0 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| ludusavi | yes | `~/.config/ludusavi` (2 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| lumine-capture | stopped (error 1) | `~/.config/LumineCapture` (15 KB)<br>`~/.local/state/LumineCapture` (300 B) | none | none |
| lutris | yes | `~/.cache/lutris` (2 KB)<br>`~/.local/share/lutris` (40 KB) | `~/.local/share/icons` (0 B) | none |
| mailspring | yes | `~/.config/Mailspring` (2 MB) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/autostart` (3 KB) | none |
| malcontent-control | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| massif-visualizer | yes | `~/.config/massif-visualizerrc` (32 B)<br>`~/.local/state/massif-visualizerstaterc` (425 B) | none | none |
| meld | yes | `~/.local/share/meld` (0 B) | `~/.cache/glycin` (0 B)<br>`~/.config/dconf` (320 B)<br>`~/.config/gtk-3.0` (0 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| merkuro | yes | `~/.cache/akonadi_ical_resource_0` (48 B)<br>`~/.cache/merkuro` (0 B)<br>`~/.config/akonadi` (2 KB)<br>`~/.config/akonadi-firstrunrc` (151 B)<br>`~/.config/akonadi_contacts_resource_0rc` (28 B)<br>`~/.config/akonadi_ical_resource_0rc` (62 B)<br>`~/.config/akonadi_indexing_agentrc` (91 B)<br>`~/.config/akonadi_maildir_resource_0rc` (74 B)<br>`~/.config/emaildefaults` (107 B)<br>`~/.config/emailidentities` (244 B)<br>`~/.config/specialmailcollectionsrc` (66 B)<br>`~/.local/share/akonadi` (2 MB)<br>`~/.local/share/akonadi_migration_agent` (360 B)<br>`~/.local/share/apps` (142 B)<br>`~/.local/share/contacts` (122 B)<br>`~/.local/share/local-mail` (0 B)<br>`~/.local/state/merkuro.mailstaterc` (63 B) | `~/.cache/KDE` (404 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| mir-demos | yes | none | `~/.cache/mesa_shader_cache` (2 MB) | none |
| mkvtoolnix-gui | yes | `~/.cache/bunkus.org` (0 B)<br>`~/.config/bunkus.org` (3 KB) | none | none |
| mpv | yes | `~/.config/mpv` (0 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| msedit | yes | none | none | none |
| mullvad | stopped (error 125) | none | none | none |
| nautilus | yes | `~/.config/nautilus` (0 B)<br>`~/.local/share/nautilus` (205 KB) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.cache/tracker3` (9 MB)<br>`~/.config/dconf` (563 B) | none |
| neochat | stopped (error 255) | none | none | none |
| neovide | yes | `~/.local/share/nvim` (0 B)<br>`~/.local/state/nvim` (84 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| neovim-qt | yes | `~/.local/share/nvim` (0 B)<br>`~/.local/state/nvim` (84 B) | none | none |
| neovim | yes | `~/.local/share/nvim` (0 B)<br>`~/.local/state/nvim` (177 B) | none | none |
| nextcloud-client | yes | `~/.cache/Nextcloud` (674 KB)<br>`~/.config/Nextcloud` (9 KB) | `~/.config/autostart` (244 B) | none |
| nheko | yes | `~/.cache/nheko` (0 B)<br>`~/.local/share/nheko` (0 B) | `~/.cache/gstreamer-1.0` (621 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| nm-connection-editor | yes | none | `~/.cache/glycin` (0 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| noctalia | yes | `~/.cache/noctalia` (14 KB)<br>`~/.config/noctalia` (0 B)<br>`~/.local/state/noctalia` (1 KB) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (288 B) | none |
| nvidia-graphics-driver | yes | none | `~/.cache/glycin` (0 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | `/etc/systemd/system/systemd-hibernate.service.wants`<br>`/etc/systemd/system/systemd-suspend-then-hibernate.service.wants`<br>`/etc/systemd/system/systemd-suspend.service.wants` |
| nvtop | yes | none | none | none |
| nwg-look | yes | `~/.config/nwg-look` (322 B) | `~/.cache/glycin` (0 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| obs-studio | yes | `~/.config/obs-studio` (150 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| okular | yes | `~/.config/okularpartrc` (0 B)<br>`~/.config/okularrc` (30 B)<br>`~/.local/state/okularstaterc` (509 B) | none | none |
| omikuji-launcher | yes | `~/.cache/omikuji` (47 KB)<br>`~/.config/omikuji` (4 KB)<br>`~/.local/share/omikuji` (1 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| opengamepadui-installer | stopped (error 127) | none | none | none |
| opengamepadui | stopped (error 127) | none | none | none |
| papers | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (232 B) | none |
| partitionmanager | yes | none | none | `/etc/systemd/system/timers.target.wants/xfs_scrub_all.timer` |
| pavucontrol | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| phoronix-test-suite | yes | `~/.phoronix-test-suite` (18 MB) | `~/.config/dconf` (484 B) | none |
| pim-data-exporter | yes | `~/.config/akonadi` (541 B)<br>`~/.config/akonadi_indexing_agentrc` (91 B)<br>`~/.config/emaildefaults` (107 B)<br>`~/.config/emailidentities` (242 B)<br>`~/.local/share/akonadi` (847 KB)<br>`~/.local/share/pimdataexporter` (27 B)<br>`~/.local/state/UserFeedback.org.kde.pim-data-exporter` (496 B)<br>`~/.local/state/UserFeedback.org.kde.pimdataexporter` (39 B)<br>`~/.local/state/pimdataexporterstaterc` (69 B) | none | none |
| pim-sieve-editor | yes | `~/.config/sieveeditorrc` (58 B)<br>`~/.local/share/sieveeditor` (12 KB)<br>`~/.local/state/UserFeedback.org.kde.pim-sieve-editor` (496 B)<br>`~/.local/state/UserFeedback.org.kde.sieveeditor` (39 B)<br>`~/.local/state/sieveeditorstaterc` (244 B) | none | none |
| plasma-bigscreen | stopped (error 1) | none | none | `/etc/ssh`<br>`/etc/systemd/system/poweroff.target.wants`<br>`/etc/systemd/system/timers.target.wants/cec-active-source.timer` |
| plasma-desktop | yes | `~/.cache/plasma.emojier` (412 KB)<br>`~/.local/state/plasma.emojierstaterc` (69 B) | `~/.cache/mesa_shader_cache` (2 MB) | `/etc/systemd/user/graphical-session-pre.target.wants` |
| plasma-foreground-booster-dmemcg | yes | none | none | `/etc/systemd/system/multi-user.target.wants/dmemcg-booster-system.service`<br>`/etc/systemd/user/graphical-session-pre.target.wants` |
| plasma-systemmonitor | yes | `~/.cache/plasma-systemmonitor` (407 KB) | none | none |
| plasma-welcome | yes | `~/.local/state/plasma-welcomestaterc` (69 B) | `~/.cache/KDE` (338 KB)<br>`~/.cache/ksycoca6_en-POSIX_E01BRl8kfwF1W1THfJU1yqCIokc=` (260 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| plezy | yes | `~/.local/share/com.edde746.plezy` (410 KB) | `~/.cache/glycin` (0 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| prism-launcher | yes | `~/.local/share/PrismLauncher` (9 KB) | none | none |
| protontricks | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| ptyxis | yes | `~/.local/share/org.gnome.Ptyxis` (0 B) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (355 B)<br>`~/.local/share/containers` (0 B) | none |
| qbittorrent | yes | `~/.cache/qBittorrent` (0 B)<br>`~/.config/qBittorrent` (176 B)<br>`~/.local/share/qBittorrent` (386 B) | none | none |
| qpwgraph | yes | none | none | none |
| qrca | stopped (error 134) | none | none | none |
| qt6ct | yes | `~/.config/qt6ct` (0 B) | none | none |
| qv4l2 | yes | none | none | none |
| remmina | yes | `~/.cache/remmina` (0 B)<br>`~/.config/remmina` (3 KB)<br>`~/.local/share/remmina` (0 B) | `~/.cache/glycin` (0 B)<br>`~/.config/autostart` (193 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| resources | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| rssguard | yes | `~/.config/rssguard5` (1 MB)<br>`~/.local/share/RSS Guard` (0 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| seahorse | yes | none | `~/.cache/glycin` (0 B)<br>`~/.config/dconf` (253 B)<br>`~/.gnupg` (61 KB)<br>`~/.local/share/gvfs-metadata` (32 KB)<br>`~/.ssh` (0 B) | `/etc/ssh` |
| senpai | yes | none | none | none |
| showtime | yes | `~/.local/state/showtime` (0 B) | `~/.cache/gstreamer-1.0` (206 KB)<br>`~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/dconf` (272 B) | none |
| signal-desktop | yes | `~/.config/Signal` (3 MB) | `~/.cache/glycin` (0 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| skanlite | yes | none | none | none |
| skanpage | yes | `~/.cache/skanpage` (502 KB)<br>`~/.local/state/skanpagestaterc` (69 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| snapshot | stopped (error 134) | none | `~/.cache/gstreamer-1.0` (417 KB) | none |
| solaar | yes | none | `~/.cache/glycin` (0 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| spectacle | yes | none | none | none |
| steam | yes | `~/.local/share/Steam` (73 MB)<br>`~/.steam` (250 B)<br>`~/.steampath` (31 B)<br>`~/.steampid` (29 B) | `~/.cache/mesa_shader_cache` (2 MB) | `/etc/systemd/user/graphical-session-pre.target.wants` |
| strawberry | yes | `~/.cache/strawberry` (0 B)<br>`~/.config/strawberry` (10 KB)<br>`~/.local/share/strawberry` (416 KB) | `~/.cache/gstreamer-1.0` (619 KB) | none |
| superfile | yes | `~/.config/superfile` (59 KB)<br>`~/.local/share/superfile` (30 B)<br>`~/.local/state/superfile` (2 KB) | `~/.local/share/Trash` (0 B) | none |
| supersonic | yes | `~/.cache/font_index_v6.cache` (3 KB)<br>`~/.cache/fyne` (0 B)<br>`~/.cache/supersonic` (0 B)<br>`~/.config/fyne` (3 B)<br>`~/.config/supersonic` (3 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| syncthing | stopped (error 1) | none | none | none |
| syncthingtray | yes | none | none | none |
| sysprof | yes | none | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| systemsettings | yes | `~/.cache/systemsettings` (319 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| thunderbird | yes | `~/.cache/thunderbird` (120 KB)<br>`~/.config/.thunderbird` (0 B)<br>`~/.config/mozilla` (524 B)<br>`~/.config/thunderbird` (6 MB)<br>`~/.mozilla` (0 B) | `~/.cache/fontconfig` (3 KB)<br>`~/.cache/glycin` (0 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| tokodon | yes | `~/.local/state/tokodonstaterc` (63 B) | `~/.cache/KDE` (438 KB)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| umbrello | yes | `~/.config/umbrellorc` (59 B)<br>`~/.local/state/umbrellostaterc` (825 B) | none | none |
| variety | yes | `~/.config/variety` (44 KB) | `~/.cache/glycin` (0 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
| vim | yes | none | `~/.viminfo` (532 B) | none |
| virt-manager | yes | `~/.cache/virt-manager` (3 KB) | `~/.cache/glycin` (0 B)<br>`~/.config/dconf` (512 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | `/etc/systemd/system/multi-user.target.wants/virtlxcd.service`<br>`/etc/systemd/system/multi-user.target.wants/virtqemud.service`<br>`/etc/systemd/system/multi-user.target.wants/virtvboxd.service`<br>`/etc/systemd/system/sockets.target.wants/virtinterfaced-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtinterfaced-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtinterfaced.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlockd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlockd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlogd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlogd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlxcd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlxcd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlxcd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnetworkd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnetworkd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnetworkd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnodedevd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnodedevd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnodedevd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnwfilterd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnwfilterd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnwfilterd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtproxyd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtproxyd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtproxyd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtqemud-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtqemud-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtqemud.socket`<br>`/etc/systemd/system/sockets.target.wants/virtsecretd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtsecretd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtsecretd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtstoraged-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtstoraged-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtstoraged.socket`<br>`/etc/systemd/system/sockets.target.wants/virtvboxd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtvboxd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtvboxd.socket`<br>`/var/cache/libvirt`<br>`/var/lib/libvirt`<br>`/var/log/libvirt`<br>`/var/log/swtpm` |
| virt-viewer | yes | none | `~/.cache/glycin` (0 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | `/etc/systemd/system/multi-user.target.wants/virtlxcd.service`<br>`/etc/systemd/system/multi-user.target.wants/virtqemud.service`<br>`/etc/systemd/system/multi-user.target.wants/virtvboxd.service`<br>`/etc/systemd/system/sockets.target.wants/virtinterfaced-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtinterfaced-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtinterfaced.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlockd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlockd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlogd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlogd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlxcd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlxcd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtlxcd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnetworkd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnetworkd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnetworkd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnodedevd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnodedevd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnodedevd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnwfilterd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnwfilterd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtnwfilterd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtproxyd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtproxyd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtproxyd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtqemud-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtqemud-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtqemud.socket`<br>`/etc/systemd/system/sockets.target.wants/virtsecretd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtsecretd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtsecretd.socket`<br>`/etc/systemd/system/sockets.target.wants/virtstoraged-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtstoraged-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtstoraged.socket`<br>`/etc/systemd/system/sockets.target.wants/virtvboxd-admin.socket`<br>`/etc/systemd/system/sockets.target.wants/virtvboxd-ro.socket`<br>`/etc/systemd/system/sockets.target.wants/virtvboxd.socket`<br>`/var/cache/libvirt`<br>`/var/lib/libvirt`<br>`/var/log/libvirt`<br>`/var/log/swtpm` |
| vscode-bin | yes | `~/.cache/Microsoft` (36 B)<br>`~/.config/Code` (22 MB)<br>`~/.copilot` (21 KB)<br>`~/.vscode` (800 B)<br>`~/.vscode-shared` (12 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| vscodium | yes | `~/.cache/Microsoft` (36 B)<br>`~/.config/VSCodium` (17 MB)<br>`~/.local/state/VSCodium` (7 KB)<br>`~/.vscode-oss` (804 B)<br>`~/.vscode-oss-shared` (12 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| vulkan-tools | yes | none | `~/.cache/mesa_shader_cache` (2 MB) | none |
| waydroid | yes | none | `~/.cache/glycin` (0 B)<br>`~/.local/share/gvfs-metadata` (32 KB) | `/etc/systemd/system/multi-user.target.wants/lxcfs.service`<br>`/etc/systemd/system/multi-user.target.wants/waydroid-container.service`<br>`/var/cache/lxc`<br>`/var/lib/lxc`<br>`/var/lib/lxcfs` |
| wayvr | yes | `~/.config/wayvr` (0 B) | none | none |
| wdisplays | yes | none | none | none |
| winetricks | yes | `~/.local/share/wget` (0 B) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| wireshark | yes | `~/.config/wireshark` (0 B) | none | none |
| yakuake | stopped (error 139) | none | none | none |
| yazi | yes | `~/.local/state/yazi` (0 B) | none | none |
| yelp | yes | `~/.cache/yelp` (12 KB)<br>`~/.config/yelp` (0 B)<br>`~/.local/share/yelp` (16 B) | `~/.cache/gtk-4.0` (32 B)<br>`~/.cache/mesa_shader_cache` (2 MB) | none |
| yubico-authenticator | yes | `~/.local/share/com.yubico.yubioath` (39 B) | `~/.cache/glycin` (0 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/gvfs-metadata` (32 KB) | `/etc/systemd/system/sockets.target.wants/pcscd.socket` |
| zanshin | yes | `~/.cache/akonadi_ical_resource_0` (48 B)<br>`~/.config/akonadi` (2 KB)<br>`~/.config/akonadi-firstrunrc` (151 B)<br>`~/.config/akonadi_contacts_resource_0rc` (28 B)<br>`~/.config/akonadi_ical_resource_0rc` (62 B)<br>`~/.config/akonadi_indexing_agentrc` (91 B)<br>`~/.config/akonadi_maildir_resource_0rc` (90 B)<br>`~/.config/emaildefaults` (107 B)<br>`~/.config/emailidentities` (244 B)<br>`~/.config/specialmailcollectionsrc` (66 B)<br>`~/.config/zanshin-migratorrc` (56 B)<br>`~/.local/share/akonadi` (1 MB)<br>`~/.local/share/akonadi_migration_agent` (360 B)<br>`~/.local/share/apps` (142 B)<br>`~/.local/share/contacts` (122 B)<br>`~/.local/share/local-mail` (0 B) | `~/.local/share/akonadi_maildir_resource_0` (0 B) | none |
| zed | yes | `~/.cache/zed` (0 B)<br>`~/.config/zed` (0 B)<br>`~/.local/share/zed` (604 KB) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| zellij | yes | `~/.cache/zellij` (76 KB)<br>`~/.config/zellij` (16 KB)<br>`~/.local/share/zellij` (527 B) | `~/.cache/mesa_shader_cache` (2 MB) | none |
| zint-qt | yes | none | none | none |
| zulip-desktop | yes | `~/.config/Zulip` (2 MB) | `~/.cache/glycin` (0 B)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/gvfs-metadata` (32 KB) | none |
