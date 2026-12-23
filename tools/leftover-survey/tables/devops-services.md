# Raw results: services of a server, `survey_services.py report`

Generated from `data/raw-results-devops-2026-12-23.tar.xz`; see
[FINDINGS-devops.md](../FINDINGS-devops.md) for the method, the limits and what
it means.

"Ran" says whether the service was running before it was removed.

## Containers

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| docker | docker | yes | `/opt/containerd` (0 B)<br>`/var/lib/containerd` (12 MB)<br>`/var/lib/docker` (213 KB) | `/opt/containerd` (0 B)<br>`/var/lib/containerd` (12 MB)<br>`/var/lib/docker` (213 KB) | none |
| docker.io | Debian | yes | `/etc/cni` (0 B)<br>`/var/lib/containerd` (138 KB)<br>`/var/lib/docker` (8 MB) | `/etc/cni` (0 B)<br>`/var/lib/containerd` (138 KB)<br>`/var/lib/docker` (0 B) | none |
| podman | Debian | yes | `/var/lib/containers` (8 MB) | `/var/lib/containers` (8 MB) | none |
| containerd | Debian | yes | `/etc/cni` (0 B)<br>`/var/lib/containerd` (12 MB) | `/etc/cni` (0 B)<br>`/var/lib/containerd` (12 MB) | none |
| lxc | Debian | no | none | none | `dnsmasq` |
| incus | Debian | yes | `/etc/dnsmasq.d` (0 B)<br>`/etc/subgid-` (0 B)<br>`/etc/subuid-` (0 B)<br>`/root/.cache` (0 B)<br>`/root/.config` (208 B)<br>`/var/cache/incus` (137 KB)<br>`/var/lib/incus` (24 MB)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/incus` (2 KB) | `/etc/dnsmasq.d` (0 B)<br>`/etc/subgid-` (0 B)<br>`/etc/subuid-` (0 B)<br>`/root/.cache` (0 B)<br>`/root/.config` (208 B)<br>`/var/lib/incus` (0 B) | `dnsmasq` |
| kubernetes | kubernetes | no | `/etc/kubernetes` (57 KB) | `/etc/kubernetes` (57 KB) | none |
| snapd | Debian | yes | `/var/cache/snapd` (257 B)<br>`/var/lib/snapd` (4 KB) | none | none |

## Web servers and proxies

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| nginx | Debian | yes | `/etc/nginx` (29 KB)<br>`/var/lib/nginx` (0 B)<br>`/var/log/nginx` (302 B)<br>`/var/www` (615 B) | `/var/www` (615 B) | none |
| nginx.org | nginx | yes | `/etc/nginx` (10 KB)<br>`/var/cache/nginx` (0 B)<br>`/var/log/nginx` (2 KB) | none | `nginx` |
| apache2 | Debian | yes | `/etc/apache2` (88 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/apache2` (0 B)<br>`/var/log/apache2` (1 KB)<br>`/var/www` (10 KB) | `/var/lib/apache2` (0 B) | none |
| caddy | Debian | yes | `/root/.step` (0 B)<br>`/var/lib/caddy` (5 KB)<br>`/var/log/caddy` (0 B) | `/root/.step` (0 B) | `caddy` |
| haproxy | Debian | yes | `/var/lib/haproxy` (0 B) | `/var/lib/haproxy` (0 B) | none |
| squid | Debian | yes | `/var/log/squid` (6 KB) | `/var/log/squid` (6 KB) | none |
| varnish | Debian | yes | `/etc/varnish` (1 KB) | none | `varnish`<br>`varnishlog`<br>`vcache` |
| php-fpm | Debian | yes | `/etc/php` (164 KB)<br>`/var/lib/php` (0 B)<br>`/var/log/php8.4-fpm.log` (564 B) | `/var/log/php8.4-fpm.log` (564 B) | none |
| tomcat11 | Debian | yes | `/etc/.java` (0 B)<br>`/etc/default/tomcat11` (928 B)<br>`/etc/logrotate.d/tomcat11` (150 B)<br>`/etc/ssl/certs/java` (165 KB)<br>`/etc/tomcat11` (190 KB)<br>`/var/log/tomcat11` (6 KB) | none | `tomcat` |
| certbot | Debian | yes | `/etc/letsencrypt` (2 KB)<br>`/var/lib/letsencrypt` (0 B)<br>`/var/log/letsencrypt` (7 KB) | `/var/lib/letsencrypt` (0 B) | none |

## Databases and queues

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| postgresql | Debian | yes | `/etc/apt/apt.conf.d/02autoremove-postgresql` (496 B)<br>`/etc/default/sysstat` (284 B)<br>`/etc/locale.conf` (35 B)<br>`/etc/locale.gen` (9 KB)<br>`/etc/postgresql` (40 KB)<br>`/etc/postgresql-common` (4 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/cache/postgresql` (0 B)<br>`/var/lib/postgresql` (46 MB)<br>`/var/log/postgresql` (1 KB) | none | `postgres` |
| mariadb | Debian | yes | `/etc/mysql` (10 KB)<br>`/var/lib/mysql` (142 MB) | `/etc/mysql` (544 B)<br>`/var/lib/mysql` (142 MB) | `mysql` |
| mysql | mysql | yes | `/etc/mysql` (6 KB)<br>`/var/lib/mysql` (190 MB)<br>`/var/lib/mysql-files` (0 B)<br>`/var/lib/mysql-keyring` (0 B)<br>`/var/log/mysql` (4 KB) | `/var/lib/mysql` (190 MB)<br>`/var/lib/mysql-files` (0 B)<br>`/var/lib/mysql-keyring` (0 B)<br>`/var/log/mysql` (4 KB) | `mysql` |
| redis | Debian | yes | `/var/lib/redis` (98 B)<br>`/var/log/redis` (1 KB) | none | none |
| valkey | Debian | yes | `/var/lib/valkey` (99 B)<br>`/var/log/valkey` (1 KB) | none | none |
| mongodb | mongodb | yes | `/root/.mongodb` (5 KB)<br>`/var/lib/mongodb` (200 MB)<br>`/var/log/mongodb` (30 KB) | `/root/.mongodb` (5 KB)<br>`/var/lib/mongodb` (200 MB)<br>`/var/log/mongodb` (30 KB) | `mongodb` |
| memcached | Debian | yes | `/etc/memcached.conf` (1 KB) | none | none |
| rabbitmq | Debian | yes | `/etc/rabbitmq` (557 B)<br>`/var/lib/rabbitmq` (74 KB)<br>`/var/log/rabbitmq` (27 KB) | none | `rabbitmq` |
| mosquitto | Debian | yes | `/var/lib/mosquitto` (146 B)<br>`/var/log/mosquitto` (991 B) | none | none |
| etcd | Debian | yes | `/var/lib/etcd` (77 MB) | none | none |
| influxdb | influxdata | yes | `/etc/apt/sources.list.d/influxdata.list.ucf-dist` (780 B)<br>`/etc/default/influxdb2` (46 B)<br>`/etc/influxdb` (86 B)<br>`/root/.influxdbv2` (496 B)<br>`/var/lib/influxdb` (184 KB) | `/etc/apt/sources.list.d/influxdata.list.ucf-dist` (780 B)<br>`/etc/default/influxdb2` (46 B)<br>`/etc/influxdb` (86 B)<br>`/root/.influxdbv2` (496 B)<br>`/var/lib/influxdb` (184 KB) | `influxdb` |
| elasticsearch | elastic | yes | `/etc/elasticsearch` (51 KB)<br>`/var/lib/elasticsearch` (136 KB) | `/var/lib/elasticsearch` (136 KB) | none |
| openldap | Debian | yes | `/etc/ldap/slapd.d` (39 KB)<br>`/var/backups/slapd-2.6.10+dfsg-1` (39 KB)<br>`/var/lib/ldap` (44 KB) | `/var/backups/slapd-2.6.10+dfsg-1` (39 KB)<br>`/var/lib/ldap` (44 KB) | `openldap` |

## Monitoring and logs

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| prometheus | Debian | yes | `/etc/lighttpd` (56 B)<br>`/etc/nvme` (289 B)<br>`/var/lib/prometheus` (84 KB)<br>`/var/lib/smartmontools` (473 KB) | none | `prometheus`<br>`uuidd` |
| prometheus-node-exporter | Debian | yes | `/etc/nvme` (289 B)<br>`/var/lib/prometheus` (437 B)<br>`/var/lib/smartmontools` (473 KB) | none | `prometheus`<br>`uuidd` |
| prometheus-alertmanager | Debian | yes | `/var/lib/prometheus` (0 B) | none | `prometheus` |
| grafana | grafana | yes | `/etc/grafana` (123 KB)<br>`/var/lib/grafana` (661 MB)<br>`/var/log/grafana` (314 KB) | `/etc/grafana` (123 KB)<br>`/var/lib/grafana` (661 MB)<br>`/var/log/grafana` (314 KB) | `grafana` |
| loki | grafana | yes | none | none | `loki` |
| alloy | grafana | yes | `/var/lib/alloy` (5 KB) | `/var/lib/alloy` (5 KB) | `alloy` |
| telegraf | influxdata | yes | `/etc/apt/sources.list.d/influxdata.list.ucf-dist` (780 B)<br>`/etc/telegraf` (1 MB)<br>`/var/lib/telegraf` (3 B) | `/etc/apt/sources.list.d/influxdata.list.ucf-dist` (780 B)<br>`/etc/telegraf` (607 KB)<br>`/var/lib/telegraf` (3 B) | `telegraf` |
| kibana | elastic | yes | `/etc/kibana` (9 KB)<br>`/var/lib/kibana` (36 B) | `/var/lib/kibana` (36 B) | none |
| filebeat | elastic | yes | `/etc/filebeat` (1 MB)<br>`/var/lib/filebeat` (95 B)<br>`/var/log/filebeat` (1 KB) | `/etc/filebeat` (625 B)<br>`/var/lib/filebeat` (95 B)<br>`/var/log/filebeat` (1 KB) | none |
| zabbix-server | zabbix | yes | `/etc/php` (2 KB)<br>`/var/lib/php` (0 B)<br>`/var/lib/snmp` (0 B)<br>`/var/log/zabbix` (8 KB) | none | `zabbix` |
| zabbix-agent2 | zabbix | yes | `/var/log/zabbix` (7 KB) | none | `zabbix` |
| icinga2 | Debian | yes | `/etc/icinga2` (32 KB)<br>`/etc/nagios-plugins` (18 KB)<br>`/var/cache/icinga2` (725 B)<br>`/var/lib/icinga2` (48 KB)<br>`/var/lib/nagios` (0 B)<br>`/var/log/icinga2` (629 B) | `/var/lib/nagios` (0 B) | `nagios` |
| munin | Debian | yes | `/etc/munin` (96 KB)<br>`/var/cache/munin` (4 MB)<br>`/var/lib/man-db` (0 B)<br>`/var/lib/munin` (12 MB)<br>`/var/lib/munin-node` (3 KB)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/munin` (245 KB) | `/etc/munin` (0 B)<br>`/var/cache/munin` (4 MB)<br>`/var/lib/munin` (12 MB) | `munin` |
| monit | Debian | yes | `/var/lib/monit` (440 B)<br>`/var/log/monit.log` (570 B) | none | none |
| collectd | Debian | yes | `/etc/.java` (0 B)<br>`/etc/owfs.conf` (1 KB)<br>`/etc/ssl/certs/java` (165 KB)<br>`/var/lib/collectd` (27 MB)<br>`/var/log/fontconfig.log` (605 B) | none | `Debian-ow` |
| snmpd | Debian | yes | `/var/agentx` (0 B)<br>`/var/lib/snmp` (1 KB) | `/var/agentx` (0 B) | none |
| sysstat | Debian | yes | `/etc/default/sysstat` (284 B)<br>`/var/log/sysstat` (15 KB) | none | none |
| rsyslog | Debian | yes | `/etc/logrotate.d/rsyslog.disabled` (248 B)<br>`/var/log/kern.log` (175 KB)<br>`/var/log/syslog` (176 KB)<br>`/var/log/user.log` (52 B) | `/var/log/kern.log` (175 KB)<br>`/var/log/syslog` (176 KB)<br>`/var/log/user.log` (52 B) | none |
| cockpit | Debian | yes | `/etc/chatscripts` (2 KB)<br>`/etc/cockpit` (3 KB)<br>`/etc/issue.d` (23 B)<br>`/etc/motd.d` (23 B)<br>`/etc/ppp` (25 KB)<br>`/etc/systemd/system/ModemManager` (9 B)<br>`/var/cache/cracklib` (451 KB)<br>`/var/cache/swcatalog` (30 KB)<br>`/var/lib/NetworkManager` (1007 B)<br>`/var/lib/PackageKit` (32 KB)<br>`/var/lib/sgml-base` (287 B)<br>`/var/lib/udisks2` (0 B) | `/etc/cockpit` (3 KB)<br>`/etc/issue.d` (0 B)<br>`/etc/motd.d` (0 B)<br>`/etc/systemd/system/ModemManager` (9 B)<br>`/var/lib/udisks2` (0 B) | `dnsmasq`<br>`polkitd` |
| webmin | webmin | yes | none | none | none |

## CI and forges

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| jenkins | jenkins | yes | `/etc/.java` (0 B)<br>`/etc/ssl/certs/java` (165 KB)<br>`/var/cache/jenkins` (63 MB)<br>`/var/lib/jenkins` (34 KB) | none | none |
| gitlab-runner | gitlab-runner | yes | `/etc/gitlab-runner` (112 B) | `/etc/gitlab-runner` (112 B) | `gitlab-runner` |
| rundeck | rundeck | yes | `/etc/.java` (0 B)<br>`/etc/rundeck` (24 KB)<br>`/etc/ssl/certs/java` (165 KB)<br>`/var/lib/rundeck` (8 MB)<br>`/var/log/rundeck` (57 KB) | `/etc/rundeck` (145 B)<br>`/var/lib/rundeck` (8 MB)<br>`/var/log/rundeck` (57 KB) | `rundeck`<br>`uuidd` |

## Configuration and secrets

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| puppet-agent | Debian | yes | `/etc/lighttpd` (56 B)<br>`/etc/puppet` (568 B)<br>`/var/cache/puppet` (6 KB)<br>`/var/lib/puppet` (0 B) | none | `puppet` |
| salt-minion | salt | yes | `/etc/salt` (67 KB)<br>`/root/.local` (0 B)<br>`/var/cache/salt` (0 B)<br>`/var/log/salt` (683 B) | `/etc/salt` (6 B)<br>`/root/.local` (0 B)<br>`/var/cache/salt` (0 B)<br>`/var/log/salt` (683 B) | `salt` |
| vault | hashicorp | yes | `/opt/vault` (16 KB)<br>`/root/.cache` (0 B) | `/opt/vault` (16 KB)<br>`/root/.cache` (0 B) | `vault` |
| consul | hashicorp | no | `/opt/consul` (64 MB) | `/opt/consul` (64 MB) | none |
| nomad | hashicorp | yes | `/opt/nomad` (98 KB) | `/opt/nomad` (99 KB) | none |
| boundary | hashicorp | no | none | none | none |

## Security and access

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| openssh-server | Debian | yes | `/etc/ssh/ssh_host_ecdsa_key` (505 B)<br>`/etc/ssh/ssh_host_ecdsa_key.pub` (173 B)<br>`/etc/ssh/ssh_host_ed25519_key` (399 B)<br>`/etc/ssh/ssh_host_ed25519_key.pub` (93 B)<br>`/etc/ssh/ssh_host_rsa_key` (3 KB)<br>`/etc/ssh/ssh_host_rsa_key.pub` (565 B)<br>`/etc/ssh/sshd_config` (3 KB)<br>`/var/lib/wtmpdb` (17 B) | none | none |
| fail2ban | Debian | yes | `/etc/logrotate.d/rsyslog.disabled` (248 B)<br>`/var/lib/fail2ban` (72 KB)<br>`/var/log/fail2ban.log` (2 KB)<br>`/var/log/kern.log` (79 KB)<br>`/var/log/syslog` (80 KB) | `/var/log/kern.log` (79 KB)<br>`/var/log/syslog` (80 KB) | none |
| crowdsec | Debian | yes | `/etc/crowdsec` (53 KB)<br>`/var/lib/crowdsec` (8 MB)<br>`/var/log/crowdsec.log` (44 KB)<br>`/var/log/crowdsec_api.log` (1 KB) | none | none |
| ufw | Debian | yes | `/etc/ufw` (20 KB) | none | none |
| firewalld | Debian | yes | `/etc/firewalld` (5 KB)<br>`/var/lib/sgml-base` (287 B)<br>`/var/log/firewalld` (0 B) | `/etc/firewalld` (353 B)<br>`/var/log/firewalld` (0 B) | `polkitd` |
| nftables | Debian | yes | none | none | none |
| clamav | Debian | yes | `/etc/clamav` (3 KB)<br>`/etc/logrotate.d/clamav-daemon` (382 B)<br>`/etc/logrotate.d/clamav-freshclam` (409 B)<br>`/etc/systemd/system/clamav-daemon.service.d` (93 B)<br>`/var/lib/clamav` (90 B)<br>`/var/log/clamav` (3 KB) | none | none |
| auditd | Debian | no | `/etc/audit` (3 KB) | none | none |
| wazuh-agent | wazuh | no | `/var/ossec` (6 KB) | none | none |
| sssd | Debian | no | `/var/cache/cracklib` (451 KB) | none | `sssd` |
| teleport | teleport | yes | `/etc/teleport.yaml` (451 B)<br>`/opt/teleport` (0 B)<br>`/root/.tsh` (0 B)<br>`/var/lib/teleport` (207 KB) | `/etc/teleport.yaml` (451 B)<br>`/opt/teleport` (0 B)<br>`/root/.tsh` (0 B)<br>`/var/lib/teleport` (211 KB) | none |
| openvpn | Debian | yes | `/etc/openvpn` (2 KB)<br>`/var/lib/sgml-base` (287 B) | `/etc/openvpn` (636 B) | `polkitd` |
| wireguard | Debian | yes | `/etc/wireguard` (138 B) | `/etc/wireguard` (138 B) | none |
| strongswan | Debian | yes | none | none | none |
| tailscale | tailscale | yes | `/var/cache/tailscale` (0 B)<br>`/var/lib/tailscale` (2 KB) | `/var/cache/tailscale` (0 B) | none |
| netbird | netbird | yes | `/etc/systemd/networkd.conf.d` (0 B)<br>`/var/lib/netbird` (2 KB)<br>`/var/log/netbird` (2 KB) | `/etc/systemd/networkd.conf.d` (0 B)<br>`/var/lib/netbird` (2 KB)<br>`/var/log/netbird` (2 KB) | none |
| zerotier | zerotier | yes | `/var/lib/zerotier-one` (1 KB) | `/var/lib/zerotier-one` (1 KB) | `zerotier-one` |
| cloudflared | cloudflared | yes | `/usr/local/etc/cloudflared` (0 B) | `/usr/local/etc/cloudflared` (0 B) | none |

## Network, files and mail

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| bind9 | Debian | yes | `/etc/bind` (756 B)<br>`/var/cache/bind` (785 B)<br>`/var/lib/bind` (0 B) | `/var/cache/bind` (785 B) | none |
| dnsmasq | Debian | yes | none | none | `dnsmasq` |
| unbound | Debian | yes | none | none | `unbound` |
| kea | Debian | yes | `/var/lib/kea` (111 B)<br>`/var/log/kea` (0 B) | `/var/lib/kea` (111 B)<br>`/var/log/kea` (0 B) | `_kea` |
| keepalived | Debian | no | none | none | none |
| chrony | Debian | yes | `/etc/chrony` (3 KB)<br>`/var/lib/chrony` (42 B)<br>`/var/log/chrony` (0 B) | none | none |
| samba | Debian | yes | `/etc/samba` (8 KB)<br>`/var/cache/samba` (10 KB)<br>`/var/lib/samba` (2 MB)<br>`/var/log/samba` (1 KB) | none | none |
| nfs-server | Debian | no | `/etc/default/nfs-kernel-server` (225 B)<br>`/etc/exports` (408 B)<br>`/etc/idmapd.conf` (171 B)<br>`/etc/nfs.conf` (2 KB)<br>`/var/lib/nfs` (16 KB) | `/var/lib/nfs` (16 KB) | `_rpc`<br>`statd` |
| vsftpd | Debian | yes | `/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB) | none | `ftp` |
| glusterfs | Debian | yes | `/etc/idmapd.conf` (171 B)<br>`/etc/nfs.conf` (2 KB)<br>`/var/lib/glusterd` (57 B)<br>`/var/log/glusterfs` (4 KB) | none | `_rpc`<br>`statd` |
| postfix | Debian | yes | `/etc/aliases` (51 B)<br>`/etc/aliases.db` (12 KB)<br>`/etc/postfix` (29 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/postfix` (33 B)<br>`/var/mail/root` (391 B)<br>`/var/spool/postfix` (33 B) | `/etc/aliases` (51 B)<br>`/etc/aliases.db` (12 KB)<br>`/var/mail/root` (391 B) | `postfix` |
| dovecot | Debian | yes | `/etc/dovecot` (67 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/dovecot` (58 B) | `/etc/dovecot` (67 KB)<br>`/var/lib/dovecot` (58 B) | none |

## Virtual machines and backups

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| libvirt | Debian | yes | `/etc/iscsi` (16 KB)<br>`/etc/libvirt` (90 KB)<br>`/root/.cache` (20 KB)<br>`/var/cache/libvirt` (204 KB)<br>`/var/lib/libvirt` (193 KB)<br>`/var/lib/machines` (0 B)<br>`/var/lib/portables` (0 B)<br>`/var/lib/sgml-base` (287 B)<br>`/var/lib/swtpm-localca` (0 B)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/libvirt` (3 KB) | `/etc/libvirt` (3 KB)<br>`/root/.cache` (20 KB)<br>`/var/lib/libvirt` (193 KB)<br>`/var/lib/machines` (0 B)<br>`/var/lib/portables` (0 B)<br>`/var/lib/swtpm-localca` (0 B) | `dnsmasq`<br>`libvirt-qemu`<br>`polkitd`<br>`tss` |
| borgmatic | Debian | yes | `/etc/borgmatic` (55 KB) | `/etc/borgmatic` (55 KB) | none |
| bacula-fd | Debian | yes | `/etc/bacula` (2 KB)<br>`/etc/default/bacula-fd` (214 B)<br>`/var/lib/bacula` (196 B) | `/etc/bacula` (0 B) | `bacula` |
| pacemaker | Debian | yes | `/etc/initramfs-tools` (2 KB)<br>`/etc/lighttpd` (56 B)<br>`/etc/pacemaker` (4 KB)<br>`/var/lib/corosync` (8 B)<br>`/var/lib/heartbeat` (0 B)<br>`/var/lib/pacemaker` (5 KB)<br>`/var/lib/pcsd` (4 KB)<br>`/var/lib/sgml-base` (356 B)<br>`/var/log/corosync` (5 KB)<br>`/var/log/pacemaker` (56 KB)<br>`/var/log/pcsd` (2 KB) | `/var/lib/heartbeat` (0 B) | `hacluster` |
