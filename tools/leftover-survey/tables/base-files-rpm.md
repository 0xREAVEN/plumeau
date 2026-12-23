# Home folder of a new system, rpm family

Written by `base_files_rpm.py report`; see [BASE-FILES-RPM.md](../BASE-FILES-RPM.md).
"new user": there as soon as the account exists (`/etc/skel`); "session": created
by the first two sessions. `bazzite-kde-vm` is the virtual machine.

| Place | bazzite-gnome | bazzite-kde-vm | bazzite-kde | fedora-kde | fedora-workstation | kinoite | opensuse-gnome | opensuse-kde | silverblue |
|---|---|---|---|---|---|---|---|---|---|
| `~/.bash_logout` | new user | new user | new user | new user | new user | new user |  |  | new user |
| `~/.bash_profile` | new user | new user | new user | new user | new user | new user |  |  | new user |
| `~/.bashrc` | new user | new user | new user | new user | new user | new user | new user | new user | new user |
| `~/.cache/abrt` |  |  |  | session |  |  |  |  |  |
| `~/.cache/akonadi_ical_resource_0` |  |  |  | session |  |  |  |  |  |
| `~/.cache/discover` |  |  |  | session |  | session |  |  |  |
| `~/.cache/event-sound-cache.tdb.0144fa6220a249b081890ba61a3cd019.x86_64-redhat-linux-gnu` |  |  | session |  |  |  |  |  |  |
| `~/.cache/event-sound-cache.tdb.bb79b789100545158cd67ee44cb8e2d8.x86_64-redhat-linux-gnu` |  | session |  |  |  |  |  |  |  |
| `~/.cache/event-sound-cache.tdb.fedora-kde.x86_64-redhat-linux-gnu` |  |  |  | session |  |  |  |  |  |
| `~/.cache/event-sound-cache.tdb.kinoite.x86_64-redhat-linux-gnu` |  |  |  |  |  | session |  |  |  |
| `~/.cache/evolution` | session |  |  |  | session |  | session |  | session |
| `~/.cache/flatpak` |  |  |  | session | session | session | session | session | session |
| `~/.cache/fontconfig` |  |  |  |  |  | session | session | session | session |
| `~/.cache/glow` |  | session | session |  |  |  |  |  |  |
| `~/.cache/gnome-software` |  |  |  |  | session |  | session |  | session |
| `~/.cache/gsconnect` | session |  |  |  |  |  |  |  |  |
| `~/.cache/gstreamer-1.0` | session |  |  |  | session |  | session |  | session |
| `~/.cache/gtk-4.0` |  | session | session |  |  |  |  | session |  |
| `~/.cache/ibus` | session |  |  |  | session |  | session |  | session |
| `~/.cache/kcrash-metadata` |  |  |  | session |  | session |  | session |  |
| `~/.cache/KDE` |  |  |  | session |  | session |  |  |  |
| `~/.cache/ksplash` |  |  | session | session |  | session |  | session |  |
| `~/.cache/ksycoca6_en-POSIX_HeqWNl0Oq6d7Sb_LJC+BxVu4aq0=` |  |  |  | session |  |  |  | session |  |
| `~/.cache/ksycoca6_en-POSIX_JClIkIv5XR20izSA+GIOPstUk0c=` |  | session | session |  |  | session |  |  |  |
| `~/.cache/kwin` |  | session |  |  |  |  |  |  |  |
| `~/.cache/kwinsession.kcache` |  | session | session | session |  | session |  | session |  |
| `~/.cache/mesa_shader_cache` | session | session | session | session | session | session | session | session | session |
| `~/.cache/obexd` |  | session | session | session |  | session |  | session |  |
| `~/.cache/plasma-keyboard` |  | session | session | session |  | session |  |  |  |
| `~/.cache/plasmashell` |  | session | session | session |  | session |  | session |  |
| `~/.cache/polkit-kde-authentication-agent-1` |  |  | session | session |  | session |  | session |  |
| `~/.cache/tracker3` | session |  |  |  | session |  | session |  | session |
| `~/.cache/xwaylandvideobridge` |  |  |  | session |  | session |  | session |  |
| `~/.config/.gsd-keyboard.settings-ported` | session |  |  |  | session |  | session |  | session |
| `~/.config/abrt` |  |  |  | session |  |  |  |  |  |
| `~/.config/akonadi` |  |  |  | session |  |  |  | session |  |
| `~/.config/akonadi-firstrunrc` |  |  |  | session |  |  |  |  |  |
| `~/.config/akonadi_contacts_resource_0rc` |  |  |  | session |  |  |  |  |  |
| `~/.config/akonadi_ical_resource_0rc` |  |  |  | session |  |  |  |  |  |
| `~/.config/akonadi_indexing_agentrc` |  |  |  | session |  |  |  |  |  |
| `~/.config/akonadi_maildir_resource_0rc` |  |  |  | session |  |  |  |  |  |
| `~/.config/akonadi_snooze_agentrc` |  |  |  | session |  |  |  |  |  |
| `~/.config/autostart/bazzite-portal.desktop` | new user | new user | new user |  |  |  |  |  |  |
| `~/.config/autostart/steam.desktop` | new user | new user | new user |  |  |  |  |  |  |
| `~/.config/baloofilerc` |  | session | session | session |  | session |  | session |  |
| `~/.config/bluedevilglobalrc` |  |  | session | session |  | session |  | session |  |
| `~/.config/dconf` | session | session | session | session | session | session | session | session | session |
| `~/.config/emaildefaults` |  |  |  | session |  |  |  |  |  |
| `~/.config/emailidentities` |  |  |  | session |  |  |  |  |  |
| `~/.config/evolution` | session |  |  |  | session |  | session |  | session |
| `~/.config/glow` |  | session | session |  |  |  |  |  |  |
| `~/.config/gnome-initial-setup-done` | new user |  |  |  | session |  |  |  | session |
| `~/.config/goa-1.0` | session |  |  |  | session |  | session |  | session |
| `~/.config/gsconnect` | session |  |  |  |  |  |  |  |  |
| `~/.config/gtk-3.0` | session | session | session | session | session | session | session | session | session |
| `~/.config/gtk-4.0` |  | new user | new user | session |  | session |  | session |  |
| `~/.config/ibus` | session | session | session | session | session | session | session |  | session |
| `~/.config/kaccessrc` |  | session | session | session |  | session |  | session |  |
| `~/.config/kactivitymanagerd-statsrc` |  | session | session | session |  | session |  |  |  |
| `~/.config/kactivitymanagerdrc` |  | session | session | session |  | session |  | session |  |
| `~/.config/kconf_updaterc` |  | session | session | session |  | session |  | session |  |
| `~/.config/kdeconnect` |  | session | session | session |  | session |  |  |  |
| `~/.config/kded5rc` |  | session | session | session |  | session |  | session |  |
| `~/.config/kdedefaults` |  | session | session | session |  | session |  | session |  |
| `~/.config/kdeglobals` |  | session | session | session |  | session |  | session |  |
| `~/.config/kglobalshortcutsrc` |  | session | session | session |  | session |  | session |  |
| `~/.config/krunnerrc` |  |  |  |  |  |  |  | session |  |
| `~/.config/ktimezonedrc` |  | session | session | session |  | session |  | session |  |
| `~/.config/kwinoutputconfig.json` |  | session | session | session |  | session |  | session |  |
| `~/.config/kwinrc` |  | session | session | session |  | session |  | session |  |
| `~/.config/libaccounts-glib` |  | session | session | session |  | session |  | session |  |
| `~/.config/mimeapps.list` | session |  |  |  |  |  |  |  |  |
| `~/.config/mozc` | session |  |  |  |  |  |  |  |  |
| `~/.config/mozilla` | new user |  |  | new user | new user | new user |  |  | new user |
| `~/.config/plasma-localerc` |  | session | session | session |  | session |  | session |  |
| `~/.config/plasma-org.kde.plasma.desktop-appletsrc` |  | session | session | session |  | session |  | session |  |
| `~/.config/plasma-welcomerc` |  |  |  | session |  | session |  |  |  |
| `~/.config/plasmashellrc` |  | session | session | session |  | session |  | session |  |
| `~/.config/powermanagementprofilesrc` |  | session | session | session |  | session |  | session |  |
| `~/.config/pulse` | session | session | session | session | session | session | session | session | session |
| `~/.config/qtvirtualkeyboard` |  | session | session | session |  | session |  |  |  |
| `~/.config/specialmailcollectionsrc` |  |  |  | session |  |  |  |  |  |
| `~/.config/user-dirs.dirs` | session | session | session | session | session | session | session | session | session |
| `~/.config/user-dirs.locale` | session | session | session | session | session | session | session | session | session |
| `~/.config/user-tmpfiles.d` | new user | new user | new user |  |  |  |  |  |  |
| `~/.config/xsettingsd` |  | session | session | session |  | session |  | session |  |
| `~/.emacs` |  |  |  |  |  |  | new user | new user |  |
| `~/.gtkrc-2.0` |  | session | session | session |  | session |  | session |  |
| `~/.inputrc` |  |  |  |  |  |  | new user | new user |  |
| `~/.local/bin` |  |  |  |  |  |  | new user | new user |  |
| `~/.local/share/akonadi` |  |  |  | session |  |  |  |  |  |
| `~/.local/share/akonadi_migration_agent` |  |  |  | session |  |  |  |  |  |
| `~/.local/share/applications` | session |  |  |  | session |  | session |  | session |
| `~/.local/share/apps` |  |  |  | session |  |  |  |  |  |
| `~/.local/share/baloo` |  | session | session | session |  | session |  | session |  |
| `~/.local/share/bazzite` | session | session | session |  |  |  |  |  |  |
| `~/.local/share/contacts` |  |  |  | session |  |  |  |  |  |
| `~/.local/share/evolution` | session |  |  |  | session |  | session |  | session |
| `~/.local/share/flatpak` | session | session | session | session | session | session | session | session | session |
| `~/.local/share/fonts` |  |  |  |  |  |  | new user | new user |  |
| `~/.local/share/gnome-settings-daemon` | session |  |  |  | session |  | session |  | session |
| `~/.local/share/gnome-shell` | session |  |  |  | session |  | session |  | session |
| `~/.local/share/gvfs-metadata` | session |  |  |  | session |  | session |  | session |
| `~/.local/share/ibus-typing-booster` | session |  |  |  | session |  |  |  | session |
| `~/.local/share/icc` | session |  |  |  | session |  | session |  | session |
| `~/.local/share/kactivitymanagerd` |  | session | session | session |  | session |  | session |  |
| `~/.local/share/keyrings` |  |  |  |  |  |  | session |  |  |
| `~/.local/share/klipper` |  | session | session | session |  | session |  |  |  |
| `~/.local/share/krunnerstaterc` |  |  |  |  |  |  |  | session |  |
| `~/.local/share/kwalletd` |  | session | session | session |  | session |  | session |  |
| `~/.local/share/local-mail` |  |  |  | session |  |  |  |  |  |
| `~/.local/share/nautilus-python` | session |  |  |  |  |  |  |  |  |
| `~/.local/share/opensuse-welcome` |  |  |  |  |  |  | session | session |  |
| `~/.local/share/org.gnome.Ptyxis` | new user |  |  |  |  |  |  |  |  |
| `~/.local/share/plasmalogin` |  | session |  |  |  |  |  |  |  |
| `~/.local/share/sounds` | session |  |  |  | session |  | session |  | session |
| `~/.local/share/Steam` | session | session | session |  |  |  |  |  |  |
| `~/.local/share/Trash` |  | session | session | session |  | session |  | session |  |
| `~/.local/share/user-places.xbel` |  | session | session | session |  | session |  |  |  |
| `~/.local/share/user-places.xbel.bak` |  | session | session | session |  | session |  |  |  |
| `~/.local/share/user-places.xbel.tbcache` |  | session | session | session |  | session |  |  |  |
| `~/.local/state/discoverstaterc` |  |  |  | session |  | session |  |  |  |
| `~/.local/state/kactivitymanagerdstaterc` |  | session | session | session |  | session |  | session |  |
| `~/.local/state/kalendaracstaterc` |  |  |  | session |  |  |  |  |  |
| `~/.local/state/kglobalshortcutsstaterc` |  | session | session | session |  | session |  | session |  |
| `~/.local/state/kickerstaterc` |  |  | session | session |  | session |  |  |  |
| `~/.local/state/plasma` |  |  |  | session |  |  |  |  |  |
| `~/.local/state/plasmashellstaterc` |  | session | session | session |  | session |  | session |  |
| `~/.local/state/UserFeedback.org.kde.discover` |  |  |  | session |  | session |  |  |  |
| `~/.local/state/UserFeedback.org.kde.plasma-welcome` |  |  |  | session |  | session |  |  |  |
| `~/.local/state/UserFeedback.org.kde.plasmashell` |  | session | session | session |  | session |  | session |  |
| `~/.local/state/wireplumber` | session | session | session | session | session | session | session | session | session |
| `~/.profile` |  |  |  |  |  |  | new user | new user |  |
| `~/.steam` | session | session | session |  |  |  |  |  |  |
| `~/.steampath` | session | session | session |  |  |  |  |  |  |
| `~/.steampid` | session | session | session |  |  |  |  |  |  |
| `~/.var/app/com.google.Chrome` |  | session | session | session |  | session |  | session |  |
| `~/.var/app/com.google.ChromeDev` |  | session | session | session |  | session |  | session |  |
| `~/.var/app/com.microsoft.Edge` |  | session | session | session |  | session |  | session |  |
| `~/.var/app/com.ranfdev.DistroShelf` | new user |  |  |  |  |  |  |  |  |
| `~/.var/app/io.github.ungoogled_software.ungoogled_chromium` |  | session | session | session |  | session |  | session |  |
| `~/.var/app/io.gitlab.librewolf-community` |  | session | session | session |  | session |  | session |  |
| `~/.var/app/net.waterfox.waterfox` |  | session | session | session |  | session |  | session |  |
| `~/.var/app/org.chromium.Chromium` |  | session | session | session |  | session |  | session |  |
| `~/.var/app/org.mozilla.firefox` |  | session | session | session |  | session |  | session |  |
| `~/.var/app/org.virt_manager.virt-manager` | new user | new user | new user |  |  |  |  |  |  |
| `~/Desktop` | session | session | session | session | session | session | session | session | session |
| `~/Documents` | session | session | session | session | session | session | session | session | session |
| `~/Downloads` | session | session | session | session | session | session | session | session | session |
| `~/Music` | session | session | session | session | session | session | session | session | session |
| `~/Pictures` | session | session | session | session | session | session | session | session | session |
| `~/Projects` | session | session | session | session | session | session | session | session | session |
| `~/Public` | session | session | session | session | session | session | session | session | session |
| `~/Templates` | session | session | session | session | session | session | session | session | session |
| `~/Videos` | session | session | session | session | session | session | session | session | session |
