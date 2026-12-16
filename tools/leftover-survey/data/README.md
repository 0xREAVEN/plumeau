# Raw results of the leftover survey

The evidence behind the numbers in `../FINDINGS.md`, kept here so that any
figure can be traced back to what was measured.

- `raw-results-2026-12-16.tar.gz`: one JSON file per app, as written by
  the scripts in `out/` (which git ignores). Measured from 2026-12-05 to
  2026-12-16 in containers, with a test user `tester`:
  - `results/`: 935 Flatpak apps (`survey.py`);
  - `results-native/`: Arch packages, `results-deb/`: 161 Debian 13
    packages, `results-rpm/`: 199 Fedora packages (`survey_native.py`).
- `app-package-map-2026-12-16.json`: which package was installed for each
  app ID, per distribution (`arch`, `deb`, `rpm`).
- `SHA256SUMS`: checksums of both files (`sha256sum -c SHA256SUMS`).

To read them with the scripts:

```sh
mkdir -p out && tar -xzf data/raw-results-2026-12-16.tar.gz -C out
./survey.py report        # Markdown tables from out/
```

Each JSON file lists what the app left in the home folder after it was
started and removed (`leftovers`, with path and size), what its Flatpak
permissions declared (`declared`), and the end of its log.
