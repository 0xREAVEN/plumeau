# What DevOps and administration tools leave, after a real use

Asked by Alexis on 2026-12-23: run the most popular DevOps and system
administration tools, and list them. The other surveys of that night had already
started them, but alone and with `--help`. `kubectl` or `aws` write
nothing until they have a cluster or an account, so they looked clean.

Here each tool did a short piece of real work against test servers on a private
network: a Kubernetes cluster, a Docker server, an SSH server, databases, an
imitation of AWS... Then it was uninstalled.

- **254 tools**, in 13 groups: [`tables/devops-tools.md`](tables/devops-tools.md),
  with how much each one is used (Homebrew installs, Debian machines)
- **94 services** of a server (Docker, nginx, PostgreSQL, Grafana, Jenkins...),
  started by systemd on Debian 13:
  [`tables/devops-services.md`](tables/devops-services.md)
- The lists, with the commands typed: `devops-tools.toml`, `devops-services.toml`
- Raw results: `data/raw-results-devops-2026-12-23.tar.xz`

## Tools: the home folder

1. **`--help` missed a lot.** 150 of the 254 tools (59 %) left a place of their
   own. All the earlier surveys together, in every package format, had found one
   for 108 of them. **49 tools that looked clean are not**: `docker`, `kubectl`,
   `vault`, `trivy`, `restic`, `borg`, `sops`, `direnv`... 21 others leave more
   than what was known: `aws`, `helm`, `gh`, `go`... The figures of the surveys of
   commands (7 % on Debian, for instance) are therefore well below real use.
2. **What stays often holds a secret**, in a file that opens without a password:

   | Left behind | Holds |
   |---|---|
   | `~/.docker/config.json` | passwords of image registries (`docker`, `crane`, `oras`) |
   | `~/.aws/credentials` | keys of the AWS account |
   | `~/.vault-token` | access to Vault, or to OpenBao |
   | `~/.config/hcloud`, `~/.config/scw`, `~/.pulumi`, `~/.mcli`, `~/.s3cfg`, `~/.config/rclone` | keys of other clouds and storages |
   | `~/.config/sops/age/keys.txt` | the only key that can read the encrypted files |
   | `~/.local/share/mkcert`, `~/.step`, `~/.minikube` | private keys of certificate authorities |

   Leaving them is a risk, and deleting the wrong one can lose data for good. An
   app definition must give them the caution `high`, and say what they are.
3. **Several tools share one folder**, so it does not belong to the one that was
   removed. `~/.kube` (kubectl, helm, k9s, kubecolor, popeye, istioctl),
   `~/.docker` (docker, buildx, crane, oras), `~/.aws` (aws, aws-vault),
   `~/.terraform.d` (Terraform, OpenTofu, Terragrunt, Atlantis), `~/.ansible`
   (Ansible, ansible-lint, Molecule), `~/.vault-token` (Vault, OpenBao). These six
   places are added to the exclusion list that app definitions are checked
   against (`tests/test_app_definitions.py`, safety rule 8).
4. **The big ones are caches**, and safe to delete: Grype 8 GB and Trivy 2 GB of
   known vulnerabilities, minikube 889 MB, nvm 260 MB, mise 202 MB, Lima 316 MB in
   two places. These are where plumeau would free the most space.
5. **A few change files that were already there**: byobu adds a line to
   `~/.bashrc`; kubectl and kubectx write in `~/.kube/config`. plumeau must not
   touch either.

## Services: the system folders

6. **A `purge` does not remove the data of most services installed from their
   publisher's repository.** After `apt purge`, real files stay for 20 of the 30
   services from a publisher's repository (67 %), against 23 of the 64 from
   Debian (36 %).
7. **Docker is the example to remember.** Installed from docker.com, as its
   documentation says, `apt purge` leaves all the images and volumes. With Docker
   29 the images are in `/var/lib/containerd`, no longer in `/var/lib/docker`:
   advice to delete only the second one is out of date. Debian's own `docker.io`
   package empties `/var/lib/docker` during a purge, **volumes included**.
8. **What stays can be precious**: databases of MySQL and MariaDB
   (`/var/lib/mysql`), MongoDB, InfluxDB, Elasticsearch and OpenLDAP, dashboards
   of Grafana (`/var/lib/grafana`, 693 MB with its plugins), the certificate
   authority of Kubernetes (`/etc/kubernetes/pki`), private keys of WireGuard,
   OpenVPN and Vault (`/opt/vault/tls`).
9. **Before the purge, plumeau sees only a part.** After a plain `apt remove`,
   82 of the 94 services had left files that the deb plugin does not list, because
   dpkg does not know them. This confirms result 3 of
   [FINDINGS-debian.md](FINDINGS-debian.md), on services that really ran.
10. **`apt purge postgresql` does not remove PostgreSQL.** It is an empty package:
    the server, `postgresql-17`, stays installed, because PostgreSQL's packages
    tell apt never to remove it by itself. Purging `postgresql-17` without a
    terminal deletes the databases: the question is asked only on a terminal, and
    its default answer is yes.
11. **System users stay** for 45 services (48 %).

## What this means for plumeau

- Nothing changes in the code. Point 3 adds six places to the exclusion list.
- For the home folder (phase 3): definitions for these tools need the caution
  `high` for secrets, and can start with the big caches of point 4.
- For services, a deb plugin that would list `/var/lib/...` after a removal must
  never pre-select it (safety rule 4): it is the user's data more often than a
  leftover.

## Can it be trusted?

- **30 tools drawn at random were measured a second time: 30 gave the same
  places.**
- The results were read one by one, and about 45 tools and 18 services measured
  again after a mistake in the command, a missing library or a default setting
  that needs IPv6 (the machine had none).
- 434 of the 536 commands ended well or were stopped on purpose. The others
  failed, often as they would for a user without an account (`gh auth status`).

## Limits

- **A short use, not months of work.** The figures are still minimums.
- **No real account.** Logins to GitHub, GitLab, Azure, Google or 1Password were
  not done: what they save at that moment is missing.
- **GitHub was not reachable.** Tools that download from it stopped early: krew,
  asdf, tldr, the OpenTofu providers, the templates of Nuclei, the plugins of
  Packer. They leave more in real life.
- Tools come from Arch Linux (209), Homebrew (41) and Debian (4), with the same places as
  elsewhere according to [FINDINGS-lang.md](FINDINGS-lang.md) and
  [ACROSS-DISTROS.md](ACROSS-DISTROS.md).
- 9 services did not stay running: `kubelet`, Consul and Boundary need a
  configuration; `sssd`, keepalived and Wazuh too; `auditd`, LXC's network and
  the NFS server cannot run in a container. What they write while running is
  missing.
- Not measured: Helm Docs, Headlamp, OpenLens, Termius, usql, Multipass, Netdata
  (no package in the sources used). GitLab and Proxmox are whole systems: not
  tried.
- The popularity figures count the packages of Homebrew (mostly macOS) and of the
  Debian machines that take part in popcon. A tool installed another way is
  underestimated: Terraform, `kubectl`.

## Running it again

```sh
mkdir -p out && tar -xJf data/raw-results-devops-2026-12-23.tar.xz -C out
./survey_devops.py lab                  # the test servers
./survey_devops.py run kubectl helm --jobs 4
./survey_services.py run docker --jobs 3
./survey_devops.py report
./survey_devops.py cleanup
```

The services run in privileged containers, because systemd and Docker need it:
use a machine that can be thrown away. On a computer that still has version 1 of
cgroups, see `--cgroup2`.
