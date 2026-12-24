# What rpm leaves behind

The `rpm` plugin (`src/plumeau/rpm.py`) is built on what was measured on
real systems, not on what the documentation suggests. Measured on
2026-12-16, on Fedora 43 (container) and on Fedora CoreOS 45 (virtual
machine), which uses rpm-ostree like Bazzite.

## Fedora: `dnf remove`

Packages tried: chrony, nginx, vsftpd, cronie, and a test package with
each kind of configuration file. Before removing them, some of their
configuration files were changed, and some other files were added.

| Before `dnf remove` | After |
|---|---|
| Configuration file left as shipped | deleted |
| Configuration file changed by the user | kept as `<file>.rpmsave` |
| `<file>.rpmnew` left by an earlier update | kept |
| `<file>.rpmsave` left by an earlier update | kept |
| File the user added in the package's folder (`/etc/nginx/conf.d/mysite.conf`) | kept, under its own name |
| Data in `/var/lib/<package>` | kept |

Once the package is removed, rpm no longer knows which package a file
came from: `rpm -qf` answers "not owned by any package", and `dnf history`
only lists packages, not files.

What plumeau reports: `.rpmsave` and `.rpmnew` files in `/etc` whose
original file no installed package owns. The origin is unknown, so the
confidence is `uncertain` and nothing is pre-selected (safety rules 3
and 4). Added files and data in `/var/lib` are not reported: nothing
tells which package they belonged to.

`.rpmorig` files are not reported: rpm makes them when it installs a
package over a file that was already there, which says nothing about a
removed package.

## Bazzite: `rpm-ostree uninstall`

Packages tried: nginx and vsftpd added with `rpm-ostree install`, the
same test package, then a reboot, the same changes as above,
`rpm-ostree uninstall`, and a reboot.

| Before `rpm-ostree uninstall` | After the reboot |
|---|---|
| Configuration file left as shipped | deleted |
| Configuration file changed by the user | kept, under its own name (no `.rpmsave`) |
| File the user added | kept |
| Data in `/var/lib/<package>` | kept |

Why: rpm-ostree does not run rpm on the live system. It builds a new
image, and at the reboot merges `/etc`: what the user changed is carried
over, the rest comes from the new image.

The running image no longer knows the package, but the previous image,
kept for rollback, still does: `rpm --root /ostree/deploy/<os>/deploy/<image>`
answers that `vsftpd` owned `/etc/vsftpd/vsftpd.conf`. This works without
administrator rights.

What plumeau reports: a configuration file in `/etc` that a package of an
older image owned, when that package is no longer installed, no installed
package owns the file, and the running image has no default version of it
in `/usr/etc`. The origin is known, so the confidence is `certain`, as for
deb. The plugin never reads the image staged for the next boot: its
packages are not installed yet.

Result of `plumeau scan` on the virtual machine: exactly the three changed
files of the removed packages, out of the 58 files that `ostree admin
config-diff` lists as added to `/etc`. The root helper backed up and
removed one of them, and refused `/etc/passwd`.

## Limits

- After the next update, the older image is replaced: plumeau can no
  longer tell which package a file came from, and does not report it.
  Running plumeau after removing a package, before the next update, finds
  them.
- On Fedora, the origin of a `.rpmsave` file stays unknown.
- Some folders of `/etc` can only be opened by root (`/etc/sudoers.d`,
  `/etc/audit`... nine on Fedora 43). On Bazzite, the older image names the
  files in them, and plumeau says which ones it could not check. On Fedora,
  nothing tells whether a `.rpmsave` file is there: only
  `sudo plumeau scan` finds it.
- Files added by the user and data in `/var/lib` are not reported.
- On the virtual machine, without hardware acceleration, the scan took
  23 seconds; rpm lists every file of every package, twice on Bazzite
  (the running image and the older one). That measure is older than the
  list of the files that could not be checked, which asks rpm the same
  thing once more: on Bazzite the scan is slower today, and was not
  measured again.
