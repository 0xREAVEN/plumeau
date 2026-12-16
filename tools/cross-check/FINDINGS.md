# Cross-checking the leftover survey with other sources

2026-12-16. The [leftover survey](../leftover-survey/FINDINGS.md) launched
about 1000 apps for 90 seconds each and recorded what they left. Two things
it cannot see:

- folders an app only creates **with real use** (a history file, saved
  sessions, a certificate store) or that an **older version** created;
- **system** software (servers, daemons), which writes in `/etc`, `/var`
  and creates system users rather than writing in the home folder.

This folder checks the survey against sources that describe the same thing
from the other side, and adds a measure of system packages.

> The lists below are written by hand. They can be incomplete or out of
> date: they say where to look, they prove nothing. plumeau never treats a
> folder as an app's leftover because a list says so (safety rule 4).

## Sources

| Source | What it gives | Used here |
|---|---|---|
| Arch wiki, [XDG Base Directory](https://wiki.archlinux.org/title/XDG_Base_Directory) | 524 apps, each with its old path in the home folder (`~/.mozilla`), in three tables: *Supported* (the app now uses `~/.config`), *Partial*, *Hardcoded* | yes, `home_sources.py` |
| [xdg-ninja](https://github.com/b3nj5m1n/xdg-ninja) (MIT) | 655 programs in JSON, one file each: path and how to move it | yes, `home_sources.py` |
| Debian wiki, [DotFilesList](https://wiki.debian.org/DotFilesList) | 157 dotfiles with their type (config, cache, history) and whether they are **confidential** | yes, `home_sources.py` |
| Arch wiki, [Pacnew and Pacsave](https://wiki.archlinux.org/title/Pacman/Pacnew_and_Pacsave) | how pacman keeps modified configuration files | read, see [System configuration files](#system-configuration-files) |
| [piuparts](https://piuparts.debian.org/) | Debian's own test: install, remove, purge every package, list what is left | yes, `piuparts.py` |
| Debian 13 containers | 64 server and daemon packages installed, removed, purged | yes, `system_packages.py` |
| [Home Manager](https://github.com/nix-community/home-manager) (Nix) | 600 modules that write an app's configuration | read, see [Nix](#nix) |

Looked for and not found: the Gentoo wiki page
[XDG/Base Directories](https://wiki.gentoo.org/wiki/XDG/Base_Directories)
is a stub with no list of apps; the Debian wiki page
[XDGBaseDirectorySpecification](https://wiki.debian.org/XDGBaseDirectorySpecification)
lists a dozen upstream bugs and points to the Arch page; nothing comparable
on the NixOS wiki or the Ubuntu wiki (its content mostly comes from Debian).
openSUSE's wiki refused the download.

## Home folder: the Arch wiki against the survey

80 apps of the wiki were measured by the survey, 28 of them as a system
package (the comparison that matters: a Flatpak lives in its own folder, see
[Limits](#limits)).

1. **The 19 "Supported" apps wrote only `~/.config`, `~/.local` and
   `~/.cache`.** The wiki is right about them. Their old paths
   (`~/.vlcrc`, `~/.inkscape`, `~/.gimp-2.x`, `~/.wireshark`, `~/.blender`,
   `~/.FontForge`, `~/.audacity-data`, `~/.scummvm`, `~/.vnc`...) only exist
   on a machine that ran an **older version**: the survey can never see
   them, yet they are exactly what a long-used computer has. An app
   definition should list them too.
2. **With real use only.** Octave writes `~/.octave_hist` once commands are
   typed; PuTTY writes `~/.putty` when a session is saved; Chromium's
   certificate store `~/.pki` appears when a certificate is used (Bitwarden,
   an Electron app, created it in the survey, so it is shared: exclusion
   list); Arduino writes `~/.arduino15` when boards are installed (the
   Debian package only wrote `~/.java` in 90 seconds).
3. **The wiki is out of date for Gramps**: listed as *Hardcoded*
   (`~/.gramps`), but the Arch and Fedora packages wrote `~/.config/gramps`,
   `~/.local/share/gramps` and `~/.cache/gramps`.
4. **Distributions differ**: Thunderbird (*Partial*, `~/.thunderbird`)
   writes `~/.thunderbird` on Debian 13 but `~/.config/thunderbird` and
   `~/.mozilla/extensions` on Fedora.
5. **Hardcoded paths confirmed** by the Flatpak runs, outside
   `~/.var/app`: XIVLauncher `~/.xlcore`, Zotero `~/Zotero` and `~/.zotero`,
   Stellarium `~/.stellarium`, Avidemux `~/.avidemux6`, OpenShot
   `~/.openshot_qt`, Zenmap `~/.zenmap`, Dropbox `~/.dropbox`, NetBeans
   `~/.netbeans`, Android Studio `~/.android`, Crawl `~/.crawl`.

### Coverage

| | Old-style paths (outside `~/.config`, `~/.local`, `~/.cache`) |
|---|---|
| Arch wiki | 582 |
| xdg-ninja | 826 |
| Debian list | 145 |
| All three | 967 |
| Seen by the survey | 137, of which 61 are in a list |

- **906 paths are listed but were never seen by the survey**: a ready-made
  dictionary for phase 3, to explain where an unknown folder may come from.
  Always as a hint (`uncertain`), never as proof.
- **76 paths seen by the survey are in no list**, for example `~/.floorp`,
  `~/.mullvad-browser`, `~/.lmstudio`, `~/.vscode-oss-shared`, `~/.fgfs`,
  `~/.aqbanking`, `~/Calibre Library`, `~/GOG Games`. They could be sent to
  the Arch wiki or xdg-ninja.
- xdg-ninja covers more of what the survey saw than the Arch wiki, mostly
  recent Electron and Java apps (`~/.vscode`, `~/.zen`, `~/.anydesk`,
  `~/.logseq`, `~/.BurpSuite`).

### Confidential files

The Debian list marks these as confidential: `~/.netrc`, `~/.Xauthority`,
`~/.ssh/id_*`, `~/.gnupg`, `~/.subversion/auth`, `~/.cvspass`,
`~/.fetchmailrc`, `~/.offlineimaprc`, `~/.lesshst`, `~/.nano_history`,
`~/.mozilla`, `~/.evolution`, `~/.rnd`. Candidates for the list of user files
plumeau never proposes (with `~/.gnupg`, `~/.ssh`, `~/.gitconfig` already
noted by the survey).

## System configuration files

What each package manager keeps when a configuration file was changed by
the user:

| | When removing | When upgrading | plumeau |
|---|---|---|---|
| Debian (dpkg) | the conffiles stay, package in state `rc`, until `--purge` | `.dpkg-dist`, `.dpkg-old` (and `.ucf-dist`, `.ucf-old` for files managed by ucf) | `rc` conffiles found (deb plugin) |
| Fedora (rpm) | modified `%config` file renamed `.rpmsave` | `.rpmnew` | later phase (rpm plugin) |
| Arch (pacman) | modified file of the `backup` list renamed `.pacsave` (not with `pacman -Rn`) | `.pacnew` | later phase (pacman plugin) |

`.dpkg-old`, `.rpmnew` and `.pacnew` belong to packages that are **still
installed**: they are not leftovers of an uninstall, and plumeau should not
offer them. `.rpmsave` and `.pacsave` are the equivalents of Debian's `rc`
conffiles, but no database remembers them: an rpm or pacman plugin would
find them by name, which only proves the file was a configuration file, not
which package it came from.

## Debian system packages

64 packages (web, databases, mail, file sharing, network, monitoring,
containers, security), each in a fresh `debian:13` container: install,
`apt remove --autoremove` (the usual command), then purge. Results under
`out/system/`, table with `system_packages.py report`. Files written by
helper packages that every real Debian system already has (adduser, systemd,
dbus, ucf) are left out below.

1. **After `apt remove`, 43 of 64 packages leave more than their
   conffiles**, so more than plumeau's deb plugin shows today:
   - logs and data: `/var/log/nginx`, `/var/log/apache2`, `/var/lib/redis`,
     `/var/log/redis`, `/var/lib/tor`, `/var/lib/samba`, `/var/lib/flatpak`,
     `/var/lib/rabbitmq`, `/var/spool/exim4`, `/srv/ftp`;
   - configuration written by the install script, not shipped by the
     package (so not a conffile): `/etc/samba/smb.conf`,
     `/etc/postfix/main.cf`, `/etc/ufw/*.rules`, `/etc/zabbix`,
     `/etc/tomcat10/*`, `/etc/proftpd/*`;
   - "enabled" links: `/etc/nginx/sites-enabled`,
     `/etc/apache2/mods-enabled`, systemd unit links;
   - **secrets**: SSH host keys (`/etc/ssh/ssh_host_*_key`),
     `/etc/bind/rndc.key`, `/etc/varnish/secret`, `/etc/chrony/chrony.keys`,
     `/etc/mysql/debian.cnf`, `/etc/ssl/private/ssl-cert-snakeoil.key`.
   The package's `postrm` script removes most of these on purge. dpkg keeps
   that script while the package is in state `rc`.
2. **After purge, 16 of 64 still leave something, on purpose**: databases
   and web content are the user's data. MariaDB keeps `/var/lib/mysql` (its
   postrm asks first, and keeps them by default), PostgreSQL keeps
   `/var/lib/postgresql`, OpenLDAP keeps `/var/lib/ldap` and a backup in
   `/var/backups`, nginx and lighttpd keep `/var/www`, Icinga keeps
   `/var/lib/nagios`, Jetty keeps `/var/lib/jetty12`.
3. **System users are rarely removed**: 33 packages leave their user after
   `apt remove`, 21 still after purge (`mysql`, `postgres`, `postfix`,
   `debian-tor`, `zabbix`, `prometheus`...). Debian does this on purpose:
   files owned by that user id may remain anywhere.

## piuparts

Debian tests every package of trixie this way. Its reports flag **9445
packages** with files left after purge. Almost all of them are noise: files
written by helper packages the minimal test system installs on the way
(fontconfig in `/etc/fonts/conf.d`, debconf's cache, systemd's
`/var/lib/private`). Once those are left out (`SHARED` in `piuparts.py`),
**305 packages** really leave something of their own, mostly servers and
services:

- data kept on purpose: `/var/lib/mysql` and `/etc/mysql/debian.cnf` (54
  packages that pull in MariaDB), `/var/lib/ldap`, mail spools
  (`/var/spool/cyrus`, `/var/spool/sieve`);
- database settings of web apps: `/etc/dbconfig-common/<app>.conf` and
  `/var/lib/dbconfig-common` (62 packages: Roundcube, Request Tracker,
  Mailman...);
- state and logs: something under `/var/lib` (172 packages, MariaDB's included), under `/var/log`
  (21);
- secrets: `/etc/dicoweb/secret_key`, `/etc/biometric-auth/key`,
  `/etc/prosody/certs`.

This matches the container measure: what survives a purge is data, and a
few bugs. Run in the same conditions (no running services), piuparts also
misses what a service writes while it runs.

## Nix

Home Manager writes the configuration of about 440 programs and 180
services. 357 of its modules name a path literally (489 paths), but they
describe the **configuration file the user writes** (`~/.config/khard/khard.conf`,
`~/.aws/config`), not what the program creates by itself: no caches, no
state. Only 23 of those programs were in the survey. Useful later for
command line tools, which the survey did not cover, and as one more list of
user files never to propose (`~/.aws/credentials`, `~/.npmrc`, shell files).

"impermanence" (Nix users who wipe their system at each boot and list what
to keep) has no shared list: each user keeps their own in their own
configuration repository. Not usable as a source.

## What it means for plumeau

None of this is built; it is input for the app definitions (phase 3) and
for later plugins.

- App definitions should carry the **old paths** of an app (point 1 of the
  home folder section), with a lower confidence than paths that were
  measured.
- The 906 listed paths can explain an unknown folder ("the Arch wiki
  associates `~/.foo` with Foo"), as `uncertain`, never pre-selected.
- The exclusion list grows: `~/.pki`, and the confidential files above.
- **Open question for the maintainer**: on Debian, plumeau removes an `rc`
  package's conffiles one by one. The package's own `postrm` (what
  `dpkg --purge` runs) also removes its logs, data, generated
  configuration and secrets, which plumeau leaves behind today. Either
  plumeau shows these too (but dpkg does not list them, so their origin
  comes from the package's scripts, not from a database), or the root
  helper runs `dpkg --purge` after its backup, which follows Debian's own
  rules (databases are kept unless the user says otherwise).

## Limits

- A Flatpak lives in `~/.var/app/<id>`, and many Flatpak manifests point
  a hardcoded app there: a Flatpak that did not write `~/.kodi` does not
  contradict the wiki. Only Flatpaks that wrote in the real home folder are
  used as evidence.
- Matching wiki names to measured apps is by name, so a few apps may be
  missed, and some names are ambiguous (`pass` is not Proton Pass, `bazaar`
  the version control tool is not the Bazaar app store): those are skipped.
- `home_sources.py report` only reads the JSON results; the first three
  survey batches (71 apps, among them Steam, Discord, VS Code) are only in
  the survey's FINDINGS tables, and were compared by hand.
- System packages were installed in a container without systemd, where
  services are not started: what a running service writes (logs, database
  files) only appears when the install script creates it. Real systems
  leave more.
- The containers lack some packages every real system has; the files they
  bring are filtered out by hand.

## Running it again

```sh
cd tools/cross-check
./home_sources.py fetch && ./home_sources.py report   # needs ../leftover-survey/out/
sudo ./system_packages.py run && ./system_packages.py report
./piuparts.py fetch && ./piuparts.py report           # about 20 minutes
```

Behind a TLS-intercepting proxy, put its certificate in `out/proxy.crt`
before `system_packages.py run`.
