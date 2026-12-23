# What do snaps without a window leave?

Asked by Alexis on 2026-12-23: survey many more packages, in every format.
This is the part about snaps that have no window: command-line tools and
services. The snaps with a window are in
[FINDINGS.md](FINDINGS.md) and [FINDINGS-snap.md](FINDINGS-snap.md).

**Almost nothing in the home folder, unless the snap runs without a sandbox.**
As for the snaps with a window, what stays is the copy of the data that snapd
keeps for 31 days in `/var/lib/snapd/snapshots`.

## Results

3515 snaps had something to run: 3174 with at least one command, 341 with
services only. 3485 were measured. The 30 others did not install: a base or a
library that is no longer in the store, an install script or a service that
fails, a permission the store does not grant.

| | Measured | Left something of their own in the home | |
|---|---|---|---|
| With the sandbox ("strict") | 3254 | 33 | 1 % |
| Without it ("classic") | 231 | 76 | 33 % |

The list, with each place and the command that wrote it:
[tables/snap-commands.md](tables/snap-commands.md). Six more snaps left only
the empty `~/Public` and `~/Templates`, folders of the desktop.

1. **Classic snaps behave like ordinary packages.** They write where the
   program wants, and `snap remove` does not touch it: `~/.config/helix`,
   `~/.gradle`, `~/.rustup`, `~/.local/share/nvim`, or the three `JetBrains`
   folders, shared by eleven snaps (IntelliJ IDEA, PyCharm, CLion...). An app
   definition written for the package should serve for the snap too.
2. **On a real Ubuntu, strict snaps would leave even less.** This survey has no
   AppArmor (see the limits). Of the 33:
   - 7 ask for a hidden folder by name (the `personal-files` permission), such
     as `~/.enonic`, `~/.localxpose` or `~/.config/bitbucket`;
   - 5 write a visible folder, which the `home` permission allows:
     `~/AndroidSDK`, `~/GhettoRecorder`, `~/harpwise`, `~/AppsData` (two snaps);
   - 21 have no permission for what they wrote. AppArmor should refuse it.
3. **snapd kept a copy for every snap, but it is empty for most.** It is
   about 1 KB when there was no data. 465 copies hold something, 78 are over
   1 MB, 8 over 100 MB. The biggest is Flutter's, 2 GB: it downloads its tools
   into `~/snap/flutter` at the first start.
4. **Services keep their data in `/var/snap/<name>`, and it goes too.** 699
   snaps have a service, which was running in 519 of them; 320 had written
   data there. `snap remove` deleted that folder every time, and the data is
   in the same copy (Mastodon: 918 MB of data, a 289 MB copy).
5. **Some files belong to the user, not to the snap**: `~/.python_history`
   (three snaps), `~/.sqlite_history` (four), `~/.irb_history` and
   `~/.duckdb_history` hold what the user typed. `~/.erlang.cookie` is a
   password shared by all Erlang programs. They should never be offered for
   removal. They are not yet in the list of shared places
   (`tests/test_app_definitions.py`).

For a snap plugin this confirms the plan in FINDINGS.md: list the saved
copies, and leave the home folder to the app definitions.

## How it was measured

`survey_snap_commands.py` uses the containers of `survey_snap.py`. For each
snap, with a new user:

1. install it; snapd starts its services;
2. run each of its commands (at most 15) in a terminal, first alone, then with
   `--help`. A command that waits gets Ctrl-D after 20 seconds, then is
   stopped. If it showed nothing at all, it is started again for 60 seconds;
3. remove it, and compare the home with what it was before.

To run it again:

    ./survey_snap.py start --containers 10
    ./survey_snap_commands.py run --from-file names.txt --jobs 40 --skip-done
    ./survey_snap_commands.py report

The raw results are in `data/raw-results-snap-commands-2026-12-23.tar.gz`
(SHA-256 in `data/SHA256SUMS`); unpack it in `out/` to use `report`.

## Can it be trusted?

- **120 snaps drawn at random, among those that had left nothing of their own,
  were measured again: 119 gave the same places.** The other one, electerm,
  had been too slow to start.
- So the 232 snaps with a command that had shown nothing before it was stopped
  were measured again, with fewer at the same time and more time: 10 of them
  left a place more, such as `~/.config/obsidian` and `~/.julia`. These new
  results are the ones counted here.
- 27 snaps had not really started, because the survey itself stopped the
  user's D-Bus between two commands. Fixed, and measured again.
- Of the 108 snaps that had left something, 107 could be measured again and 96
  left the same places. The others mostly left fewer: on a busy machine a
  program can be stopped before it writes. So the table can miss some places.

## Limits

- **Nobody used the tools.** Most commands print their help and stop when
  given no argument. A tool that writes its settings at the first real use
  (`aws configure`, `helm repo add`) looks clean here. The 1 % and 33 % are
  minimums.
- Commands ran as an ordinary user. Those that ask for root stopped at once.
- About 200 snaps (6 %) could not start: many old ones lack a library, or call
  a Java they do not contain.
- No AppArmor in the container, and a rebuilt `snap-confine`: see the limits of
  the eighth batch in FINDINGS.md.
- What classic snaps write outside the home (`/etc`, `/var`) was not measured.
- Not measured: 430 snaps with nothing to run (libraries, themes, data), and
  about 2,500 that the store gave no details for, most of them published only
  as test versions (edge, beta, candidate).
