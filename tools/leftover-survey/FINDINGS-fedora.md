# What Fedora packages leave behind: commands, services, other repositories

The night of 2026-12-23, on **Fedora 43**. The earlier batches measured every
Fedora app with a menu entry ([FINDINGS.md](FINDINGS.md), eighth batch). This
one measures the rest, **12,216 packages never measured before**:

- the packages that bring a command, a service or files in `/etc` or `/var`,
  but no window;
- the repositories that people add to Fedora: RPM Fusion (Steam, Discord,
  codecs), [Terra](https://terra.fyralabs.com/) (used by Bazzite) and about 30
  repositories of software vendors (Chrome, Edge, VS Code, Slack, Docker...).

| Measured | Fedora | RPM Fusion | Terra | Vendors | Total |
|---|---|---|---|---|---|
| Apps with a window | done before | 130 | 234 | 34 | 398 |
| Commands, services, settings | 10,744 | 151 | 724 | 199 | 11,818 |

About 230 more were tried and not measured: they cannot be installed (a
dependency is missing, or the install script wants a running systemd), another
package replaces them, or they are part of the smallest system (`python3`).

- Tables: [apps with a window](tables/fedora-apps-2026-12-23.md) and
  [commands](tables/fedora-commands.md) (only those that left something in the
  home)
- Raw results: `data/raw-results-fedora-2026-12-23.tar.xz`, one JSON file per
  package

Apps with a window were measured as before: one start, 90 seconds
(`survey_native.py`). For the others, `survey_commands.py` ran the commands of
the package (at most 15) in a terminal, alone and then with `--help`, as an
ordinary user. A command that kept waiting got Ctrl-D, then was stopped. The
system folders were compared after the removal.

## Main results

1. **Commands leave far less than apps.** 763 of the 11,818 packages (6 %)
   left something of their own in the home, 347 (3 %) only touched shared
   places, the others nothing. For apps with a window it is 275 of 398 (69 %).
   Of the packages with a command that waits for the user (an editor, a game, a
   shell), 17 % left something, against 5 % of those whose commands stop at
   once. Used for real, commands leave more: most of them only printed their
   help here.
2. **Many of these files are the user's own.** The most frequent one is
   `~/.local/state/lesshst`, the history of the pager `less`, which other
   commands start to show their help. Then come the histories of Python, SQLite
   or Node.js, `~/.config/libvirt` (virtual machines), `~/.gnupg` (8 packages)
   and `~/.ssh` (2). They are nobody's leftovers and must never be offered.
3. **Vendor packages leave their repository behind.** Chrome, Edge, Vivaldi,
   1Password and MEGAsync write a file in `/etc/yum.repos.d` when they are
   installed (12 of the 34 vendor apps, test versions included). It is still
   there after `dnf remove`, so dnf keeps reading the repository of an app
   that is gone. Most also leave `/etc/default/<app>`. Checked with Chrome:
   `rpm -qf` says that no package owns these files, even while Chrome is
   installed, so plumeau's rpm plugin cannot see them.
4. **A browser's folder does not prove that the browser was there.** After
   one start, 1Password leaves folders for Chrome, Chromium, Brave, Edge,
   Vivaldi and Firefox, which hold only the file that connects it to them
   (`NativeMessagingHosts`). AB Download Manager does the same.
   The four versions of Opera make such a folder for Chrome.
5. **Hidden files at the top of the home.** For 317 of the 763 packages
   (42 %), everything they leave is outside `~/.config`, `~/.local/share`,
   `~/.cache` and `~/.local/state`. For Fedora's apps it was 27 %.
6. **System folders: the same share as apps.** 1738 of the 11,818 packages
   (15 %) left something in `/etc`, `/var`, `/opt`, `/srv` or `/usr/local`,
   their dependencies included; it was 14 % for Fedora's apps and it is 31 %
   for the vendors' commands. In the most common cases it is bookkeeping: 598
   packages changed SELinux's own records, 119 TeX's. The most telling others:
   keys made at install time (`/etc/pki/tls/private/postfix.key`), and the
   folders of servers (`/etc/grafana`, `/opt/consul`, `/var/lib/pcp`).
   1404 packages left a system user.
7. **A `.rpmsave` file does not always mean that the user changed a setting.**
   46 packages left one although nobody edited anything, for example
   `/etc/cups/cups-browsed.conf.rpmsave`: the file no longer was as delivered
   when the package was removed. plumeau already calls these files "uncertain",
   which is right.

## What this means for plumeau

- 24 more shared places in the list that app definitions are checked against
  (`tests/test_app_definitions.py`, safety rule 8) and in the survey's own
  list: histories, caches of programming tools, Plasma's settings. The numbers
  above use this longer list.
- To consider later: the repository files of result 3. Nothing says for sure
  which package made them, so by safety rule 4 they could only be offered from
  a list of known apps, as app definitions do for the home.

## Can the results be trusted?

- **1392 packages were measured twice**, because of the fault below: 1387 left
  exactly the same places of their own, 5 did not (two of these differ only by
  the name of a temporary file of `less`).
- **Two faults were found during the night.** `~/.local` belonged to root in
  the test system, so nothing could be created directly in it. Everything
  measured before the fix was to be redone; the 5 differences above led to
  stopping halfway. The 1131 packages still measured the old way are listed in
  the archive (`measured-before-local-fix.txt`). The other fault: apps made
  with Chromium or Electron stopped at once when their sandbox could not start.
  They are now started again without it, and all the apps with a window were
  measured again.

## Limits

- 70 of the 398 apps with a window stopped with an error (no graphics card, no
  Wayland, no sound server). Their leftovers may be incomplete.
- Services were not started: there is no running systemd in the containers. What
  a service writes while it runs (a database, logs) is missing.
- 346 packages have more than 15 commands: only the first 15 were tried.
- Common libraries and services were in the image from the start
  (`data/fedora-commands-common-packages.txt`), so what they leave in the
  system folders is not counted.
