# What tools installed with pipx, npm, cargo and go leave (2026-12-23)

Developers also install command-line tools with the package manager of a
language, in their own folder, without administrator rights: `pipx install
black`, `npm install -g prettier`, `cargo install bottom`, `go install
github.com/junegunn/fzf@latest`. What do these tools leave once uninstalled?

3931 tools were installed, run and removed with `survey_lang.py`, each in a
fresh container. Every tool that left something is in `tables/lang-*.md`, the
raw results are in `data/` (see `data/README-lang.md`).

| | Measured | Left a place of its own | Left nothing (1) | Only printed errors |
|---|---|---|---|---|
| npm | 1412 | 271 (19 %) | 1100 (78 %) | 159 |
| pipx (PyPI) | 1522 | 137 (9 %) | 1337 (88 %) | 195 |
| cargo | 605 | 135 (22 %) | 424 (70 %) | 26 |
| go | 392 | 86 (22 %) | 295 (75 %) | 10 |

(1) Apart from what the package manager itself writes, see point 2. The tools
in neither column left only shared places.

## What this adds

1. **These tools leave less than apps with a window**: 9 to 22 % have a place of
   their own, against 53 to 55 % of the Debian, Fedora and Arch packages. Two
   reasons: many are linters or converters that keep nothing, and one start says
   little about a tool whose real work needs an account or a file. So these are
   minimums.
2. **What the package managers leave is much bigger.** Measured on 28 tools
   installed exactly as a user would. After uninstalling the tool, there remain:

   | | Remains | Size for one tool |
   |---|---|---|
   | npm | `~/.npm` (downloads and logs) | 3 to 198 MB |
   | pipx | `~/.cache/pip`, `~/.local/share/pipx/shared`, one log per command in `~/.local/state/pipx/log` | 16 to 34 MB |
   | cargo | `~/.cargo/registry` (sources of every dependency) | 31 to 159 MB |
   | go | `~/go/pkg/mod` (sources), `~/.cache/go-build`, `~/.config/go` | 85 to 843 MB |

   None of it belongs to one tool, and each manager has its own command to empty
   its cache (`npm cache clean --force`, `pip cache purge`, `go clean -cache
   -modcache`). plumeau should not offer these folders. go has no uninstall
   command at all: users delete the program by hand.
3. **A tool can be installed where plumeau does not look.** The app definitions
   say that an app is gone when none of its packages is installed and none of
   its commands is in the `PATH`. But `~/.cargo/bin`, `~/go/bin` and npm's folder
   are usually added to the `PATH` in `~/.bashrc`, which a window started from
   the menu never reads. With `bottom` installed by cargo, `plumeau-gtk` could
   believe it is gone and offer `~/.config/bottom`. **The check should also look
   in these folders**: `~/.local/bin`, `~/.cargo/bin`, `~/go/bin`,
   `~/.npm-global/bin`, and those of nvm and similar tools. This is a
   reasoning from the specification, not a bug seen: the code does not read the
   definitions yet.
4. **The same folder whatever the origin of the tool.** 26 of the 27 tools
   measured twice left the same places of their own; for cargo and go, one of
   the two was the Arch package. Biome, pnpm, uv, Bun, Deno and prek also use the
   same folder installed from Arch, npm or PyPI. So one definition per tool is
   enough, with its command.
5. **npm tools avoid the standard folders, Rust and Go tools use them.** Among
   the tools with a place of their own, 134 of 271 for npm (49 %) and 56 of 137
   for pipx (41 %) use only a folder directly in the home (`~/.expo`,
   `~/.postman`, `~/.prefect`), against 9 of 135 for cargo (7 %) and 26 of 86
   for go (30 %).
6. **AI assistants write in each other's folders.** 11 other npm and PyPI
   packages write in `~/.claude`, 4 in `~/.codex`, 7 in `~/.agents`: they add their
   instructions to assistants the user has. Such a folder does not prove that
   the assistant was installed, and holds the user's conversations.
7. **Some edit the user's own files.** broot, SeaweedFS, aliyun-cli and
   together add lines to `~/.bashrc` (broot also to `~/.bash_profile`), and
   argcomplete writes `~/.zshenv`. Uninstalling leaves the lines there.
   plumeau can only say so: it must never edit these files.
8. **Two start with the session.** `@ccpocket/bridge` leaves a service in
   `~/.config/systemd/user`, and Proton Mail Bridge an entry in
   `~/.config/autostart`, for a program that is gone.
9. **Some are big**: GitHub Copilot's npm package 843 MB in `~/.cache/copilot`,
   senpi 465 MB, whisper-ctranslate2 463 MB of models in
   `~/.cache/huggingface`, Playwright 368 MB of browsers in
   `~/.cache/ms-playwright`, choreographer 349 MB, Serverless 329 MB.
10. **A few are visible in the home**: `~/airflow` (Airflow's database and
    settings), `~/intel`, `~/pythainlp-data`, `~/tiny_logs`, `~/tui-journal`,
    `~/Git`. Some of these hold the user's work.

## Shared places to add to the exclusion list

None of these is in `tests/test_app_definitions.py` yet, except
`~/.cache/matplotlib` and `~/.config/matplotlib`. They are not added here, since
several surveys of the same night propose places: the cross-check should do it
once.

- Package managers: `~/.npm`, `~/.npm-global`, `~/.cache/node-gyp`,
  `~/.cache/pip`, `~/.local/share/pipx`, `~/.local/state/pipx`, `~/.cargo`,
  `~/.rustup`, `~/go`, `~/.cache/go-build`, `~/.config/go`, `~/.local/bin`.
- Libraries: `~/.config/configstore` (settings of 20 unrelated npm tools, one
  file each), `~/.config/simple-update-notifier`, `~/.cache/js-v8flags`,
  `~/.cache/swc-native-1000`, `~/.cache/update-informer-rs`,
  `~/.cache/huggingface`, `~/.cache/ms-playwright`, `~/.cache/puppeteer`,
  `~/.cache/Microsoft`, `~/.cache/python-entrypoints`, `~/.cache/snowflake`,
  `~/.cache/goimports`, `~/.jupyter`.
- The user's own: `~/.local/state/lesshst` (history of `less`, 16 tools open
  it), `~/.node_repl_history`, `~/.bash_completion`, `~/.agents`, `~/.claude`,
  `~/.codex`.

## How it was measured

These tools have no window and no menu entry. Each command (at most 3 per
package) runs in a terminal, inside a small project with a file for the usual
linters, with `--version`, `--help`, no argument, then `.`; the first command
also with up to 8 of the subcommands its help lists. A command is stopped after
10 seconds. Without the subcommands, `atuin` left nothing;
with them, `~/.atuin`.

cargo and go compile each tool, which took minutes each. So these tools are the
programs Arch Linux has already compiled, copied where cargo or go would put
them. 337 of the 605 Rust tools were matched to a crate and 200 of the 392 Go
tools to a module; the others were not matched by name, and some cannot be
installed this way (apps with a window among them).

## Limits

- **One start each, nobody using the tool**: no login, no real project.
- **Not every package.** npm and PyPI were stopped after the most popular ones
  (npm: 3 likely tools for 1 library that happens to have a command).
- **Some did not really run**: 390 of 3931 tools (10 %) only printed errors,
  often because they need an account or a server.
- **GitHub was unreachable on purpose**, so that unknown code could not reach
  it from the survey's network. Tools that download a program from there stopped
  early, and npm packages compiled their extension instead
  (`~/.cache/node-gyp` is therefore more frequent than on a real machine).
- **The disk was full for a few minutes.** The 229 tools measured around that
  time were measured again; 225 gave the same result, and the new one is kept.
- The biggest packages (PyTorch with its graphics card libraries, for instance)
  were stopped when the disk ran low: a few are in the `.failed` files.
- npm installs in `~/.npm-global` here, as its documentation advises. With nvm it
  is `~/.nvm`, not measured. `pip install --user` was not measured either:
  Debian and Fedora now refuse or discourage it in favour of pipx.

## Running it again

```sh
mkdir -p out && tar -xzf data/raw-results-lang-2026-12-23.tar.gz -C out lists
./survey_lang.py run npm out/lists/npm.json --first 100 --jobs 10 --no-cache \
    --block github.com --block api.github.com
./survey_lang.py run cargo out/lists/cargo-arch.json --arch --jobs 10
./survey_lang.py run go out/lists/p-go2.json --plain       # what go itself leaves
./survey_lang.py report npm
./survey_lang.py cleanup
```

Everything runs in containers, as a user that cannot become root. These are
thousands of packages written by strangers: do not run it outside of them.
