# Raw results of the language package managers (2026-12-23)

The evidence behind `../FINDINGS-lang.md`: `raw-results-lang-2026-12-23.tar.gz`.

- `results-npm/` (1412), `results-pipx/` (1522), `results-cargo/` (605) and
  `results-go/` (392): one JSON file per tool, written by `survey_lang.py run`.
  A `.failed` file is a tool that could not be measured, with the reason.
- `results-*-plain/`: the 28 tools installed exactly as a user would (`--plain`),
  to see what the package managers themselves leave.
- `lists/`: what was given to the script. `npm.json` and `pipx.json` are sorted
  by popularity and were not run to the end; `cargo-arch.json` and
  `go-arch.json` name the Arch package of each tool, and in `published` the
  crate or the Go module it comes from, when it was found.
  `cargo-cratesio.json` (every crate with a command, among the 60,000 most
  downloaded) and `go-modules.json` are for `survey_lang.py build`.

Where the lists come from: the monthly downloads of npm (ecosyste.ms and npm's
search), the 15,000 most downloaded packages of PyPI (hugovk's list, commands
read in each wheel), the database dump of crates.io, the package database of
Arch, Homebrew's number of installs, and GitHub stars for Go.

Each JSON file has the commands that were run and how they ended (`runs`, null
means stopped after 10 seconds), what they left in the home (`leftovers`), what was
there since the installation (`from_install`), the files edited in the home
(`edited`), what was written in the sample project (`in_project`), and the
programs still running after a command had ended (`still_running`).

To read them with the script, from the folder above:

```sh
mkdir -p out && tar -xzf data/raw-results-lang-2026-12-23.tar.gz -C out
./survey_lang.py report npm      # also pipx, cargo, go
```
