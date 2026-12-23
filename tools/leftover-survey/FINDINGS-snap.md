# What 4824 more snaps with a window leave (2026-12-23)

Same measure as the snaps of the [eighth batch](FINDINGS.md#eighth-batch-fedora-arch-and-snaps-2026-12-22),
on all the others: with those 967, **5791 snaps with a window** are now
measured, nearly all those that the store gives details for. The tools
without a window are in [SNAP-COMMANDS.md](SNAP-COMMANDS.md). Per-app table:
[tables/snap-2026-12-23.md](tables/snap-2026-12-23.md).

Of 4895 candidates, 71 could not be measured: about half need a KDE library
that is no longer in the store (`kde-frameworks-5-core18` mostly), the others
have nothing to start or do not install.

## Main results

1. **Snaps leave almost nothing in the home folder.** 192 of the 4812 snaps
   with the usual sandbox ("strict") left something of their own: 4 %, the
   same share as in the first 967. 6 of the 12 without sandbox ("classic") did.
2. **What they leave is mostly visible, among the user's own files.** 162 of
   these 192 wrote outside the hidden folders: 100 in `~/Documents`, 14 in
   `~/Pictures`, 6 in `~/Downloads`, others in a new folder at the top of the
   home (`~/Zimi`, `~/App`, `~/TunerStudioProjects`). The sandbox hides
   the hidden folders, not these.
3. **37 snaps drop loose files straight into `~/Documents`**, such as
   `user.hive`, `default.isar` or `GetStorage.gs`: the app's database, not a
   document. The names say nothing about the app, and different apps use the
   same one: seven snaps write `GetStorage.gs`, and removing it for one would
   erase the data of another. plumeau should never offer them.
4. **The copy kept by snapd is the real leftover, and Windows programs make
   it big.** `snap remove` kept a copy of the data for all 4824 snaps, in
   `/var/lib/snapd/snapshots`, for 31 days. Half are under 58 KB, 703 are over
   1 MB. But 325 snaps are Windows programs that run with Wine, and each has
   its own copy of an empty Windows: about 250 MB per snap, compressed, after
   a single start. They weigh 78 of the 84 GB of all the copies. The biggest,
   Vibe, is 1.5 GB.

   This confirms what a snap plugin should do: list the saved copies, with
   their size (`snap saved`).
5. **33 strict snaps left a hidden file or folder.** 13 have the permission to
   (`personal-files`), such as FBReader, Hugo or Xonotic. The other 20 would
   most likely be refused on a real Ubuntu: this survey has no AppArmor (see
   the limits).
6. **One snap creates the folders of other apps**: Passy, a password manager,
   creates `~/.mozilla` and the folders of Chrome, Chromium, Brave and Edge,
   to connect to these browsers. A folder does not prove that its app was
   installed.

## How it was measured

`survey_snap.py`, in ten containers, 40 snaps at a time on four processors:
install, start for 90 seconds, ask to quit, remove, compare the home folder.
Two changes to the script:

- **847 snaps have no menu entry** although they can open a window. The script
  used to skip them; it now starts the command that has the snap's name, or
  else the first one by letter.
- `~/Public` and `~/Templates` now exist before the start, as on a real
  desktop. Some snaps create them, which looked like a leftover.

Outside the script, for speed: the common libraries were already in the image,
snaps were mounted by the kernel instead of `snapfuse`, and snapd's list of
past operations was emptied every few minutes (it rewrites it all at each
step).

## Can it be trusted?

| Measured twice | Snaps | Same places of their own |
|---|---|---|
| Snaps of 2026-12-22, drawn at random | 40 | 40 |
| Snaps of this batch, drawn at random | 120 | 120 |
| Snaps measured while the machine was overloaded or its disk full | 198 | 198 |
| Snaps that had stopped with an error | 790 | 786 |

The second result is the one kept. Emptying snapd's list restarts it, and that
prevented about 18 snaps from starting; it was fixed, and they are among the
790. The four that differ left more the second time.

## Limits

- **766 snaps (16 %) stopped with an error**, nearly all twice in a row: more than in the
  first batch (8 %). 139 are Wine programs; many others are old snaps that lack
  a library, or need a graphics card or sound. Their results may be incomplete.
- Nobody used the apps: 4 % is a minimum.
- The snaps could not check the certificates of web sites in this test
  environment, so what an app downloads or stores after a connection may be
  missing.
- The container has no AppArmor, and `snap-confine` was rebuilt: see the
  limits of the eighth batch in FINDINGS.md.
- Not measured: about 2,500 snaps that the store gave no details for, most of
  them published only as test versions.

## Running it again

    ./survey_snap.py start --containers 10
    ./survey_snap.py run NAME [NAME...] --jobs 40 --skip-done
    ./survey_snap.py report

The raw results are in `data/raw-results-snap-2026-12-23.tar.xz`; unpack it in
`out/` to use `report`.
