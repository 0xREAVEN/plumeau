# What a new home folder holds, per system

Written by `base_files.py all report`; see [BASE-FILES-OTHERS.md](../BASE-FILES-OTHERS.md).
"From /etc/skel": there as soon as the account exists. `*` stands for the part
of a name that changes on every computer.

| Distribution | Desktop | Entries | From /etc/skel | In the 2nd session |
|---|---|---|---|---|
| alpine | gnome | 34 | 1 | 0 |
| alpine | lxqt | 24 | 1 | 1 |
| alpine | mate | 15 | 1 | 1 |
| alpine | phosh | 15 | 1 | 0 |
| alpine | plasma | 64 | 1 | 0 |
| alpine | sway | 2 | 1 | 0 |
| alpine | xfce | 16 | 1 | 2 |
| arch | budgie | 27 | 3 | 0 |
| arch | cinnamon | 24 | 3 | 1 |
| arch | cosmic | 13 | 3 | 0 |
| arch | enlightenment | 13 | 3 | 2 |
| arch | gnome-flashback | 33 | 3 | 1 |
| arch | gnome | 36 | 3 | 0 |
| arch | i3 | 7 | 3 | 1 |
| arch | labwc | 3 | 3 | 0 |
| arch | lxde | 15 | 3 | 1 |
| arch | lxqt | 23 | 3 | 1 |
| arch | mate | 15 | 3 | 1 |
| arch | openbox | 7 | 3 | 1 |
| arch | plasma | 71 | 3 | 0 |
| arch | sway | 3 | 3 | 0 |
| arch | windowmaker | 7 | 3 | 1 |
| arch | xfce | 16 | 3 | 2 |
| cachyos | gnome | 36 | 4 | 0 |
| cachyos | i3 | 25 | 19 | 0 |
| cachyos | plasma | 62 | 5 | 0 |
| endeavouros | budgie | 28 | 4 | 0 |
| endeavouros | cinnamon | 25 | 4 | 1 |
| endeavouros | gnome | 37 | 4 | 0 |
| endeavouros | i3 | 27 | 23 | 1 |
| endeavouros | lxqt | 25 | 6 | 1 |
| endeavouros | mate | 17 | 4 | 2 |
| endeavouros | plasma | 78 | 4 | 0 |
| endeavouros | sway | 29 | 26 | 0 |
| endeavouros | xfce | 20 | 8 | 1 |
| gentoo | plasma | 60 | 3 | 0 |
| gentoo | xfce | 23 | 3 | 1 |
| manjaro | cinnamon | 37 | 16 | 1 |
| manjaro | gnome | 48 | 17 | 0 |
| manjaro | plasma | 73 | 9 | 0 |
| manjaro | xfce | 36 | 24 | 1 |
| nixos | cinnamon | 32 | 0 | 0 |
| nixos | gnome | 32 | 0 | 0 |
| nixos | mate | 19 | 0 | 0 |
| nixos | plasma | 81 | 0 | 0 |
| nixos | xfce | 21 | 0 | 1 |
| slackware | plasma | 79 | 1 | 0 |
| slackware | xfce | 25 | 1 | 1 |
| solus | budgie | 31 | 5 | 0 |
| solus | gnome | 38 | 5 | 0 |
| solus | mate | 28 | 5 | 1 |
| solus | plasma | 94 | 5 | 0 |
| solus | xfce | 36 | 5 | 1 |
| void | budgie | 18 | 4 | 1 |
| void | cinnamon | 22 | 4 | 2 |
| void | gnome | 37 | 4 | 1 |
| void | lxde | 28 | 4 | 1 |
| void | lxqt | 25 | 4 | 3 |
| void | mate | 16 | 4 | 1 |
| void | plasma | 58 | 4 | 0 |
| void | sway | 5 | 4 | 0 |
| void | xfce | 28 | 4 | 2 |

| Path | Desktop: distributions |
|---|---|
| `~/.ICEauthority` | xfce: alpine, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.Xauthority` | budgie: void<br>cinnamon: arch, endeavouros, manjaro, void<br>enlightenment: arch<br>gnome-flashback: arch<br>i3: arch, cachyos, endeavouros<br>lxde: arch, void<br>lxqt: alpine, arch, endeavouros, void<br>mate: alpine, arch, endeavouros, solus, void<br>openbox: arch<br>windowmaker: arch<br>xfce: alpine, arch, endeavouros, manjaro, solus, void |
| `~/.Xclients` | cinnamon: manjaro<br>gnome: manjaro<br>plasma: manjaro<br>xfce: manjaro |
| `~/.Xresources` | i3: endeavouros<br>xfce: endeavouros |
| `~/.bash_logout` | budgie: arch, endeavouros, solus, void<br>cinnamon: arch, endeavouros, manjaro, void<br>cosmic: arch<br>enlightenment: arch<br>gnome: arch, cachyos, endeavouros, manjaro, solus, void<br>gnome-flashback: arch<br>i3: arch, cachyos, endeavouros<br>labwc: arch<br>lxde: arch, void<br>lxqt: arch, endeavouros, void<br>mate: arch, endeavouros, solus, void<br>openbox: arch<br>plasma: arch, cachyos, endeavouros, gentoo, manjaro, solus, void<br>sway: arch, endeavouros, void<br>windowmaker: arch<br>xfce: arch, endeavouros, gentoo, manjaro, solus, void |
| `~/.bash_profile` | budgie: arch, endeavouros, void<br>cinnamon: arch, endeavouros, manjaro, void<br>cosmic: arch<br>enlightenment: arch<br>gnome: arch, cachyos, endeavouros, manjaro, void<br>gnome-flashback: arch<br>i3: arch, cachyos, endeavouros<br>labwc: arch<br>lxde: arch, void<br>lxqt: arch, endeavouros, void<br>mate: arch, endeavouros, void<br>openbox: arch<br>plasma: arch, cachyos, endeavouros, gentoo, manjaro, void<br>sway: arch, endeavouros, void<br>windowmaker: arch<br>xfce: arch, endeavouros, gentoo, manjaro, void |
| `~/.bashrc` | budgie: arch, endeavouros, solus, void<br>cinnamon: arch, endeavouros, manjaro, void<br>cosmic: arch<br>enlightenment: arch<br>gnome: arch, cachyos, endeavouros, manjaro, solus, void<br>gnome-flashback: arch<br>i3: arch, cachyos, endeavouros<br>labwc: arch<br>lxde: arch, void<br>lxqt: arch, endeavouros, void<br>mate: arch, endeavouros, solus, void<br>openbox: arch<br>plasma: arch, cachyos, endeavouros, gentoo, manjaro, solus, void<br>sway: arch, endeavouros, void<br>windowmaker: arch<br>xfce: arch, endeavouros, gentoo, manjaro, solus, void |
| `~/.cache/KDE` | plasma: arch, cachyos, endeavouros, gentoo, manjaro, solus |
| `~/.cache/akonadi_ical_resource_0` | plasma: nixos, solus |
| `~/.cache/appstream` | phosh: alpine |
| `~/.cache/discover` | plasma: arch, cachyos, endeavouros, manjaro, solus |
| `~/.cache/efreet` | enlightenment: arch |
| `~/.cache/event-sound-cache.tdb.*.x86_64-pc-linux-gnu` | plasma: arch, cachyos, endeavouros, manjaro<br>xfce: arch, endeavouros, manjaro |
| `~/.cache/evolution` | cinnamon: arch, endeavouros, manjaro, nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>plasma: alpine |
| `~/.cache/fontconfig` | budgie: void<br>cinnamon: void<br>gnome: alpine, cachyos, void<br>i3: cachyos<br>lxde: void<br>lxqt: alpine, void<br>mate: alpine, void<br>phosh: alpine<br>plasma: alpine, cachyos, gentoo, slackware, void<br>sway: alpine, void<br>xfce: alpine, slackware, void |
| `~/.cache/glycin` | budgie: arch, endeavouros, solus<br>cinnamon: arch, endeavouros, manjaro<br>gnome: alpine<br>gnome-flashback: arch<br>mate: alpine, arch, endeavouros, solus<br>phosh: alpine<br>xfce: alpine, arch, endeavouros, manjaro, solus |
| `~/.cache/gnome-flashback` | gnome-flashback: arch |
| `~/.cache/gnome-software` | gnome: arch, cachyos, endeavouros, manjaro, solus |
| `~/.cache/gstreamer-1.0` | gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>plasma: alpine, slackware<br>xfce: alpine, nixos, slackware |
| `~/.cache/ibus` | cinnamon: void<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void |
| `~/.cache/icon-cache.kcache` | plasma: slackware |
| `~/.cache/kcrash-metadata` | plasma: arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus |
| `~/.cache/ksplash` | plasma: alpine, arch, endeavouros, gentoo, manjaro, nixos, solus, void |
| `~/.cache/ksplashqml` | plasma: slackware |
| `~/.cache/ksvg-elements` | plasma: alpine, gentoo, nixos, void |
| `~/.cache/ksycoca5_*` | plasma: slackware |
| `~/.cache/ksycoca6_*` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus, void |
| `~/.cache/kwin` | plasma: solus |
| `~/.cache/kwinsession.kcache` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus, void |
| `~/.cache/lxqt-notificationd` | lxqt: alpine, arch, endeavouros, void |
| `~/.cache/lxsession` | lxde: arch, void |
| `~/.cache/mate` | mate: endeavouros, void |
| `~/.cache/menus` | lxde: arch, void |
| `~/.cache/mesa_shader_cache` | budgie: arch, endeavouros, solus, void<br>cinnamon: arch, endeavouros, manjaro, nixos, void<br>cosmic: arch<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>i3: cachyos<br>mate: alpine, arch, endeavouros, nixos, solus, void<br>phosh: alpine<br>plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void<br>xfce: alpine, arch, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.cache/obexd` | budgie: solus<br>cinnamon: nixos<br>mate: solus<br>plasma: alpine, gentoo, slackware, solus |
| `~/.cache/openbox` | lxde: arch, void<br>lxqt: alpine, arch, endeavouros, void<br>openbox: arch |
| `~/.cache/pcmanfm-qt` | lxqt: alpine, arch, endeavouros, void |
| `~/.cache/plasma-svgelements` | plasma: slackware |
| `~/.cache/plasma_theme_default.kcache` | plasma: alpine, gentoo, nixos, void |
| `~/.cache/plasma_theme_default_v5.90.0.kcache` | plasma: slackware |
| `~/.cache/plasmashell` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.cache/polkit-kde-authentication-agent-1` | plasma: arch, cachyos, endeavouros, manjaro, solus |
| `~/.cache/pop-launcher` | cosmic: arch |
| `~/.cache/qtshadercache-x86_64-little_endian-lp64` | plasma: slackware, void |
| `~/.cache/sessions` | xfce: alpine, arch, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.cache/tracker3` | gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch |
| `~/.cache/wallpaper` | cinnamon: nixos |
| `~/.cache/xfce4` | xfce: arch, endeavouros, manjaro, nixos, solus, void |
| `~/.cache/xwaylandvideobridge` | plasma: gentoo |
| `~/.cinnamon` | cinnamon: manjaro |
| `~/.config/.gsd-keyboard.settings-ported` | budgie: void<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>phosh: alpine |
| `~/.config/Kvantum` | cinnamon: manjaro<br>i3: cachyos<br>xfce: manjaro |
| `~/.config/Thunar` | sway: endeavouros<br>xfce: alpine, arch, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.config/Trolltech.conf` | plasma: gentoo, slackware |
| `~/.config/akonadi` | plasma: nixos, slackware, solus |
| `~/.config/akonadi-firstrunrc` | plasma: nixos, solus |
| `~/.config/akonadi_contacts_resource_0rc` | plasma: nixos, solus |
| `~/.config/akonadi_ical_resource_0rc` | plasma: nixos, solus |
| `~/.config/akonadi_indexing_agentrc` | plasma: nixos, solus |
| `~/.config/akonadi_maildir_resource_0rc` | plasma: nixos, solus |
| `~/.config/akregatorrc` | plasma: slackware |
| `~/.config/alacritty` | i3: cachyos |
| `~/.config/autostart-scripts` | plasma: slackware |
| `~/.config/autostart/firewall-applet.desktop` | i3: endeavouros<br>xfce: endeavouros |
| `~/.config/autostart/xcape.desktop` | xfce: manjaro |
| `~/.config/autostart/xfce-panel-workaround.desktop` | xfce: manjaro |
| `~/.config/autostart/xfce-pbw.sh` | xfce: manjaro |
| `~/.config/autostart/xfce4-clipman-plugin-autostart.desktop` | xfce: manjaro |
| `~/.config/autostart/xfce4-settings-helper-autostart.desktop` | xfce: manjaro |
| `~/.config/autostart/xfce4-tips-autostart.desktop` | xfce: manjaro |
| `~/.config/autostart/xfconf-migration-4.6.desktop` | xfce: manjaro |
| `~/.config/baloofilerc` | plasma: arch, endeavouros, gentoo, manjaro, nixos, solus, void |
| `~/.config/bluedevilglobalrc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, slackware, solus, void |
| `~/.config/budgie-desktop` | budgie: arch, endeavouros, solus |
| `~/.config/caja` | mate: alpine, arch, endeavouros, nixos, solus, void |
| `~/.config/caja-actions` | mate: arch, endeavouros |
| `~/.config/cinnamon` | cinnamon: arch, endeavouros, manjaro, nixos, void |
| `~/.config/cinnamon-session` | cinnamon: arch, endeavouros, manjaro, nixos, void |
| `~/.config/cosmic` | cosmic: arch |
| `~/.config/dconf` | budgie: arch, endeavouros, solus, void<br>cinnamon: arch, endeavouros, manjaro, nixos, void<br>cosmic: arch<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>i3: endeavouros<br>mate: alpine, arch, endeavouros, nixos, solus, void<br>phosh: alpine<br>plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void<br>sway: endeavouros<br>xfce: arch, endeavouros, gentoo, manjaro, nixos |
| `~/.config/dunst` | i3: cachyos, endeavouros |
| `~/.config/emaildefaults` | plasma: nixos, solus |
| `~/.config/emailidentities` | plasma: nixos, solus |
| `~/.config/environment.d` | xfce: solus |
| `~/.config/evolution` | cinnamon: arch, endeavouros, manjaro, nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>plasma: alpine |
| `~/.config/example.picom.conf` | i3: endeavouros |
| `~/.config/filemanager-actions` | mate: solus |
| `~/.config/fish` | gnome: cachyos<br>i3: cachyos<br>plasma: cachyos |
| `~/.config/fontconfig` | sway: endeavouros |
| `~/.config/foot` | sway: endeavouros |
| `~/.config/gammastep` | budgie: arch, endeavouros, solus |
| `~/.config/gconf` | plasma: slackware<br>xfce: slackware |
| `~/.config/glib-2.0` | lxqt: alpine<br>xfce: alpine, solus, void |
| `~/.config/gnome-initial-setup-done` | gnome: nixos, void |
| `~/.config/gnome-layout-switcher.conf` | gnome: manjaro |
| `~/.config/gnome-session` | budgie: arch, endeavouros, solus, void<br>gnome: alpine, void<br>phosh: alpine |
| `~/.config/goa-1.0` | cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>plasma: alpine |
| `~/.config/gtk-2.0` | xfce: manjaro |
| `~/.config/gtk-3.0` | budgie: arch, endeavouros, solus<br>cinnamon: nixos<br>gnome: arch, cachyos, endeavouros, manjaro, nixos, solus<br>gnome-flashback: arch<br>i3: cachyos, endeavouros<br>plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void<br>sway: endeavouros<br>xfce: gentoo, solus |
| `~/.config/gtk-4.0` | gnome: manjaro<br>i3: endeavouros<br>plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void<br>sway: endeavouros |
| `~/.config/gtklock` | sway: endeavouros |
| `~/.config/gtkrc` | plasma: gentoo, slackware |
| `~/.config/gtkrc-2.0` | plasma: gentoo, slackware |
| `~/.config/gwenviewrc` | plasma: slackware |
| `~/.config/hexchat` | cinnamon: manjaro |
| `~/.config/i3` | i3: arch, cachyos, endeavouros |
| `~/.config/ibus` | budgie: void<br>cinnamon: arch, endeavouros, manjaro, nixos, void<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>phosh: alpine |
| `~/.config/kaccessrc` | plasma: arch, cachyos, endeavouros, manjaro, nixos, solus |
| `~/.config/kactivitymanagerd-statsrc` | plasma: cachyos, endeavouros, gentoo, nixos, slackware, solus, void |
| `~/.config/kactivitymanagerdrc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.config/kateschemarc` | plasma: slackware |
| `~/.config/kcminputrc` | plasma: slackware |
| `~/.config/kconf_updaterc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.config/kdeconnect` | plasma: slackware, solus<br>xfce: slackware |
| `~/.config/kded5rc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.config/kdedefaults` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus, void |
| `~/.config/kdeglobals` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, void |
| `~/.config/kglobalshortcutsrc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.config/khotkeysrc` | plasma: slackware |
| `~/.config/khtml` | plasma: slackware |
| `~/.config/klipperrc` | plasma: solus |
| `~/.config/kmail2rc` | plasma: slackware |
| `~/.config/kmixrc` | plasma: slackware |
| `~/.config/konquerorrc` | plasma: slackware |
| `~/.config/korgacrc` | plasma: slackware |
| `~/.config/krunnerrc` | plasma: slackware |
| `~/.config/kscreenlockerrc` | plasma: slackware |
| `~/.config/ksmserverrc` | plasma: arch, endeavouros, nixos, slackware |
| `~/.config/ksplashrc` | plasma: cachyos |
| `~/.config/ktimezonedrc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.config/kwinoutputconfig.json` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus, void |
| `~/.config/kwinrc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.config/kwinrulesrc` | plasma: slackware |
| `~/.config/kxkbrc` | plasma: slackware |
| `~/.config/libaccounts-glib` | plasma: alpine, arch, cachyos, endeavouros, manjaro, solus, void |
| `~/.config/lxpanel` | lxde: arch, void |
| `~/.config/lxqt` | lxqt: alpine, arch, endeavouros, void |
| `~/.config/lxsession` | lxde: arch, void |
| `~/.config/menus` | cinnamon: arch, endeavouros, manjaro, nixos, void<br>mate: alpine, arch, endeavouros, nixos, solus, void |
| `~/.config/mimeapps.list` | cinnamon: manjaro<br>gnome: manjaro<br>xfce: manjaro |
| `~/.config/nano` | i3: endeavouros<br>sway: endeavouros |
| `~/.config/nemo` | cinnamon: arch, endeavouros, manjaro, nixos, void |
| `~/.config/nemo-compare.conf` | cinnamon: void |
| `~/.config/novabar` | xfce: solus |
| `~/.config/novadock` | xfce: solus |
| `~/.config/nwg-look` | i3: endeavouros |
| `~/.config/okularpartrc` | plasma: slackware |
| `~/.config/openbox` | lxde: arch, void |
| `~/.config/papirus-folders` | gnome: manjaro |
| `~/.config/pcmanfm` | lxde: arch, void |
| `~/.config/pcmanfm-qt` | lxqt: alpine, endeavouros, void |
| `~/.config/picom` | i3: cachyos |
| `~/.config/plasma-localerc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.config/plasma-org.kde.plasma.desktop-appletsrc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.config/plasma-welcomerc` | plasma: arch, cachyos, endeavouros, gentoo, manjaro, solus |
| `~/.config/plasmashellrc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.config/polybar` | i3: cachyos |
| `~/.config/powerdevilrc` | plasma: slackware |
| `~/.config/powermanagementprofilesrc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, slackware, solus, void |
| `~/.config/pulse` | budgie: arch, endeavouros, solus<br>cinnamon: arch, endeavouros, manjaro, nixos<br>enlightenment: arch<br>gnome: alpine, arch, endeavouros, manjaro, solus<br>gnome-flashback: arch<br>lxqt: arch, endeavouros<br>mate: nixos<br>phosh: alpine<br>plasma: alpine, arch, endeavouros, manjaro, slackware, solus<br>xfce: slackware, solus |
| `~/.config/qt5ct` | cinnamon: manjaro<br>cosmic: arch<br>gnome: manjaro<br>i3: cachyos<br>sway: endeavouros<br>xfce: manjaro |
| `~/.config/qt6ct` | cinnamon: manjaro<br>cosmic: arch<br>gnome: manjaro<br>sway: endeavouros |
| `~/.config/rofi` | i3: cachyos, endeavouros<br>sway: endeavouros |
| `~/.config/session` | plasma: arch, endeavouros, nixos, slackware |
| `~/.config/specialmailcollectionsrc` | plasma: nixos, solus |
| `~/.config/spectaclerc` | plasma: alpine, slackware |
| `~/.config/swappy` | sway: endeavouros |
| `~/.config/sway` | sway: endeavouros |
| `~/.config/swaync` | sway: endeavouros |
| `~/.config/swayosd` | sway: endeavouros |
| `~/.config/systemd` | budgie: endeavouros<br>cinnamon: endeavouros<br>gnome: endeavouros<br>i3: endeavouros<br>lxqt: endeavouros<br>mate: endeavouros<br>plasma: endeavouros<br>sway: endeavouros<br>xfce: endeavouros |
| `~/.config/user-dirs.dirs` | budgie: arch, endeavouros, solus<br>cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: void<br>lxqt: alpine, arch, endeavouros, void<br>mate: nixos, solus<br>plasma: alpine, arch, endeavouros, manjaro, nixos, slackware, solus, void<br>xfce: gentoo, nixos, slackware, solus, void |
| `~/.config/user-dirs.locale` | budgie: arch, endeavouros, solus<br>cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: void<br>lxqt: alpine, arch, endeavouros, void<br>mate: nixos, solus<br>plasma: alpine, arch, endeavouros, manjaro, nixos, slackware, solus, void<br>xfce: gentoo, nixos, slackware, solus, void |
| `~/.config/vivaldi` | cinnamon: manjaro |
| `~/.config/vlc` | xfce: manjaro |
| `~/.config/volumeicon` | xfce: manjaro |
| `~/.config/waybar` | sway: endeavouros |
| `~/.config/webengineurlinterceptoradblockrc` | plasma: slackware |
| `~/.config/xdg-terminals.list` | gnome: manjaro |
| `~/.config/xfce4` | i3: endeavouros<br>xfce: alpine, arch, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.config/xsettingsd` | i3: endeavouros<br>plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.dbus` | budgie: void<br>cinnamon: void<br>lxde: void<br>lxqt: alpine, void<br>mate: alpine, void<br>xfce: alpine, void |
| `~/.dir_colors` | cinnamon: manjaro<br>gnome: manjaro<br>plasma: manjaro<br>xfce: manjaro |
| `~/.e` | enlightenment: arch |
| `~/.e-log.log` | enlightenment: arch |
| `~/.e-log.log.old` | enlightenment: arch |
| `~/.elementary` | enlightenment: arch |
| `~/.face` | xfce: endeavouros |
| `~/.fehbg` | i3: cachyos |
| `~/.gdbinit` | budgie: solus<br>gnome: solus<br>mate: solus<br>plasma: solus<br>xfce: solus |
| `~/.gnupg` | xfce: arch, endeavouros, gentoo, manjaro, slackware, solus, void |
| `~/.gtkrc-2.0` | i3: cachyos<br>plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void<br>sway: endeavouros |
| `~/.gtkrc-2.0.mine` | i3: endeavouros |
| `~/.hplip` | plasma: slackware<br>xfce: slackware |
| `~/.icons` | i3: endeavouros<br>sway: endeavouros |
| `~/.inputrc` | budgie: void<br>cinnamon: void<br>gnome: void<br>lxde: void<br>lxqt: void<br>mate: void<br>plasma: void<br>sway: void<br>xfce: void |
| `~/.kde` | plasma: slackware |
| `~/.local/bin` | sway: endeavouros |
| `~/.local/share/Trash` | budgie: arch, endeavouros, solus, void<br>plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus, void |
| `~/.local/share/akonadi` | plasma: nixos, solus |
| `~/.local/share/akonadi_maildir_resource_0` | plasma: nixos |
| `~/.local/share/akonadi_migration_agent` | plasma: nixos, solus |
| `~/.local/share/applications` | budgie: arch, endeavouros, solus, void<br>cinnamon: manjaro<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: arch, void<br>phosh: alpine |
| `~/.local/share/apps` | plasma: nixos, solus |
| `~/.local/share/baloo` | plasma: arch, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.local/share/cinnamon` | cinnamon: arch, endeavouros, manjaro, nixos, void |
| `~/.local/share/contacts` | plasma: nixos, solus |
| `~/.local/share/evolution` | cinnamon: arch, endeavouros, manjaro, nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>plasma: alpine |
| `~/.local/share/fonts` | i3: cachyos |
| `~/.local/share/gnome-settings-daemon` | budgie: void<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>phosh: alpine |
| `~/.local/share/gnome-shell` | gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void |
| `~/.local/share/gsettings-data-convert` | plasma: slackware<br>xfce: slackware |
| `~/.local/share/gvfs-metadata` | budgie: arch, endeavouros, solus<br>cinnamon: arch, endeavouros, manjaro, nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxqt: alpine<br>mate: alpine, arch, endeavouros, solus<br>phosh: alpine<br>plasma: alpine<br>xfce: alpine, solus |
| `~/.local/share/icc` | cinnamon: arch, endeavouros, manjaro, nixos, void<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void |
| `~/.local/share/kactivitymanagerd` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/.local/share/kded5` | plasma: slackware |
| `~/.local/share/keyrings` | cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>mate: alpine, nixos, solus<br>phosh: alpine<br>xfce: nixos |
| `~/.local/share/klipper` | plasma: cachyos, endeavouros, gentoo, nixos, solus, void |
| `~/.local/share/krunnerstaterc` | plasma: slackware |
| `~/.local/share/kscreen` | plasma: slackware |
| `~/.local/share/kwalletd` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus |
| `~/.local/share/local-mail` | plasma: nixos, solus |
| `~/.local/share/nemo` | cinnamon: arch, endeavouros, manjaro, nixos, void |
| `~/.local/share/novadock` | xfce: solus |
| `~/.local/share/nwg-look` | i3: endeavouros<br>sway: endeavouros |
| `~/.local/share/recently-used.xbel` | mate: alpine, arch, endeavouros, nixos, void |
| `~/.local/share/rofi` | i3: endeavouros |
| `~/.local/share/sounds` | budgie: arch, endeavouros, solus, void<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>phosh: alpine |
| `~/.local/share/user-places.xbel` | plasma: cachyos, endeavouros, gentoo, nixos, slackware, solus, void |
| `~/.local/share/user-places.xbel.bak` | plasma: cachyos, endeavouros, gentoo, nixos, slackware, solus, void |
| `~/.local/share/user-places.xbel.tbcache` | plasma: cachyos, endeavouros, gentoo, nixos, slackware, solus, void |
| `~/.local/share/zeitgeist` | budgie: solus<br>gnome: void |
| `~/.local/state/UserFeedback.org.kde.discover` | plasma: arch, cachyos, endeavouros, manjaro, solus |
| `~/.local/state/UserFeedback.org.kde.plasma-welcome` | plasma: arch, cachyos, endeavouros, manjaro, solus |
| `~/.local/state/UserFeedback.org.kde.plasmashell` | plasma: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void |
| `~/.local/state/cosmic` | cosmic: arch |
| `~/.local/state/cosmic-comp` | cosmic: arch |
| `~/.local/state/discoverstaterc` | plasma: arch, cachyos, endeavouros, manjaro, solus |
| `~/.local/state/kactivitymanagerdstaterc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus, void |
| `~/.local/state/kalendaracstaterc` | plasma: solus |
| `~/.local/state/kglobalshortcutsstaterc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus, void |
| `~/.local/state/kickerstaterc` | plasma: cachyos, endeavouros, gentoo, nixos, solus, void |
| `~/.local/state/plasmasessionrestorestaterc` | plasma: arch, endeavouros |
| `~/.local/state/plasmashellstaterc` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus, void |
| `~/.local/state/pop-launcher` | cosmic: arch |
| `~/.local/state/wireplumber` | budgie: arch, endeavouros, solus<br>cinnamon: arch, endeavouros, manjaro, nixos<br>cosmic: arch<br>enlightenment: arch<br>gnome: arch, endeavouros, manjaro, nixos, solus<br>gnome-flashback: arch<br>lxqt: arch, endeavouros<br>mate: nixos<br>plasma: arch, endeavouros, manjaro, nixos, solus<br>xfce: solus |
| `~/.notify-osd` | i3: cachyos |
| `~/.profile` | budgie: solus<br>gnome: solus<br>i3: cachyos, endeavouros<br>mate: solus<br>plasma: solus<br>sway: endeavouros<br>xfce: manjaro, solus |
| `~/.screenrc` | plasma: slackware<br>xfce: slackware |
| `~/.ssh` | xfce: gentoo, nixos, slackware |
| `~/.var/app/com.google.Chrome` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus |
| `~/.var/app/com.google.ChromeDev` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus |
| `~/.var/app/com.microsoft.Edge` | plasma: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus |
| `~/.var/app/io.github.ungoogled_software.ungoogled_chromium` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus |
| `~/.var/app/io.gitlab.librewolf-community` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus |
| `~/.var/app/net.waterfox.waterfox` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus |
| `~/.var/app/org.chromium.Chromium` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus |
| `~/.var/app/org.mozilla.firefox` | plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, solus |
| `~/.xinitrc` | cinnamon: manjaro<br>gnome: manjaro<br>i3: cachyos<br>plasma: manjaro<br>xfce: manjaro |
| `~/.xprofile` | budgie: solus<br>gnome: solus<br>mate: solus<br>plasma: solus<br>xfce: solus |
| `~/.xsession` | gnome: alpine<br>lxqt: alpine<br>mate: alpine<br>phosh: alpine<br>plasma: alpine<br>sway: alpine<br>xfce: alpine |
| `~/.xsession-errors` | budgie: void<br>cinnamon: arch, endeavouros, manjaro, void<br>enlightenment: arch<br>gnome-flashback: arch<br>i3: arch, cachyos, endeavouros<br>lxde: arch, void<br>lxqt: alpine, arch, endeavouros, void<br>mate: alpine, arch, endeavouros, solus, void<br>openbox: arch<br>windowmaker: arch<br>xfce: alpine, arch, endeavouros, manjaro, solus, void |
| `~/.xsession-errors.old` | budgie: void<br>cinnamon: arch, endeavouros, manjaro, void<br>enlightenment: arch<br>gnome-flashback: arch<br>i3: arch, cachyos, endeavouros<br>lxde: arch, void<br>lxqt: alpine, arch, endeavouros, void<br>mate: alpine, arch, endeavouros, solus, void<br>openbox: arch<br>windowmaker: arch<br>xfce: alpine, arch, endeavouros, manjaro, solus, void |
| `~/.zprofile` | cinnamon: manjaro<br>gnome: manjaro<br>plasma: manjaro<br>xfce: manjaro |
| `~/.zshrc` | cinnamon: manjaro<br>gnome: manjaro<br>i3: cachyos<br>plasma: manjaro<br>xfce: manjaro |
| `~/Desktop` | budgie: arch, endeavouros, solus<br>cinnamon: arch, endeavouros, manjaro, nixos, void<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: arch, void<br>lxqt: alpine, arch, endeavouros, void<br>mate: alpine, arch, endeavouros, nixos, solus, void<br>plasma: alpine, arch, cachyos, endeavouros, gentoo, manjaro, nixos, slackware, solus, void<br>xfce: alpine, arch, endeavouros, gentoo, manjaro, nixos, slackware, solus, void |
| `~/Documents` | budgie: arch, endeavouros, solus<br>cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: void<br>lxqt: alpine, arch, endeavouros, void<br>mate: nixos, solus<br>plasma: alpine, arch, endeavouros, manjaro, nixos, slackware, solus, void<br>xfce: gentoo, nixos, slackware, solus, void |
| `~/Downloads` | budgie: arch, endeavouros, solus<br>cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: void<br>lxqt: alpine, arch, endeavouros, void<br>mate: nixos, solus<br>plasma: alpine, arch, endeavouros, manjaro, nixos, slackware, solus, void<br>xfce: gentoo, nixos, slackware, solus, void |
| `~/GNUstep` | windowmaker: arch |
| `~/Music` | budgie: arch, endeavouros, solus<br>cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: void<br>lxqt: alpine, arch, endeavouros, void<br>mate: nixos, solus<br>plasma: alpine, arch, endeavouros, manjaro, nixos, slackware, solus, void<br>xfce: gentoo, nixos, slackware, solus, void |
| `~/Pictures` | budgie: arch, endeavouros, solus<br>cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: void<br>lxqt: alpine, arch, endeavouros, void<br>mate: nixos, solus<br>plasma: alpine, arch, endeavouros, manjaro, nixos, slackware, solus, void<br>xfce: gentoo, nixos, slackware, solus, void |
| `~/Projects` | budgie: arch, endeavouros, solus<br>cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: void<br>lxqt: alpine, arch, endeavouros, void<br>mate: nixos, solus<br>plasma: alpine, arch, endeavouros, manjaro, nixos, solus, void<br>xfce: gentoo, nixos, solus, void |
| `~/Public` | budgie: arch, endeavouros, solus<br>cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: void<br>lxqt: alpine, arch, endeavouros, void<br>mate: nixos, solus<br>plasma: alpine, arch, endeavouros, manjaro, nixos, slackware, solus, void<br>xfce: gentoo, nixos, slackware, solus, void |
| `~/Templates` | budgie: arch, endeavouros, solus<br>cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: void<br>lxqt: alpine, arch, endeavouros, void<br>mate: nixos, solus<br>plasma: alpine, arch, endeavouros, manjaro, nixos, slackware, solus, void<br>xfce: gentoo, nixos, slackware, solus, void |
| `~/Videos` | budgie: arch, endeavouros, solus<br>cinnamon: nixos<br>gnome: alpine, arch, cachyos, endeavouros, manjaro, nixos, solus, void<br>gnome-flashback: arch<br>lxde: void<br>lxqt: alpine, arch, endeavouros, void<br>mate: nixos, solus<br>plasma: alpine, arch, endeavouros, manjaro, nixos, slackware, solus, void<br>xfce: gentoo, nixos, slackware, solus, void |
| `~/packages-AUR.txt` | sway: endeavouros |
| `~/packages-repository.txt` | sway: endeavouros |
| `~/set_once.sh` | i3: endeavouros<br>sway: endeavouros |
| `~/xed.dconf` | i3: endeavouros<br>sway: endeavouros |
