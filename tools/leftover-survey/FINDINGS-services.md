# What server software leaves in the system

Asked by Alexis on 2026-12-23, after [FINDINGS-devops.md](FINDINGS-devops.md):
go on with the DevOps and administration tools, and look at the system files, not
only at the home.

Each piece of software was installed in a fresh small server with systemd, started,
used with a few commands as root, then removed. The whole disk was compared
before and after (not only `/etc` and `/var`), and also what lives in memory:
network interfaces, firewall rules, mounts.

- **318 on Debian 13** (71 from their publisher's repository, 247 from Debian):
  [`tables/devops-services.md`](tables/devops-services.md)
- **247 on Fedora 43**, the base of Bazzite, 30 of them from a publisher:
  [`tables/devops-services-fedora.md`](tables/devops-services-fedora.md)
- **213 of the 254 tools of FINDINGS-devops.md again, typed as root**: last column of
  [`tables/devops-tools.md`](tables/devops-tools.md)
- The lists, with the commands typed: `devops-services.toml`,
  `devops-services-fedora.toml`, `devops-tools.toml`
- Raw results: `data/raw-results-devops-system-2026-12-23.tar.xz`

"Leaves something" below means at least one file that is not empty, without what the
survey typed itself.

## Results

1. **Removing is not cleaning.**

   | | Software | Leaves something |
   |---|---|---|
   | Debian, `apt remove`, beyond what plumeau already finds | 318 | 245 (77 %) |
   | Debian, `apt purge` | 318 | 141 (44 %) |
   | of which from Debian | 247 | 89 (36 %) |
   | of which from a publisher's repository | 71 | 52 (73 %) |
   | Fedora, `dnf remove` | 247 | 156 (63 %) |

   On Fedora, the rpm plugin finds a configuration file of the software for 19 of
   the 247: the ones the survey had changed, kept as `.rpmsave`. Nearly everything
   else is data in `/var/lib` and logs in `/var/log`. rpm also leaves `.rpmsave`
   files outside `/etc`, where the plugin does not look: MongoDB, Firebird, ufw, Kea.
2. **`apt purge` can destroy data.** On Debian, a purge without a
   terminal deleted the databases of PostgreSQL, Firebird, Neo4j, etcd, Redis and
   Prometheus, the queues of RabbitMQ, the jobs of Jenkins, the whole domain of
   Samba, the certificate authority of Puppet, and the images and volumes of `docker.io`.
   It kept those of MySQL, MariaDB, MongoDB, OpenLDAP, Grafana, GitLab and of
   docker.com's Docker. There is no rule to guess which: it depends on each package.
   `dnf remove` kept the data of all those that ran on Fedora: PostgreSQL, etcd,
   Valkey, Jenkins, Samba, MySQL, MariaDB, MongoDB, Grafana and Docker.
3. **What stays often holds a secret.** After a purge: the certificate authorities
   of Kubernetes (`/etc/kubernetes/pki`), Burp, Nebula and step-ca, the master key
   of Salt, `/etc/gitlab/gitlab-secrets.json`, the identity of ZeroTier and
   Syncthing, the mail signing keys of OpenDKIM. Fedora adds the private keys
   made for Apache, Postfix, Exim, Dovecot and Cyrus in `/etc/pki`, the secrets of
   Jenkins and Samba, and the key of a Tor hidden service.
4. **Links to services that no longer exist.** 10 of the 318 on Debian and 4 on
   Fedora, nearly all from publishers (Loki, Tempo, Mimir, Pyroscope, ClickHouse,
   InfluxDB, Webmin, GitLab), leave a link in `/etc/systemd/system/*.wants/` whose
   target is gone. This is the one leftover that needs no guess: the link is
   dead, whoever made it.
5. **Some leftovers are not files.** They disappear at the next restart:
   - network interfaces: `docker0` and one `br-...` per Docker network,
     `virbr0` (libvirt), `incusbr0` (Incus);
   - firewall rules: Docker, Podman, and on Fedora ufw, Tailscale, Shorewall
     and libvirt too;
   - mounts: Incus, snapd, Podman, CRI-O.

   Removing Docker and testing the network right after can therefore mislead: a restart
   is part of the cleaning.
6. **System accounts stay**: for 128 of 318 on Debian (40 %) and 141 of 247 on Fedora
   (57 %). Both do it on purpose: a new account could get the same number, and
   with it the files of the old one. When the account is removed but not
   its files, they belong to a number: Elasticsearch, Kibana and Consul do that.
7. **Unusual places**, that a search in `/etc` and `/var` misses:
   `/opt/vault`, `/opt/nomad`, `/opt/consul`, `/opt/gitlab` and `/opt/puppetlabs`;
   `/home/gitlab-runner`; `/usr/share/logstash` (43 MB of modules built at the
   first start); `/usr/bin/gitlab-*` and `/usr/bin/clickhouse-*`; `/var/ossec`
   (Wazuh, on Fedora); `/usr/lib/node_modules` for what `npm install -g` added,
   `/usr/local/lib/node_modules` on Fedora.
8. **Settings that keep acting** on the machine: `/etc/sysctl.d/90-omnibus-gitlab-*`
   (GitLab), `/etc/security/limits.d/clickhouse.conf`, and on Fedora the SELinux
   switches (`booleans.local`) turned on by Caddy or Docker.
9. **The biggest**: Grafana 693 MB, GitLab 517 MB, MongoDB 210 MB, MySQL 198 MB,
   MariaDB 149 MB, almost empty. Real ones are as big as their data.
10. **Files that were already there are almost never changed.** On Debian, only
    `/etc/shells` (PowerShell), `/etc/nsswitch.conf` (Cockpit) and the PAM
    settings of `libpam-systemd`, a dependency that apt kept.

## The command line tools, used as root

11. **They hardly write in the system.** Of 213 tools, 113 left files in `/root`, in
    the same places as in an ordinary home, and only 14 anywhere else: Podman, Buildah,
    Distrobox and Skopeo (`/var/lib/containers`), certbot, lynis, tailscale,
    gitlab-runner, puppet (`/opt/puppetlabs`), mkcert...
12. **mkcert is the one to know.** After it is uninstalled, the certificate authority it
    made is still trusted by the whole computer
    (`/etc/ca-certificates/trust-source/anchors/` on Arch), and its private key is still in
    `/root/.local/share/mkcert`. Whoever reads that key can imitate any web site for this
    computer. `mkcert -uninstall` must be run before removing the package.
13. **plumeau does not look in `/root`**: it scans the home of the person who starts
    it. What `sudo` tools leave there stays unseen.

## What this means for plumeau

Nothing changes in the code here. For the maintainer to decide, after 0.1.0:

- **The hint "run `apt purge`"**, planned for the files that only a removed
  package's script names, must say that it can delete databases (result 2). plumeau
  itself is safe: it deletes file by file and never calls `apt purge`.
- **Dead links in `/etc/systemd/system/*.wants/`** (result 4) could be a small plugin
  for every distribution: certain, tiny, and read without root.
- **`.rpmsave` files in `/var`** (result 1): the rpm plugin could list them, as it does
  in `/etc`.
- **`/var/lib` and `/opt` must never be pre-selected** (safety rule 4): it is data
  more often than waste, and the origin is not written anywhere on Fedora.
- **System accounts and network interfaces**: say it in the documentation, do not
  remove them.

## Can it be trusted?

- **40 services drawn at random were measured a second time** (25 on Debian, 15 on
  Fedora): the same places were left all 40 times. Only sizes that depend on time,
  such as logs, changed. Both runs used the same method on the same machine: this
  shows that the result is stable, not that the method sees everything.
- What the survey typed itself (a file in `/etc/nginx`, a repository in `/srv`)
  is not counted. The mail server that apt installs with some packages, and
  keeps, is not counted either.

## Limits

- **A few minutes of use**, in a container: sizes and logs are minimums.
- **Not everything ran.** Among those that have a service, 52 of 270 on Debian and 55
  of 205 on Fedora were not running at the end. They need a configuration
  (`patroni`, `hostapd`), real hardware (`usbguard`, `smartmontools`), a virtual machine
  (`qemu-guest-agent`), the kernel's own functions (`nfs-server`, `auditd`) or IPv6,
  which the machine did not have. What they write while running is missing.
- **A purge without a terminal** takes the default answers. On a terminal, some
  packages ask before deleting their data.
- **Bazzite adds packages with rpm-ostree, not dnf.** `/var` is handled the same
  way, `/etc` is not: see [`docs/rpm.md`](../../docs/rpm.md).
- **The small server had few packages.** Some leftovers come from a dependency.
- Not measured: Proxmox, Cassandra and Authelia (their download goes through servers
  that this machine does not reach), New Relic (its signature is too old for
  Debian 13), Kong and Percona Server (not found in the repository tried).

## Running it again

```sh
mkdir -p out && tar -xJf data/raw-results-devops-system-2026-12-23.tar.xz -C out
./survey_devops.py lab                                  # the test servers
./survey_services.py run docker --jobs 3
./survey_services.py run docker --distro fedora
./survey_services.py report --distro fedora
./survey_devops.py run ansible --as-root
```

The containers are privileged, because systemd and Docker need it: use a machine
that can be thrown away.
