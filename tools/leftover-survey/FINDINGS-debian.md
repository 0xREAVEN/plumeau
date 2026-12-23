# What Debian packages leave behind: commands, services, settings

The night of 2026-12-23, on **Debian 13**. The seventh batch of
[FINDINGS.md](FINDINGS.md) measured every Debian package with a menu entry.
This one measures the rest of what can leave a file: **15,197 packages never
measured before**.

| Packages of Debian 13 (main, contrib, non-free) | |
|---|---|
| All | 69,868 |
| Already measured (with a menu entry) | 2,647 |
| No command, no service, nothing in `/etc`, `/var`, `/opt` or `/srv` (libraries, documentation, fonts): not tried | 51,325 |
| **Tried or to try** | **15,896** |
| of which measured | 15,197 |
| of which not reached: big ones, more than 500 MB with their dependencies | 577 |
| of which impossible to measure | 122 |

The 122 are part of the smallest system (`bash`, `dpkg`), do not install in a
container (another init system, a missing dependency) or stop with an error.

- Table: [`tables/debian-commands.md`](tables/debian-commands.md), only the
  packages that left something in the home
- Raw results: `data/raw-results-debian-2026-12-23.tar.xz`, one JSON file per
  package

`survey_commands.py` ran the commands of each package (32,199 in all, at most
15 per package) in a terminal, alone and then with `--help`, as an ordinary
user. A command that kept waiting got Ctrl-D, then was stopped. The system
folders were compared after `apt remove --autoremove`, then after a purge.

## Main results

1. **Commands leave far less in the home than apps.** Of the 12,284 packages
   with a command, 808 (7 %) left something of their own and 457 only touched
   shared places. For apps with a window it was 53 %. When a command waits for
   the user (an editor, a game, a shell), 15 % left something, against 3 % when
   it stops at once. Real use leaves more: most commands only printed their
   help here.
2. **In the system it is the opposite.** 6,687 packages (44 %) left something
   in `/etc`, `/var`, `/opt`, `/srv` or `/usr/local` after
   `apt remove --autoremove`, their dependencies included. What stays:

   | After `remove` | Packages | Does plumeau's deb plugin see it? |
   |---|---|---|
   | Only configuration files listed by a package | 2,667 (40 %) | yes, all of it |
   | The same or not, plus bookkeeping (links that start services, `ucf`) | 1,156 (17 %) | not the bookkeeping |
   | Other real files too | 2,864 (43 %) | not these files |

3. **The most telling files are the ones plumeau does not see.** Debian lists
   as "configuration files" only those shipped as they are. A file written by
   an install script is not listed: `/etc/ssh/sshd_config` and the SSH keys of
   the machine, `/etc/postfix/main.cf`, `/etc/samba/smb.conf`,
   `/etc/default/grub`, `/var/lib/redis`. 314 packages left a private key.
4. **A purge knows about most of them.** Of the 2,864 packages of the last
   line, 2,104 (73 %) left no real file after `dpkg --purge`: the package's own
   script removes them. plumeau deletes the listed files one by one, so it
   leaves more than a purge does.
5. **A purge does not remove everything.** 1,402 packages (9 %) still leave
   something, 760 (5 %) a real file. Most often `/etc/aliases` and
   `/etc/mailname` (mail server, 266 and 232 packages) and
   `/var/lib/apache2` (149). **Sometimes it is the user's data**: the databases
   of MariaDB (`/var/lib/mysql`, 29 packages), PostgreSQL
   (`/var/lib/postgresql`, 17) and OpenLDAP (`/var/lib/ldap`, 7) are still
   there. No package claims these files any more.
6. **System users stay.** 1,158 packages (8 %) left one, 308 different users
   in all (`Debian-exim`, `polkitd`, `postfix`, `mysql`...).
7. **Hidden files at the top of the home.** For 437 of the 808 packages
   (54 %), everything they leave is outside `~/.config`, `~/.cache` and
   `~/.local`. 50 of the 836 different places are histories of what the user
   typed (`~/.irb_history`, `~/.gdbmtool_history`...): personal, and worth a
   warning.
8. **A name does not tell the owner**, as for apps: 26 % of the places have a
   name unrelated to the package.
9. **A definition works from one distribution to the other.** Among the
   packages of the same name that leave something on both sides, 160 of 178
   leave exactly the same places as on Fedora, 124 of 145 as on Arch.

## What this means for plumeau

- 6 more shared places in the list that app definitions are checked against
  (`tests/test_app_definitions.py`, safety rule 8) and in the survey's own
  list. The numbers above use this longer list.
- **To decide, for the deb plugin** (results 2 to 4): it could say that a
  removed package has more to clean than the listed files, or let `dpkg
  --purge` do it. The second runs the package's own script as root, and that
  script can delete data: plumeau could not show the files beforehand, as
  safety rule 2 asks. Nothing is changed here.
- **Never offer what stays after a purge without a definition** (result 5):
  nothing says whose it is (safety rule 4), and it can be a database.

## Can the results be trusted?

- **2,116 packages were measured twice**, because of the fault below: 2,110
  left exactly the same places. Two of the six others now show
  `~/.local/bin` (`pipx`, `distrobox`); the rest are small variations from one
  run to the next.
- **A fault was found during the night.** `~/.local` belonged to root in the
  test system, so nothing could be created directly in it. All the packages
  with commands measured before the fix were measured again. The seventh batch
  (apps with a window) has the same fault and was not measured again here.
- To go faster, apt was given a shorter list of packages from the 7,400th
  package on. 16 packages measured both ways gave the same result.

## Limits

- **Services were not started**: there is no running systemd in the
  containers. What a service writes while it runs is missing.
- **Commands ran without real work to do**, as an ordinary user, even those
  meant for the administrator.
- 458 packages have more than 15 commands: only the first 15 were tried.
- 463 common packages were in the image from the start
  (`data/debian-commands-common-packages.txt`), so what they leave in the
  system folders is not counted. Those that were candidates were measured
  apart.
- A leftover in the system can come from a dependency: `installed_with`, in
  the raw results, lists what was installed with the package.

## Running it again

    ./survey_commands.py --distro debian run tig htop --jobs 32 --skip-done \
        --preinstall data/debian-commands-common-packages.txt \
        --apt-proxy http://172.17.0.1:3142
    ./survey_commands.py --distro debian report

About 40 packages a minute on 4 processors. `--keep-image` uses the image of
the last run again. Start with the light packages: the big ones are among the
most popular, and slow everything down.
