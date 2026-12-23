# What Homebrew packages leave on Linux (2026-12-23)

The same measure as in [FINDINGS.md](FINDINGS.md), for Homebrew, which Bazzite
ships for command-line tools. Of its 8468 packages for Linux, 7185 have a
command. They were tried from the most installed down, for one night:
**3139 were measured**. 12 more could not be installed (9 are for macOS only,
3 conflict with a package of the image). The others were not reached.

Every result: [`tables/homebrew.md`](tables/homebrew.md). Raw results:
`data/raw-results-homebrew-2026-12-23.tar.gz`.

## What it shows

| After `brew uninstall` | Packages | Share |
|---|---|---|
| Something of its own in the hidden folders of the home | 517 | 16 % |
| The same, only seen during Homebrew's own test | 167 | 5 % |
| Files left in plain sight in the home | 90 | 3 % |
| Something in Homebrew's folder | 425 | 14 % |
| Nothing at all | 2083 | 66 % |

1. **Two packages out of three leave nothing.** Command-line tools write much
   less than apps with a window (53 to 55 % of those leave a folder). Popular
   ones leave more: 26 % of the first 500 write in the home, against 20 %
   after the first 1500.
2. **Homebrew never touches the home**, like every other package manager. The
   biggest folders are `~/.config/nak` (2 GB, probably a file with holes),
   `~/cache` of rattler-build (439 MB) and `~/.julia` of juliaup (374 MB).
3. **The definitions of the other distributions work here.** 36 packages leave
   something of their own both here and as a Debian, Fedora or Arch package of
   the same name: 27 leave exactly the same places as on one of them, 34 have
   some in common. It is a small sample, as the other surveys looked at apps
   with a menu entry. So an app is gone only if it is gone from Homebrew
   **too**: a plumeau that ignores Homebrew would call the settings of a
   `neovim` installed with brew a leftover. The "no command in the `PATH`"
   test of the [app definitions](../../docs/app-definitions.md) protects
   from that only if plumeau's `PATH` has Homebrew's folder: to check on
   Bazzite, above all for the window, started from the menu.
4. **The name tells the owner more often than for apps, not always**: 130 of
   650 places (20 %) have a name unrelated to the package. 222 of the 517
   packages leave everything outside `~/.config`, `~/.cache` and `~/.local`.
5. **Files in plain sight are the user's to judge.** A server started without
   options puts its data where it is started: `~/dump.rdb` (Redis, Valkey),
   `~/default.etcd`, `~/navidrome.db`, `~/pb_data` (PocketBase). Many others
   are results (`~/a.out`). plumeau should not propose them: only their
   place would tell, and it depends on where the command was started.

## What stays in Homebrew's folder

Homebrew lives in `/home/linuxbrew/.linuxbrew`. It belongs to the user, so
nothing there needs administrator rights.

- **Configuration files stay in `etc`** (336 packages), even untouched ones,
  where rpm and pacman remove those. They come from the package or from a
  dependency removed with it: `etc/clang` (LLVM), `etc/openssl@3`,
  `etc/odbc.ini`, `etc/php`.
- **Data and logs stay in `var`** (145 packages): the databases of MySQL
  (196 MB when empty), MariaDB and PostgreSQL (`var/postgresql@17`), Grafana's
  `var/lib/grafana`. **This is the user's data: caution `high`.** Of the 199
  packages with a service, 135 leave something.
- **Homebrew says so, once and in part.** `brew uninstall` prints a warning
  with the files it kept, but it named only 199 of the 630 places
  found in `etc`. For Redis it names `redis-sentinel.conf` and not `redis.conf`,
  which is left too. It says nothing of `var`.
- **The origin is lost with the package.** While a package is installed, its
  folder has a copy of its configuration files (`.bottle/etc`). After the
  removal nothing says where `etc/pool.conf` came from (FreeTDS, a dependency
  of PHP). A Homebrew plugin can tell that no installed package has such a
  file, so propose it as `uncertain`, origin unknown (safety rule 4).
- The rest is indexes made at install time (`share/mime`, `gschemas.compiled`,
  icons) and compiled Python files (`__pycache__`).
- Not counted: `~/.cache/Homebrew`, the downloads of Homebrew itself, which
  `brew cleanup` empties.

## Shared places

Found in packages that have nothing else in common, to add to the list of
[FINDINGS-lang.md](FINDINGS-lang.md#shared-places-to-add-to-the-exclusion-list),
which has most of them already (`~/.npm`, `~/.config/go`, `~/.rustup`,
`~/.config/configstore`, `~/.cache/snowflake`, `~/.cache/goimports`):

- The user's own: `~/.lesshst` (history of `less`, 19 packages show their help
  with it), `~/.profile`, `~/.bashrc` (rustup, swiftly, opam and elan add lines
  to them), `~/.aws`.
- Libraries and families: `~/.local/state/gh` (the library of GitHub's `gh`,
  12 packages), `~/.dotnet` and `~/.local/share/NuGet`, `~/.m2`,
  `~/.erlang.cookie`, `~/.config/io.datasette.llm`.

## How it was measured

`survey_brew.py`, one fresh container per package, as a user who owns
Homebrew's folder and cannot become root:

1. install the package, list the home;
2. start each of its commands (6 at most) in a terminal, with `--help` then with
   nothing, 10 seconds at most, then its service for 15 seconds;
3. run the test that Homebrew has for the package, a short real use. It has a
   home of its own, listed apart: a place that the test itself names
   (`*` in the table) may have been written by the test;
4. `brew uninstall`, `brew autoremove`, and list again.

**Check.** 57 packages with few dependencies were drawn at random and measured
again in an image without the common libraries. 54 left the same places in the home
and 56 during the test: the differences are `~/.lesshst`, written or not
depending on the moment `less` is stopped, and a random name. In Homebrew's
folder, 37 gave the same places: the others left more, from the common
libraries (see the limits).

## Limits

- **One start, nobody using the tool**: no login, no real project. A tool that
  writes only when it is used for real is counted as leaving nothing.
- **Homebrew's folder is underestimated.** 94 common libraries were in the
  image from the start, so what they leave when they go is not
  seen: `etc/openssl@4`, `etc/ca-certificates`, `lib/node_modules` (npm, after
  Node). These libraries themselves were measured in an image without them.
- **The biggest packages come last**: those with many dependencies were put
  after the light ones, and most were not reached.
- 146 of Homebrew's tests failed and 28 were stopped after 3 minutes, often
  because the network or the kernel of the container is not a normal one.
  For 251 packages (8 %), every command ended with an error.
- No `systemd`: services were started by hand, with the command that
  `brew services` would use.

## Running it again

```sh
./survey_brew.py list --top 3000 > out/brew.txt
./survey_brew.py run $(cat out/brew.txt) --jobs 9 --skip-done \
    --preinstall data/homebrew-common-packages.txt
./survey_brew.py report
./survey_brew.py cleanup
```

About 100 packages every ten minutes on 4 processors. Homebrew itself takes most of
the time. With 14 to 16 at a time, the test machine restarted twice.
