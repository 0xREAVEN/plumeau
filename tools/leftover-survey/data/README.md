# Raw results of the leftover survey

The evidence behind the numbers in `../FINDINGS.md`, kept here so that any
figure can be traced back to what was measured.

- `raw-results-2026-12-22.tar.gz`: one JSON file per app, as written by
  the scripts in `out/` (which git ignores). Measured from 2026-12-05 to
  2026-12-22 in containers, with a test user `tester`:
  - `results/`: 3455 Flatpak apps (`survey.py`);
  - `results-native/`: 1457 Arch packages, `results-deb/`: 2647 Debian 13
    packages, `results-rpm/`: 2004 Fedora packages (`survey_native.py`);
  - `results-snap/`: 967 snaps (`survey_snap.py`).
- `raw-results-flatpak-2026-12-23.tar.gz`: the Flatpaks of
  `../FINDINGS-flatpak-2026-12-23.md`. `results/`: 737 new Flathub apps, and
  874 earlier ones measured again, to unpack over the first archive;
  `results-flatpak-other/`: 1513 apps of other sources, named
  `<source>__<id>.json`.
- `raw-results-base-rpm-2026-12-23.tar.gz`: `results-base-rpm/`, what 8 new
  systems hold before any app (`base_files_rpm.py`), for
  `../BASE-FILES-RPM.md`. `bazzite-kde-vm.json` comes from the virtual machine.
- `raw-results-small-distros-2026-12-23.tar.gz`: 949 Solus, 1986 Slackware and
  252 AerynOS packages (`survey_small_distros.py`), for
  `../FINDINGS-small-distros.md`. `small-distros-apps.json`: the candidates of
  Solus and AerynOS; `solus-common-packages.txt` and
  `aerynos-base-packages.txt`: what their test systems hold.
- `raw-results-homebrew-2026-12-23.tar.gz`: `results-brew/`, the 3139 Homebrew
  packages of `../FINDINGS-homebrew.md` (`survey_brew.py`). `prefix` is what
  stayed in Homebrew's folder, where `~` stands for `/home/linuxbrew/.linuxbrew`;
  `test_home` is what Homebrew's own test wrote.
- `raw-results-nix-guix-2026-12-23.tar.gz`: `results-nix/`, 3379 Nix packages,
  and `results-guix/`, 988 Guix packages, of `../FINDINGS-nix-guix.md`
  (`survey_nix.py`). `nix-apps.json` and `guix-apps.json`: the packages with a
  menu entry and their folders in the store (`survey_nix_apps.py`).
- `raw-results-arch-2026-12-23.tar.xz`, for `../FINDINGS-arch.md`:
  `results-native-commands/`, 14168 official Arch packages without a menu
  entry; `results-aur/` and `results-aur-commands/`, 873 and 2356 AUR packages
  with and without one; `results-native-again/`, 1456 of the Arch apps of
  2026-12-22 measured again; `before-correction/`, the first measure of the
  packages measured twice that night.
- `raw-results-fedora-2026-12-23.tar.xz`: the packages of
  `../FINDINGS-fedora.md`. `results-rpm/`: 398 apps with a window, and 6
  earlier ones measured again; `results-rpm-commands/`: 11,818 packages without
  one (`survey_commands.py`). `fedora-commands-common-packages.txt`: what their
  image held from the start.
- `raw-results-debian-2026-12-23.tar.xz`: `results-deb-commands/`, the 15,197
  Debian packages without a window of `../FINDINGS-debian.md`
  (`survey_commands.py`). `not_config_files` is what stayed after `apt remove`
  and is not a configuration file listed by a package.
  `debian-commands-common-packages.txt`: what their image held from the start.
- `raw-results-gentoo-2026-12-23.tar.gz`: the 910 Gentoo packages of
  `../FINDINGS-gentoo.md` (`survey_gentoo.py`). `gentoo-common-packages.txt`:
  the packages their image held from the start.
- `raw-results-gnome-2026-12-23.tar.xz`: the 1779 GNOME Shell extensions of
  `../FINDINGS-gnome.md` (`survey_gnome.py`), 80 of them measured again for
  longer (`results-gnome-long/`), and the index of extensions.gnome.org that
  day. `settings` are the dconf keys left; `set_to_default` those with the
  default value of GNOME.
- `raw-results-devops-2026-12-23.tar.xz`, for `../FINDINGS-devops.md`:
  `results-devops/`, 254 DevOps and administration tools after a real use
  (`survey_devops.py`), and `results-services/`, 94 services (`survey_services.py`;
  `still_installed` is what `apt purge` did not remove; replaced by the next
  archive). `devops-popularity.json`: how much each tool is installed.
- `raw-results-devops-system-2026-12-23.tar.xz`, for `../FINDINGS-services.md`: the
  whole system before and after. `results-services/` (318 on Debian 13),
  `results-services-fedora/` (247 on Fedora 43), `results-devops-root/` (213 tools
  used as root), and `again/`, 40 services measured a second time.
- `raw-results-again-2026-12-23.tar.gz`: Debian, Fedora and Arch packages of
  the first archive measured a second time, because the first result was
  incomplete or did not say how the app ended (`results-deb-again/`,
  `results-rpm-again/`, `results-native-again/`; for Arch, the bigger
  `results-native-again/` of the Arch archive replaces it).
- `apps-across-formats.json`: which packages are the same app, for
  `../compare.py`. For each app and format: the version measured, then the
  names of the packages. `window`: apps with a window; `command`: the others.
- `app-package-map-2026-12-16.json`: which package was installed for each
  app ID, per distribution (`arch`, `deb`, `rpm`).
- `debian-common-packages.txt`: the 930 packages that at least 5 % of
  Debian's apps depend on, for `survey_native.py run --preinstall`;
  `fedora-common-packages.txt` and `arch-common-packages.txt`: the same.
  `homebrew-common-packages.txt`: the 94 that at least 2 % of the 3000 most
  installed Homebrew packages need.
  `arch-commands-common-packages.txt`: the 177 packages that at least 5 % of
  the Arch packages with commands need, for `survey_commands.py`.
- `raw-results-snap-2026-12-23.tar.xz`: `results-snap/`, the 4824 snaps with a
  window of `../FINDINGS-snap.md` (`survey_snap.py`).
- `snap-home-permissions.json`: the 64 snaps, of the 9807 in the store for a
  PC on 2026-12-22, that ask to write to given places of the home
  (`personal-files`), and these places.
- `base-files-debian.txt`: what a new user has in their home before any app, on
  28 systems of the Debian family (`survey_desktop.py base`). The tests refuse a
  definition that claims one of these paths. `raw-results-base-debian-2026-12-23.tar.gz`:
  `results-desktop/`, the full lists behind `../BASE-FILES-DEBIAN.md`.
- `base-files-others.txt`: the same for Arch, Alpine, Void, Solus, NixOS, Gentoo,
  Slackware and three distributions made from Arch (`base_files.py all base`).
  `raw-results-base-others-2026-12-23.tar.gz`: `base-files/`, the full lists
  behind `../BASE-FILES-OTHERS.md`.
- `SHA256SUMS`: checksums of every archive of this folder and of the package map
  (`sha256sum -c SHA256SUMS`). A test fails if an archive is missing from it.

To read them with the scripts:

```sh
mkdir -p out && tar -xzf data/raw-results-2026-12-22.tar.gz -C out
./survey.py report        # Markdown tables from out/
```

Each JSON file lists what the app left in the home folder after it was
started and removed (`leftovers`, with path and size), what its Flatpak
permissions declared (`declared`), and the end of its log. Results of
2026-12-22 add how the app ended (`exit_code`, null if it was still running)
and what stayed in the system folders (`system`).
