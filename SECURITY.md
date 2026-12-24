# Security policy

plumeau removes files, some of them as root: a bug there can cost data or
give rights to the wrong program. Reports are welcome and taken
seriously.

## Reporting a problem

Please do not open a public issue for a security problem. Use
[Report a vulnerability](https://github.com/0xREAVEN/plumeau/security/advisories/new)
on GitHub instead: only the maintainer can read it. Say what you did,
what happened and, if you can, how to reproduce it.

plumeau is maintained by one person in their free time: expect an answer
within two weeks. Once a fix is out, the report is made public, with your
name if you wish.

## Supported versions

plumeau is not released yet. Only the `dev` branch gets fixes.

## What plumeau protects, and how

The rules are listed in [CLAUDE.md](CLAUDE.md#safety-rules); in short:

- Scanning only reads, without administrator rights.
- Nothing is removed without being shown and confirmed. Files of the home
  folder go to the trash.
- System files are removed by a separate program run as root through
  pkexec (`plumeau.system`). It trusts nothing it is given: it scans
  again with the built-in plugins only, and leaves in place, with the
  reason, any path that its own scan does not report, that is not a file
  or a link (it deletes the link, never what it points to), or that lies
  in a folder another account could change. It saves the others in
  `/var/backups/plumeau` (readable by root only), then deletes them.
  With `--check`, the same program only lists the system
  leftovers it sees as root (the window asks for it when the user's own
  scan could not open some folders, such as `/etc/sudoers.d`) and changes
  nothing; it takes no path from the user.
- plumeau never gives administrator rights to a third-party plugin: the
  program above does not load them.

## Known limits

- **Without the Debian package**, root runs plumeau from where it is
  installed: a pipx folder or the AppImage file, both of which your own
  account can change. A program that already took over your account could
  change them, then become root the next time you type your password. The
  same program could just as well wait for your next `sudo`, so this does
  not open a new door, but the Debian package closes it: it installs the
  root program in `/usr/libexec`, where only root can change it.
- Third-party plugins run with the rights of whoever starts plumeau:
  yours when you scan, and root's if you start plumeau itself as root
  (`sudo plumeau scan`). Install only plugins you trust, as for any other
  program; `--disable <plugin>` skips one.
- The archives in `/var/backups/plumeau` may hold secrets (passwords of
  services, keys). Only root can read them, and plumeau never deletes
  them: remove them yourself once you no longer need them.
