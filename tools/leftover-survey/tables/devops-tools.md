# Raw results: DevOps and administration tools, `survey_devops.py report`

Generated from `data/raw-results-devops-2026-12-23.tar.xz`; see
[FINDINGS-devops.md](../FINDINGS-devops.md) for the method, the limits and what
it means.

"Homebrew installs" is over one year, macOS included; "Debian machines" is how
many of the machines that send statistics (popcon) have the package. An empty
cell means that the package does not exist there under one name.
"Left in the system" also counts what the tool leaves there when it is used as root
(`data/raw-results-devops-system-2026-12-23.tar.xz`).

## Containers

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| docker | 740,736 | 16,932 | `~/.docker` (173 B) | none | none |
| docker-buildx | 121,003 |  | `~/.docker` (394 B) | none | none |
| docker-compose | 363,157 | 14,876 | none | none | none |
| podman | 210,461 | 12,500 | none | `~/.local/share/containers` (8 MB) | `/var/lib/containers` (8 MB) |
| podman-compose | 38,536 | 3,287 | none | `~/.local/share/containers` (16 MB) | `/etc/containers` (634 B)<br>`/var/lib/containers` (16 MB) |
| buildah |  | 11,763 | none | `~/.local/share/containers` (16 MB) | `/var/lib/containers` (16 MB) |
| skopeo | 40,288 | 3,472 | none | `~/.local/share/containers` (48 KB) | `/var/lib/containers` (48 KB) |
| nerdctl | 2,826 |  | `~/.local/share/nerdctl` (0 B) | none | `/var/lib/nerdctl` (0 B) |
| distrobox | 1,869 | 875 | none | `~/.local/share/applications` (407 B)<br>`~/.local/share/containers` (24 MB)<br>`~/.local/share/icons` (21 KB) | `/var/lib/containers` (16 MB) |
| lazydocker | 39,988 |  | `~/.config/lazydocker` (0 B) | none | none |
| ctop | 3,778 |  | none | none | none |
| dive | 9,625 |  | none | none | none |
| crane | 34,158 |  | `~/.docker` (69 B) | none | none |
| regclient | 2,505 |  | `~/.regctl` (134 B) | none | none |
| oras | 119,218 |  | `~/.docker` (69 B) | none | none |
| hadolint | 35,628 |  | none | none | none |
| lima | 228,229 |  | `~/.cache/lima` (151 MB)<br>`~/.lima` (151 MB) | none | none |
| colima | 225,942 |  | `~/.cache/colima` (0 B)<br>`~/.config/colima` (202 KB) | none | none |
| incus | 4,096 | 1,203 | `~/.cache/incus` (0 B)<br>`~/.config/incus` (318 B) | none | none |

## Kubernetes

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| kubectl | 556,764 | 375 | `~/.kube/cache` (1 MB) | `~/.kube/config` (changed) | none |
| helm | 493,847 | 911 | `~/.cache/helm` (27 B)<br>`~/.config/helm` (311 B)<br>`~/.kube/cache` (2 MB) | none | none |
| k9s | 162,579 |  | `~/.config/k9s` (1 KB)<br>`~/.kube/cache` (53 KB)<br>`~/.local/share/k9s` (247 B)<br>`~/.local/state/k9s` (1 KB) | none | none |
| kustomize | 167,823 |  | none | none | none |
| kubectx | 52,049 | 230 | `~/.kube/kubens` (11 B) | `~/.kube/config` (changed) | none |
| stern | 28,120 |  | none | none | none |
| krew | 11,643 |  | `~/.krew` (0 B) | none | none |
| kubecolor | 7,735 | 80 | `~/.kube/cache` (53 KB) | none | none |
| argocd | 150,144 |  | `~/.config/argocd` (214 B) | none | none |
| argo | 12,105 |  | none | none | none |
| fluxcd | 144,611 |  | none | none | none |
| kind | 56,248 |  | none | none | none |
| minikube | 52,298 |  | `~/.minikube` (848 MB) | none | none |
| k3d | 100,063 |  | none | none | none |
| helmfile | 42,338 |  | none | none | none |
| kubeseal | 22,398 |  | none | none | none |
| velero | 16,914 |  | `~/.config/velero` (23 B) | none | none |
| istioctl | 23,785 |  | `~/.kube/cache` (53 KB) | none | none |
| cilium-cli | 15,031 |  | none | none | none |
| linkerd | 1,160 |  | none | none | none |
| skaffold | 17,499 |  | `~/.skaffold` (53 B) | none | none |
| tilt | 110,570 |  | `~/.cache/tilt-dev` (4 KB)<br>`~/.local/share/tilt-dev` (0 B)<br>`~/.tilt-dev` (133 B) | none | none |
| eksctl | 24,566 |  | none | none | none |
| talosctl | 20,877 |  | `~/.talos` (2 KB) | none | none |
| kubeadm |  |  | none | none | none |
| k0sctl | 310 |  | `~/.cache/k0sctl` (70 B) | none | none |
| kubeconform | 262,339 |  | none | none | none |
| kube-linter | 12,472 |  | none | none | none |
| popeye | 1,629 |  | `~/.kube/cache` (26 KB)<br>`~/.kube/http-cache` (28 KB) | none | none |
| kubescape | 7,900 |  | none | none | none |

## Infrastructure as code

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| terraform | 291,636 |  | `~/.terraform.d` (706 B) | none | none |
| opentofu | 105,729 |  | `~/.terraform.d` (0 B) | none | none |
| terragrunt | 104,724 |  | `~/.cache/terragrunt` (0 B)<br>`~/.terraform.d` (0 B) | none | none |
| terraform-docs | 72,527 |  | none | none | none |
| tflint | 41,109 |  | none | none | none |
| tfsec | 26,351 |  | none | none | none |
| terraform-ls | 5,423 |  | none | none | none |
| infracost | 12,167 |  | `~/.cache/infracost` (148 B) | none | none |
| tfenv | 100,047 |  | `~/.config/tfenv` (85 MB) | none | none |
| tenv | 17,676 |  | `~/.tenv` (85 MB) | none | none |
| pulumi | 40,956 |  | `~/.pulumi` (5 KB) | none | none |
| packer | 25,376 | 312 | `~/.config/packer` (53 MB) | none | none |
| vagrant |  | 1,164 | `~/.vagrant.d` (5 KB) | none | none |
| aws-cdk | 28,105 |  | `~/.cdk` (35 KB) | none | none |
| cfn-lint | 36,100 |  | `~/.cache/aws` (0 B) | none | none |
| checkov | 39,137 |  | `~/.cache/checkov` (46 B) | none | none |
| jsonnet | 74,440 | 58 | none | none | none |
| cue | 9,212 |  | none | none | none |
| atlantis | 1,347 |  | `~/.atlantis` (32 KB)<br>`~/.terraform.d` (0 B) | none | none |

## Configuration management

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| ansible | 236,431 | 7,083 | `~/.ansible` (14 B) | `~/.ssh/known_hosts` (807 B)<br>`~/.ssh/known_hosts.old` (85 B) | none |
| ansible-lint | 45,590 | 778 | `~/.ansible` (0 B) | none | none |
| molecule | 2,636 |  | `~/.ansible` (3 KB) | none | none |
| salt |  | 2,865 | `~/.local/relenv` (0 B) | none | none |
| puppet |  | 2,345 | `~/.puppetlabs` (11 KB) | none | `/etc/puppetlabs` (0 B)<br>`/opt/puppetlabs` (10 KB) |
| chezmoi | 166,920 | 127 | `~/.config/chezmoi` (32 KB)<br>`~/.local/share/chezmoi` (27 KB) | none | none |
| fabric | 1,005 | 108 | none | none | none |

## Clouds

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| aws-cli | 2,359,254 | 2,455 | `~/.aws` (20 KB) | none | none |
| aws-sam-cli | 77,257 |  | `~/.aws-sam` (137 B)<br>`~/.cookiecutter_replay` (711 B) | none | none |
| aws-vault | 46,497 |  | `~/.aws` (15 B)<br>`~/.awsvault` (720 B) | none | none |
| azure-cli | 282,711 | 837 | `~/.azure` (13 KB)<br>`~/.cache/Microsoft` (36 B) | none | none |
| azcopy | 108,938 |  | `~/.azcopy` (1 KB) | none | none |
| google-cloud-cli |  | 1,435 | `~/.config/gcloud` (39 KB) | none | none |
| doctl | 56,065 |  | none | none | none |
| hcloud | 23,528 | 79 | `~/.config/hcloud` (131 B) | none | none |
| scaleway-cli | 7,835 |  | `~/.cache/scw` (0 B)<br>`~/.config/scw` (4 KB) | none | none |
| oci-cli | 46,554 |  | none | none | none |
| openstackclient | 7,195 | 360 | none | `~/.cache/python-entrypoints` (122 KB) | none |
| flyctl | 202,758 |  | `~/.cache/goimports` (0 B)<br>`~/.fly` (1 KB) | none | none |
| heroku-cli | 18,626 |  | `~/.cache/heroku` (21 B)<br>`~/.local/share/@oclif` (97 B) | `~/.gitconfig` (72 B) | none |
| cloudflared | 372,434 |  | none | none | none |
| rclone | 248,589 | 10,482 | `~/.config/rclone` (110 B) | none | none |
| s3cmd | 10,408 | 810 | `~/.s3cfg` (2 KB) | none | none |
| minio-client | 5,536 |  | `~/.mcli` (2 KB) | none | none |

## CI, CD and forges

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| github-cli | 3,488,152 | 10,069 | `~/.config/gh` (2 KB) | none | none |
| glab | 467,687 | 897 | `~/.config/glab-cli` (10 KB) | none | none |
| tea | 11,480 |  | `~/.config/tea` (0 B) | none | none |
| git | 1,405,532 | 189,787 | none | `~/.gitconfig` (49 B) | none |
| git-lfs | 275,799 | 5,647 | none | `~/.gitconfig` (126 B) | none |
| lazygit | 338,502 | 1,314 | `~/.config/lazygit` (0 B)<br>`~/.local/state/lazygit` (261 B) | none | none |
| tig | 16,593 | 3,185 | none | none | none |
| pre-commit | 126,215 | 544 | `~/.cache/pre-commit` (24 KB) | none | none |
| act | 65,949 |  | `~/.cache/act` (36 B)<br>`~/.cache/actcache` (16 KB)<br>`~/.config/act` (0 B) | none | none |
| actionlint | 235,806 |  | none | none | none |
| gitlab-runner | 29,289 | 1,702 | `~/.gitlab-runner` (14 B) | none | `/etc/gitlab-runner` (14 B)<br>`/var/lib/gitlab-runner` (0 B) |
| jenkins-cli |  |  | `~/.jenkins` (70 MB) | `~/.java` (10 KB) | `/var/cache/jenkins` (0 B)<br>`/var/lib/jenkins` (0 B) |
| circleci-cli | 28,235 |  | `~/.config/circleci` (48 B)<br>`~/.local/state/circleci` (0 B) | none | none |
| goreleaser | 25,333 |  | none | none | none |
| dagger | 5,935 |  | `~/.local/state/dagger` (26 B) | none | none |
| sonar-scanner | 44,289 |  | `~/.sonar` (0 B) | none | none |
| jfrog-cli | 85,027 |  | `~/.jfrog` (516 B) | none | none |
| just | 449,826 | 687 | none | none | none |
| go-task | 93,991 |  | none | none | none |
| make | 96,499 | 167,253 | none | none | none |
| commitizen | 15,341 |  | none | none | none |
| renovate | 22,646 |  | none | none | none |

## Secrets and security

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| vault | 60,097 |  | `~/.vault-token` (4 B) | `~/.cache/snowflake` (0 B) | `/var/lib/vault` (0 B) |
| openbao | 7,725 |  | `~/.vault-token` (4 B) | none | `/usr/lib/openbao` (0 B)<br>`/var/lib/openbao` (0 B) |
| sops | 100,626 | 156 | `~/.config/sops` (2 KB) | none | none |
| age | 86,680 | 1,656 | none | none | none |
| pass | 6,261 | 4,899 | none | `~/.gnupg` (65 KB)<br>`~/.password-store` (5 B) | none |
| bitwarden-cli | 53,258 |  | `~/.config/Bitwarden CLI` (8 KB) | none | none |
| 1password-cli |  |  | `~/.config/op` (0 B) | none | none |
| trivy | 153,902 |  | `~/.cache/trivy` (2 GB) | none | none |
| grype | 37,790 |  | `~/.cache/grype` (8 GB) | none | none |
| syft | 40,486 |  | `~/.cache/syft` (0 B) | none | none |
| cosign | 65,310 |  | `~/.sigstore` (20 KB) | none | none |
| gitleaks | 152,181 | 215 | none | none | none |
| trufflehog | 70,603 |  | none | none | none |
| semgrep | 82,845 |  | `~/.cache/semgrep_version` (822 B)<br>`~/.semgrep` (445 B) | none | none |
| snyk | 17,828 |  | `~/.cache/pkg` (140 KB)<br>`~/.cache/snyk` (81 MB)<br>`~/.snyk` (223 B) | `~/.config/configstore` (15 B) | none |
| nuclei | 18,488 |  | `~/.cache/nuclei` (0 B)<br>`~/.config/nuclei` (19 KB)<br>`~/.config/uncover` (219 B)<br>`~/nuclei-templates` (0 B) | none | none |
| mkcert | 309,565 | 810 | `~/.local/share/mkcert` (4 KB) | none | `/etc/ca-certificates/extracted/cadir/074d44b6.0` (28 B)<br>`/etc/ca-certificates/extracted/cadir/81c3f858.0` (28 B)<br>`/etc/ca-certificates/extracted/cadir/mkcert_root_abef45d86fa6.pem` (2 KB)<br>`/etc/ca-certificates/trust-source/anchors/mkcert_development_CA_318932609598190072948702364235411836283.crt` (2 KB)<br>`/etc/ssl/certs/074d44b6.0` (66 B)<br>`/etc/ssl/certs/81c3f858.0` (66 B)<br>`/etc/ssl/certs/mkcert_root_abef45d86fa6.pem` (66 B) |
| step-cli | 11,348 |  | `~/.step` (4 KB) | none | none |
| certbot | 38,923 | 22,548 | none | none | `/etc/letsencrypt` (0 B)<br>`/var/lib/letsencrypt` (0 B)<br>`/var/log/letsencrypt` (2 KB) |
| lego | 5,552 | 179 | none | none | none |
| nmap | 276,032 | 54,169 | none | none | none |
| zenmap |  | 1,110 | `~/.zenmap` (3 KB) | none | none |
| lynis | 2,299 | 2,691 | `~/lynis-report.dat` (703 B)<br>`~/lynis.log` (224 KB) | none | `/var/log/lynis-report.dat` (703 B)<br>`/var/log/lynis.log` (227 KB) |
| opa | 20,516 |  | none | none | none |
| conftest | 13,142 |  | none | none | none |
| wireshark-cli | 53,648 | 7,055 | none | none | none |
| wireshark-qt |  | 11,535 | `~/.config/wireshark` (0 B) | none | `/usr/lib/libvsscript.so` (26 B) |

## Monitoring and logs

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| prometheus | 19,394 | 928 | none | none | none |
| alertmanager |  | 194 | none | none | none |
| logcli | 13,249 |  | none | none | none |
| k6 | 69,052 |  | `~/.config/k6` (36 B) | none | none |
| htop | 251,860 | 110,333 | `~/.config/htop` (0 B) | none | none |
| btop | 152,314 | 24,463 | `~/.config/btop` (0 B) | none | none |
| bpytop | 1,337 | 1,526 | `~/.config/bpytop` (3 KB) | none | none |
| glances | 46,987 | 3,699 | `~/.local/share/glances` (1 KB) | none | none |
| bottom | 37,531 | 349 | `~/.config/bottom` (16 KB) | none | none |
| atop | 560 | 9,306 | none | none | none |
| iotop |  | 31,221 | none | none | none |
| nvtop | 8,371 | 5,051 | none | none | none |
| lnav | 9,013 | 2,384 | `~/.config/lnav` (387 KB) | none | none |
| goaccess | 4,550 | 1,879 | none | none | none |
| ncdu | 35,708 | 26,405 | none | none | none |
| sysstat | 383 | 49,511 | none | none | none |
| fio | 6,409 | 5,211 | none | none | `/var/lib/rpcbind` (0 B) |
| stress-ng | 38,621 | 4,017 | none | none | none |

## Remote access and network

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| openssh | 62,793 | 297,004 | none | `~/.ssh/known_hosts` (807 B)<br>`~/.ssh/known_hosts.old` (85 B) | none |
| mosh | 65,265 | 5,908 | none | `~/.ssh/known_hosts` (85 B) | none |
| sshfs | 9,530 | 54,974 | none | `~/.ssh/known_hosts` (85 B) | none |
| sshuttle | 28,450 | 674 | none | none | none |
| sshpass | 81,412 | 13,238 | none | `~/.ssh/known_hosts` (85 B) | none |
| autossh | 12,601 | 2,705 | none | `~/.ssh/known_hosts` (85 B) | none |
| teleport | 11,565 |  | `~/.tsh` (0 B) | none | none |
| tailscale | 171,280 | 22,049 | `~/.local/share/tailscale` (3 KB) | none | `/var/lib/tailscale` (3 KB) |
| wireguard-tools | 36,444 | 24,620 | none | none | none |
| openvpn | 47,936 | 26,174 | none | none | `/etc/openvpn` (0 B) |
| rsync | 161,028 | 161,469 | none | `~/.ssh/known_hosts` (85 B) | none |
| lftp | 16,601 | 6,577 | `~/.config/lftp` (0 B)<br>`~/.local/share/lftp` (0 B) | `~/.ssh/known_hosts` (85 B) | none |
| filezilla |  | 10,029 | `~/.cache/filezilla` (15 KB)<br>`~/.config/filezilla` (35 KB) | `~/.cache/glycin` (0 B) | none |
| putty | 22,833 | 3,215 | `~/.putty` (281 B) | `~/.cache/glycin` (0 B) | none |
| remmina |  | 17,549 | `~/.cache/remmina` (0 B)<br>`~/.config/remmina` (3 KB)<br>`~/.local/share/remmina` (0 B) | `~/.cache/glycin` (0 B)<br>`~/.config/autostart` (193 B) | none |
| tigervnc |  | 3,871 | `~/.config/tigervnc` (0 B)<br>`~/.local/share/tigervnc` (0 B)<br>`~/.local/state/tigervnc` (0 B) | `~/.fltk` (94 B) | `/etc/fltk` (94 B)<br>`/usr/lib/libvsscript.so` (26 B) |
| freerdp | 40,888 | 2,147 | none | none | `/usr/lib/libvsscript.so` (26 B) |
| anydesk |  | 6,049 | `~/.anydesk` (46 KB) | `~/.cache/glycin` (0 B) | none |
| rustdesk |  |  | `~/.config/rustdesk` (1 KB)<br>`~/.local/share/logs` (8 KB) | `~/.cache/mesa_shader_cache` (2 MB) | `/usr/lib/libvsscript.so` (26 B) |
| mtr | 37,569 | 11,583 | none | none | none |
| bind | 17,207 | 250,008 | none | none | none |
| doggo | 11,916 |  | none | none | none |
| iperf3 | 93,071 | 19,689 | none | none | none |
| tcpdump | 12,995 | 55,479 | none | none | none |
| socat | 65,500 | 93,420 | none | none | none |
| termshark | 526 | 241 | `~/.cache/termshark` (4 MB)<br>`~/.config/termshark` (150 B) | none | none |
| ngrok |  |  | `~/.config/ngrok` (37 B) | none | none |

## Databases and queues

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| postgresql | 176,907 | 8,602 | `~/.psql_history` (0 B) | none | none |
| pgcli | 15,129 | 262 | `~/.config/pgcli` (11 KB) | none | none |
| mycli | 31,258 | 457 | `~/.config/io.datasette.llm` (0 B)<br>`~/.mycli.log` (0 B)<br>`~/.myclirc` (25 KB) | none | none |
| mariadb-clients | 110,751 | 34,813 | `~/.mariadb_history` (0 B) | none | none |
| redis | 350,340 | 14,058 | none | none | `/var/lib/valkey` (0 B) |
| mongosh | 126,321 |  | `~/.mongodb` (16 KB) | none | none |
| dbeaver |  | 3,323 | `~/.eclipse` (223 KB) | none | `/usr/share/dbeaver` (2 MB) |
| pgadmin4 |  | 791 | `~/.config/pgadmin4` (2 MB)<br>`~/.pgadmin` (196 KB) | `~/.cache/fontconfig` (22 KB)<br>`~/.cache/mesa_shader_cache` (0 B)<br>`~/.cache/mesa_shader_cache_db` (1 MB)<br>`~/.local/share/pki` (64 KB) | `/etc/default/locale` (14 B)<br>`/etc/machine-id` (33 B)<br>`/etc/vconsole.conf` (16 B)<br>`/var/cache/private` (0 B)<br>`/var/lib/private` (0 B)<br>`/var/lib/systemd/catalog`<br>`/var/lib/systemd/coredump`<br>`/var/lib/systemd/deb-systemd-helper-enabled/dbus-org.freedesktop.timesync1.service`<br>`/var/lib/systemd/deb-systemd-helper-enabled/sysinit.target.wants`<br>`/var/lib/systemd/deb-systemd-helper-enabled/systemd-time-wait-sync.service.dsh-also`<br>`/var/lib/systemd/deb-systemd-helper-enabled/systemd-timesyncd.service.dsh-also`<br>`/var/lib/systemd/ephemeral-trees`<br>`/var/lib/systemd/network`<br>`/var/lib/systemd/pstore`<br>`/var/log/README` (39 B)<br>`/var/log/journal`<br>`/var/log/private` (0 B) |
| kcat | 10,418 | 128 | none | none | none |
| mosquitto | 25,443 | 5,121 | none | none | none |
| etcd | 9,025 | 259 | none | none | `/var/lib/etcd` (0 B) |
| consul |  |  | none | none | none |
| nomad | 3 |  | none | none | `/usr/lib/nomad` (0 B)<br>`/var/lib/nomad` (0 B) |

## Backups and virtual machines

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| restic | 32,038 | 5,560 | `~/.cache/restic` (1 KB) | none | none |
| borg | 4,756 | 8,461 | `~/.cache/borg` (45 KB)<br>`~/.config/borg` (48 B) | none | none |
| borgmatic | 2,334 | 1,320 | none | none | none |
| kopia | 2,439 |  | `~/.cache/kopia` (42 KB)<br>`~/.config/kopia` (0 B) | none | none |
| duplicity | 2,747 | 12,899 | `~/.cache/duplicity` (7 KB) | none | none |
| qemu | 256,480 | 31,392 | none | none | none |
| libvirt | 20,232 | 21,420 | `~/.cache/libvirt` (0 B) | `~/.config/libvirt` (0 B) | none |
| virt-manager | 7,021 | 14,154 | `~/.cache/virt-manager` (7 KB) | `~/.cache/glycin` (0 B)<br>`~/.config/dconf` (443 B) | none |
| virtualbox |  | 1,086 | `~/.config/VirtualBox` (39 KB) | none | none |
| quickemu |  | 235 | none | none | none |

## Shell and terminal

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| tmux | 673,191 | 52,806 | none | none | none |
| screen | 14,901 | 56,043 | `~/.screen` (0 B) | none | none |
| zellij | 75,020 |  | `~/.cache/zellij` (31 KB)<br>`~/.config/zellij` (16 KB)<br>`~/.local/share/zellij` (332 B) | none | none |
| byobu | 9,854 | 4,423 | `~/.config/byobu` (8 KB) | `~/.bashrc` (changed) | `/usr/lib/python3.14/site-packages/__pycache__/snack.cpython-314.pyc` (50 KB) |
| zsh | 243,576 | 19,924 | `~/.zcompdump` (46 KB) | none | none |
| fish | 161,316 | 6,083 | `~/.cache/fish` (0 B)<br>`~/.config/fish` (172 B)<br>`~/.local/share/fish` (0 B) | none | none |
| nushell | 50,718 |  | `~/.config/nushell` (1 KB) | none | none |
| powershell | 180,990 | 1,192 | `~/.cache/powershell` (69 KB)<br>`~/.local/share/powershell` (0 B) | none | none |
| starship | 320,436 | 1,099 | `~/.cache/starship` (0 B)<br>`~/.config/starship.toml` (4 KB) | none | none |
| fzf | 636,204 | 11,136 | none | none | none |
| atuin | 225,002 | 264 | `~/.atuin` (555 KB) | none | none |
| zoxide | 208,444 | 2,709 | `~/.local/share/zoxide` (27 B) | none | none |
| direnv | 150,631 | 1,248 | `~/.local/share/direnv` (24 B) | none | none |
| tealdeer | 34,955 | 1,035 | `~/.cache/tealdeer` (0 B)<br>`~/.config/tealdeer` (762 B) | none | none |
| bat | 214,657 | 6,874 | `~/.cache/bat` (1 MB)<br>`~/.config/bat` (1 KB) | none | none |
| jq | 832,422 | 141,350 | none | none | none |
| yq | 645,225 | 1,964 | none | none | none |
| shellcheck | 352,476 | 5,425 | none | none | none |
| shfmt | 96,479 | 732 | none | none | none |
| bats | 122,455 | 235 | none | none | none |
| ranger | 5,623 | 2,690 | `~/.cache/ranger` (0 B)<br>`~/.config/ranger` (114 KB)<br>`~/.local/share/ranger` (0 B) | none | none |
| mc | 19,706 | 51,384 | `~/.cache/mc` (0 B)<br>`~/.config/mc` (0 B)<br>`~/.local/share/mc` (0 B) | none | none |
| neovim | 499,922 | 11,118 | `~/.local/share/nvim` (0 B)<br>`~/.local/state/nvim` (176 B) | none | none |
| vim | 302,507 | 99,005 | `~/.cache/vim` (0 B) | `~/.viminfo` (744 B) | none |
| ripgrep | 777,668 | 15,043 | none | none | none |
| httpie | 71,353 | 1,031 | `~/.config/httpie` (277 B) | none | none |
| curl | 799,811 | 223,789 | none | none | none |
| wget | 319,657 | 292,541 | none | none | none |
| asciinema | 15,306 | 553 | none | none | none |
| mise | 925,720 |  | `~/.cache/mise` (56 MB)<br>`~/.config/mise` (20 B)<br>`~/.local/share/mise` (193 MB)<br>`~/.local/state/mise` (37 B) | none | none |
| asdf | 95,832 |  | `~/.asdf` (0 B) | none | none |

## Languages and API clients

| Tool | Homebrew installs | Debian machines | Left in the home (observed) | Shared with other apps | Left in the system |
|---|---|---|---|---|---|
| uv | 2,289,287 |  | `~/.cache/uv` (54 MB)<br>`~/.local/share/uv` (1 B) | `~/.local/bin` (0 B) | none |
| pipx | 852,661 | 16,180 | `~/.cache/pip` (3 MB)<br>`~/.cache/pipx` (186 B)<br>`~/.local/share/man` (0 B)<br>`~/.local/share/pipx` (12 MB)<br>`~/.local/state/pipx` (5 KB) | `~/.local/bin` (0 B) | none |
| poetry | 94,502 | 627 | `~/.cache/pypoetry` (9 MB)<br>`~/.cache/virtualenv` (5 MB) | none | none |
| pyenv | 678,166 | 540 | `~/.pyenv` (7 B) | none | none |
| go | 1,711,683 | 10,421 | `~/.cache/go-build` (78 MB)<br>`~/.config/go` (64 KB)<br>`~/go` (42 MB) | none | none |
| npm | 3,515,829 | 20,548 | `~/.npmrc` (11 B) | `~/.npm` (31 KB) | none |
| nvm | 511,617 |  | `~/.nvm` (248 MB) | none | none |
| maven | 309,249 | 3,686 | none | `~/.m2` (3 MB) | none |
| gradle | 213,128 | 1,687 | `~/.gradle` (685 KB) | none | none |
| postman |  |  | `~/.config/Postman` (5 MB)<br>`~/Postman` (0 B) | `~/.cache/fontconfig` (45 KB)<br>`~/.cache/mesa_shader_cache` (2 MB)<br>`~/.pki` (64 KB) | none |
| insomnia |  |  | `~/.config/Insomnia` (2 MB) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.config/mimeapps.list` (132 B)<br>`~/.local/share/pki` (64 KB) | none |
| bruno |  |  | `~/.config/bruno` (3 MB)<br>`~/bruno` (0 B) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/pki` (64 KB) | none |
| grpcurl | 30,591 |  | none | none | none |
| code |  | 19,385 | `~/.cache/Microsoft` (36 B)<br>`~/.config/Code` (28 MB)<br>`~/.copilot` (24 KB)<br>`~/.vscode` (800 B)<br>`~/.vscode-shared` (12 KB) | `~/.cache/mesa_shader_cache` (2 MB)<br>`~/.local/share/pki` (64 KB) | none |
