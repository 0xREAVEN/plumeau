# Raw results of the leftover survey

The evidence behind the numbers in `../FINDINGS.md`, kept here so that any
figure can be traced back to what was measured.

- `raw-results-2026-12-22.tar.gz`: one JSON file per app, as written by
  the scripts in `out/` (which git ignores). Measured from 2026-12-05 to
  2026-12-22 in containers, with a test user `tester`:
  - `results/`: 3455 Flatpak apps (`survey.py`);
  - `results-native/`: Arch packages, `results-deb/`: 2647 Debian 13
    packages, `results-rpm/`: 199 Fedora packages (`survey_native.py`).
- `app-package-map-2026-12-16.json`: which package was installed for each
  app ID, per distribution (`arch`, `deb`, `rpm`).
- `debian-common-packages.txt`: the 930 packages that at least 5 % of
  Debian's apps depend on, for `survey_native.py run --preinstall`.
- `SHA256SUMS`: checksums of the first two files (`sha256sum -c SHA256SUMS`).

To read them with the scripts:

```sh
mkdir -p out && tar -xzf data/raw-results-2026-12-22.tar.gz -C out
./survey.py report        # Markdown tables from out/
```

Each JSON file lists what the app left in the home folder after it was
started and removed (`leftovers`, with path and size), what its Flatpak
permissions declared (`declared`), and the end of its log. Results of
2026-12-22 add how the app ended (`exit_code`, null if it was still running)
and, for Debian, what stayed in the system folders (`system`).
