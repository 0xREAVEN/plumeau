# Raw results: services of a server on Fedora 43,
`survey_services.py report --distro fedora`

Generated from `data/raw-results-devops-system-2026-12-23.tar.xz`; see
[FINDINGS-services.md](../FINDINGS-services.md) for the method, the limits and
what it means.

"Ran" says whether the service was running before it was removed; it is empty for a
tool that has no service. What the survey typed itself, the empty folders under
`/usr` and the caches that the system rebuilds are not shown.

## Containers

| Service | From | Ran | Left after `dnf remove` | Users left |
|---|---|---|---|---|
| docker | docker | yes | `/opt/containerd` (0 B)<br>`/var/lib/containerd` (12 MB)<br>`/var/lib/docker` (213 KB)<br>`/var/lib/selinux/targeted/active/booleans.local` (113 B) | none |
| docker.io | Fedora | yes | `/etc/cni` (0 B)<br>`/var/lib/containerd` (12 MB)<br>`/var/lib/docker` (229 KB)<br>`/var/lib/selinux/targeted/active/booleans.local` (113 B) | none |
| podman | Fedora | yes | `/var/lib/containers` (8 MB)<br>`/var/lib/selinux/targeted/active/booleans.local` (113 B) | none |
| containerd | Fedora | yes | `/etc/cni` (0 B)<br>`/var/lib/containerd` (12 MB)<br>`/var/lib/selinux/targeted/active/booleans.local` (113 B) | none |
| lxc | Fedora | no | none | `unbound` |
| incus | Fedora | yes | `/root/.cache` (0 B)<br>`/root/.config` (301 B)<br>`/var/cache/incus` (137 KB)<br>`/var/lib/containers` (0 B)<br>`/var/lib/incus` (2 MB)<br>`/var/lib/selinux/targeted/active/booleans.local` (113 B)<br>`/var/log/incus` (0 B) | `dnsmasq`<br>`qemu`<br>`unbound` |
| kubernetes | kubernetes | no | `/etc/kubernetes` (57 KB) | none |
| kubernetes-fedora | Fedora | no | `/etc/systemd/system.conf.d` (0 B)<br>`/var/lib/selinux/targeted/active/booleans.local` (113 B) | none |
| snapd | Fedora | yes | `/var/cache/snapd` (86 KB)<br>`/var/lib/snapd` (96 MB) | none |

## Web servers and proxies

| Service | From | Ran | Left after `dnf remove` | Users left |
|---|---|---|---|---|
| nginx | Fedora | yes | `/etc/nginx` (2 KB)<br>`/var/lib/nginx` (0 B) | `nginx` |
| apache2 | Fedora | yes | `/etc/pki/tls/certs/localhost.crt` (3 KB)<br>`/etc/pki/tls/private/localhost.key` (2 KB)<br>`/var/log/httpd` (2 KB) | `apache` |
| caddy | Fedora | yes | `/var/lib/caddy` (327 B)<br>`/var/lib/selinux/targeted/active/booleans.local` (98 B) | `caddy` |
| haproxy | Fedora | yes | `/var/lib/haproxy` (0 B) | `haproxy` |
| squid | Fedora | yes | `/var/log/squid` (4 KB) | `apache`<br>`squid` |
| varnish | Fedora | yes | `/etc/varnish` (37 B)<br>`/var/lib/varnish` (3 B) | `varnish` |
| php-fpm | Fedora | yes | `/var/log/php-fpm` (281 B) | `apache`<br>`nginx` |
| tomcat11 | Fedora | yes | `/var/log/tomcat` (5 KB) | `tomcat` |
| certbot | Fedora | yes | `/etc/letsencrypt` (2 KB)<br>`/var/log/letsencrypt` (7 KB) | none |
| lighttpd | Fedora | yes | `/etc/lighttpd` (0 B)<br>`/var/log/lighttpd` (235 B)<br>`/var/www` (0 B) | `lighttpd` |
| trafficserver | Fedora | no | `/var/log/trafficserver` (6 KB) | `trafficserver` |
| privoxy | Fedora | yes | `/var/log/privoxy` (0 B) | `privoxy` |
| tinyproxy | Fedora | yes | none | `tinyproxy` |
| uwsgi | Fedora | yes | none | `uwsgi` |
| hitch | Fedora | no | `/etc/systemd/system/hitch.service.d` (0 B) | `hitch` |
| stunnel | Fedora | no | none | none |
| shellinabox | Fedora | yes | `/var/lib/shellinabox` (5 KB) | `shellinabox` |

## Databases and queues

| Service | From | Ran | Left after `dnf remove` | Users left |
|---|---|---|---|---|
| postgresql | Fedora | yes | `/var/lib/pgsql` (46 MB) | `postgres` |
| mariadb | Fedora | yes | `/var/lib/mysql` (112 MB)<br>`/var/log/mariadb` (2 KB) | `mysql` |
| mysql | Fedora | yes | `/var/lib/mysql` (190 MB)<br>`/var/log/mysql` (2 KB) | `mysql` |
| valkey | Fedora | yes | `/var/lib/valkey` (100 B)<br>`/var/log/valkey` (1 KB) | `valkey` |
| mongodb | mongodb | yes | `/root/.mongodb` (4 KB)<br>`/var/lib/mongo` (200 MB)<br>`/var/log/mongodb` (30 KB) | `mongod` |
| memcached | Fedora | yes | `/etc/sysconfig/memcached.rpmsave` (83 B) | `memcached` |
| rabbitmq | Fedora | no | `/etc/rabbitmq` (23 B)<br>`/var/lib/rabbitmq` (840 KB) | `epmd`<br>`rabbitmq` |
| mosquitto | Fedora | yes | none | `mosquitto` |
| etcd | Fedora | yes | `/var/lib/etcd` (77 MB) | `etcd` |
| openldap | Fedora | yes | `/etc/openldap/slapd.d` (18 KB)<br>`/var/lib/ldap` (20 KB) | `ldap` |
| clickhouse | clickhouse | yes | `/etc/clickhouse-client` (0 B)<br>`/etc/clickhouse-keeper` (0 B)<br>`/etc/clickhouse-server` (0 B)<br>`/etc/init.d` (0 B)<br>`/etc/security/limits.d/clickhouse.conf` (62 B)<br>`/usr/bin/clickhouse-disks` (19 B)<br>`/usr/bin/clickhouse-git-import` (19 B)<br>`/var/lib/clickhouse` (2 MB)<br>`/var/log/clickhouse-keeper` (0 B)<br>`/var/log/clickhouse-server` (64 KB) | `clickhouse` |
| influxdb | influxdata | yes | `/etc/default/influxdb2` (46 B)<br>`/etc/influxdb` (86 B)<br>`/var/lib/influxdb` (184 KB) | `influxdb` |
| elasticsearch | elastic | yes | `/etc/elasticsearch` (22 KB)<br>`/var/lib/elasticsearch` (59 KB) | none |
| pgbouncer | Fedora | yes | `/var/log/pgbouncer` (603 B) | `pgbouncer` |
| barman | Fedora |  | `/var/log/barman` (0 B) | `barman` |
| firebird | Fedora | no | `/var/log/firebird` (511 B) | `firebird` |
| beanstalkd | Fedora | yes | none | `beanstalkd` |
| proxysql | Fedora | yes | `/var/lib/proxysql` (552 KB) | `proxysql` |

## Monitoring and logs

| Service | From | Ran | Left after `dnf remove` | Users left |
|---|---|---|---|---|
| prometheus | Fedora | yes | `/var/lib/prometheus` (20 KB) | `prometheus` |
| prometheus-node-exporter | Fedora | yes | none | `prometheus` |
| prometheus-alertmanager | Fedora |  | none | `prometheus` |
| grafana | grafana |  | `/etc/grafana` (123 KB)<br>`/var/lib/grafana` (607 MB)<br>`/var/log/grafana` (0 B) | `grafana` |
| grafana-fedora | Fedora | yes | `/var/lib/grafana` (966 KB)<br>`/var/lib/selinux/targeted/active/ports.local` (70 B)<br>`/var/log/grafana` (156 KB) | `grafana` |
| loki | grafana | yes | `/etc/loki` (0 B) | `loki` |
| alloy | grafana | yes | `/etc/alloy` (0 B)<br>`/var/lib/alloy` (796 B) | `alloy` |
| telegraf | influxdata | yes | `/var/lib/telegraf` (3 B) | `telegraf` |
| kibana | elastic | yes | `/var/lib/kibana` (36 B) | none |
| filebeat | elastic | yes | `/etc/filebeat` (625 B)<br>`/var/lib/filebeat` (95 B)<br>`/var/log/filebeat` (696 B) | none |
| metricbeat | elastic | yes | `/etc/metricbeat` (351 B)<br>`/var/lib/metricbeat` (95 B)<br>`/var/log/metricbeat` (1 KB) | none |
| auditbeat | elastic | no | `/etc/auditbeat` (0 B)<br>`/var/lib/auditbeat` (95 B) | none |
| logstash | elastic | yes | `/etc/logstash` (19 KB)<br>`/root/.m2` (495 B)<br>`/usr/share/logstash` (43 MB) | none |
| zabbix-server | Fedora | yes | `/var/log/zabbix` (2 KB)<br>`/var/log/zabbixsrv` (1 KB) | `zabbix`<br>`zabbixsrv` |
| zabbix-agent2 | zabbix | yes | `/etc/zabbix` (0 B)<br>`/var/log/zabbix` (7 KB) | `zabbix` |
| munin | Fedora | yes | `/etc/munin` (871 B)<br>`/var/lib/munin` (12 MB)<br>`/var/lib/munin-node` (3 KB)<br>`/var/lib/selinux/targeted/active/file_contexts.local` (70 B)<br>`/var/www` (4 MB) | `apache`<br>`munin` |
| monit | Fedora | yes | `/root/.monit.id` (32 B)<br>`/root/.monit.state` (408 B) | none |
| collectd | Fedora | yes | none | none |
| snmpd | Fedora | yes | `/var/lib/net-snmp` (1 KB) | none |
| sysstat | Fedora | yes | `/var/lib/pcp` (0 B) | none |
| rsyslog | Fedora | yes | `/var/lib/rsyslog` (121 B)<br>`/var/log/cron` (328 B)<br>`/var/log/maillog` (0 B)<br>`/var/log/messages` (180 KB)<br>`/var/log/secure` (0 B)<br>`/var/log/spooler` (0 B) | none |
| syslog-ng | Fedora | yes | `/var/lib/syslog-ng` (16 KB)<br>`/var/log/cron` (328 B)<br>`/var/log/kern` (164 KB)<br>`/var/log/messages` (181 KB) | none |
| cockpit | Fedora | yes | `/etc/cockpit` (3 KB)<br>`/var/cache/swcatalog` (14 MB) | `polkitd` |
| nagios | Fedora | yes | `/var/log/httpd` (2 KB)<br>`/var/log/nagios` (1 KB)<br>`/var/log/php-fpm` (281 B)<br>`/var/spool/nagios` (24 KB) | `apache`<br>`nagios`<br>`nginx` |
| smokeping | Fedora | no | none | `apache`<br>`smokeping` |
| logwatch | Fedora | no | none | none |
| vnstat | Fedora | yes | `/var/lib/vnstat` (68 KB) | `vnstat` |
| darkstat | Fedora | yes | none | `darkstat` |
| smartmontools | Fedora | no | none | none |
| lm-sensors | Fedora | yes | none | none |
| mcelog | Fedora | no | none | none |
| rasdaemon | Fedora | yes | `/etc/ras` (0 B)<br>`/var/lib/rasdaemon` (32 KB) | none |
| atop | Fedora | yes | `/var/log/atop` (14 KB) | none |
| nrpe | Fedora | yes | none | `nagios`<br>`nrpe` |
| nsca | Fedora | yes | none | `apache`<br>`nagios`<br>`nginx` |
| pcp | Fedora | yes | `/var/lib/pcp` (113 KB)<br>`/var/log/pcp` (302 KB) | `pcp` |
| graphite | Fedora | no | none | `carbon` |
| fluent-bit | Fedora | yes | none | none |
| monitorix | Fedora | yes | `/var/lib/monitorix` (50 MB)<br>`/var/log/monitorix` (2 KB)<br>`/var/log/monitorix-httpd` (0 B) | none |

## CI and forges

| Service | From | Ran | Left after `dnf remove` | Users left |
|---|---|---|---|---|
| jenkins | jenkins | yes | `/etc/UPower` (0 B)<br>`/etc/alsa` (0 B)<br>`/var/lib/jenkins` (3 MB) | `geoclue`<br>`jenkins`<br>`pipewire`<br>`polkitd`<br>`rtkit`<br>`usbmuxd` |
| gitlab-runner | gitlab-runner | yes | `/etc/gitlab-runner` (112 B)<br>`/home/gitlab-runner` (0 B) | `gitlab-runner` |
| gitolite | Fedora |  | `/var/lib/gitolite3` (64 KB) | `gitolite3` |
| gitweb | Fedora | yes | `/var/lib/git` (27 KB)<br>`/var/log/httpd` (815 B) | `apache` |
| cgit | Fedora | yes | `/var/log/httpd` (815 B) | `apache` |
| forgejo | Fedora | yes | `/etc/forgejo` (115 KB)<br>`/etc/gitconfig` (0 B)<br>`/var/lib/forgejo` (2 MB) | `forgejo` |
| buildbot | Fedora |  | `/etc/UPower` (0 B)<br>`/etc/alsa` (0 B) | `buildbot-master`<br>`geoclue`<br>`pipewire`<br>`polkitd`<br>`rtkit`<br>`usbmuxd` |
| docker-registry | Fedora | yes | none | `registry` |
| subversion | Fedora | no | none | none |
| nodejs | Fedora |  | `/root/.npm` (7 MB)<br>`/usr/local/bin/http-server` (47 B)<br>`/usr/local/lib/node_modules` (3 MB)<br>`/usr/local/share/man/man1/http-server.1` (55 B) | none |

## Configuration and secrets

| Service | From | Ran | Left after `dnf remove` | Users left |
|---|---|---|---|---|
| puppet-agent | Fedora | yes | `/etc/puppet` (0 B)<br>`/var/lib/puppet` (9 KB) | `puppet` |
| salt-minion | Fedora | no | none | `unbound` |
| salt-master | Fedora | no | none | `salt`<br>`unbound` |
| vault | hashicorp | yes | `/etc/vault.d` (0 B)<br>`/opt/vault` (16 KB)<br>`/root/.cache` (0 B) | `vault` |
| consul | hashicorp | no | `/etc/consul.d` (0 B)<br>`/opt/consul` (64 MB) | none |
| nomad | hashicorp | yes | `/etc/nomad.d` (0 B)<br>`/opt/nomad` (98 KB) | `nomad` |
| boundary | hashicorp | no | `/etc/boundary.d` (0 B) | `boundary` |
| terraform | hashicorp |  | `/root/.terraform.d` (394 B) | none |
| packer | hashicorp |  | `/root/.cache` (0 B)<br>`/root/.config` (704 B) | none |
| ansible | Fedora |  | `/etc/ansible` (41 KB)<br>`/root/.ansible` (14 B) | none |
| etckeeper | Fedora | yes | `/etc/.etckeeper` (35 KB)<br>`/root/.gitconfig` (40 B)<br>`/var/cache/etckeeper` (10 KB) | `unbound` |
| cloud-init | Fedora |  | `/etc/cloud` (0 B) | `dhcpcd` |
| azure-cli | Fedora |  | `/root/.azure` (7 KB) | none |

## Security and access

| Service | From | Ran | Left after `dnf remove` | Users left |
|---|---|---|---|---|
| openssh-server | Fedora | yes | `/etc/ssh/ssh_host_ecdsa_key` (480 B)<br>`/etc/ssh/ssh_host_ecdsa_key.pub` (162 B)<br>`/etc/ssh/ssh_host_ed25519_key` (387 B)<br>`/etc/ssh/ssh_host_ed25519_key.pub` (82 B)<br>`/etc/ssh/ssh_host_rsa_key` (3 KB)<br>`/etc/ssh/ssh_host_rsa_key.pub` (554 B) | `sshd` |
| fail2ban | Fedora | yes | `/etc/firewalld` (23 B)<br>`/var/lib/fail2ban` (72 KB)<br>`/var/log/fail2ban.log` (1 KB) | none |
| ufw | Fedora | yes | `/var/lib/ufw` (2 KB) | none |
| firewalld | Fedora | yes | `/etc/firewalld` (401 B)<br>`/var/log/firewalld` (0 B) | none |
| nftables | Fedora | yes | none | none |
| iptables-services | Fedora | yes | `/etc/sysconfig/iptables.rpmsave` (1 KB) | none |
| clamav | Fedora | yes | none | `clamscan`<br>`clamupdate` |
| auditd | Fedora | no | `/etc/audit` (583 B)<br>`/var/log/audit` (3 KB) | none |
| wazuh-agent | wazuh | no | `/var/ossec` (0 B) | none |
| sssd | Fedora | no | none | `sssd` |
| openvpn | Fedora |  | none | `openvpn` |
| wireguard | Fedora |  | none | none |
| strongswan | Fedora | yes | `/var/lib/tpm2-tss` (0 B) | none |
| libreswan | Fedora | yes | `/var/lib/ipsec` (64 KB) | `unbound` |
| tailscale | tailscale | yes | `/var/lib/tailscale` (1 KB) | none |
| tailscale-fedora | Fedora | yes | `/var/lib/tailscale` (1 KB) | none |
| netbird | netbird | yes | `/var/lib/netbird` (2 KB)<br>`/var/log/netbird` (2 KB) | none |
| zerotier | zerotier | yes | `/var/lib/zerotier-one` (1 KB) | `zerotier-one` |
| cloudflared | cloudflared |  | none | none |
| kerberos | Fedora | yes | `/var/kerberos/krb5kdc` (16 KB)<br>`/var/log/krb5kdc.log` (139 B) | none |
| samba-ad-dc | Fedora | no | `/etc/samba` (306 B)<br>`/var/lib/samba` (44 MB)<br>`/var/log/krb5kdc.log` (139 B)<br>`/var/log/samba` (4 KB) | none |
| freeipa-client | Fedora |  | `/etc/dhcp` (0 B) | `chrony`<br>`rpc`<br>`rpcuser`<br>`sssd`<br>`unbound` |
| freeipa-server | Fedora |  | `/etc/UPower` (0 B)<br>`/etc/alsa` (0 B)<br>`/etc/dhcp` (0 B)<br>`/home/pkiuser` (684 B) | `apache`<br>`chrony`<br>`dirsrv`<br>`geoclue`<br>`ipaapi`<br>`kdcproxy`<br>`named`<br>`ods`<br>`pipewire`<br>`pkiuser`<br>`polkitd`<br>`rpc`<br>`rpcuser`<br>`rtkit`<br>`sssd`<br>`tomcat`<br>`unbound`<br>`usbmuxd` |
| aide | Fedora |  | `/var/lib/aide` (1 MB)<br>`/var/log/aide` (1 KB) | none |
| rkhunter | Fedora |  | `/var/lib/rkhunter` (34 KB)<br>`/var/log/rkhunter` (120 KB) | `unbound` |
| chkrootkit | Fedora |  | `/etc/security/console.apps` (0 B) | none |
| tripwire | Fedora |  | `/etc/tripwire` (46 KB) | none |
| lynis | Fedora |  | `/etc/audit` (583 B)<br>`/var/log/audit` (3 KB) | none |
| suricata | Fedora | yes | `/usr/lib/suricata` (216 KB)<br>`/var/lib/suricata` (50 MB)<br>`/var/log/suricata` (90 KB) | `suricata` |
| sshguard | Fedora | yes | `/etc/firewalld` (23 B) | none |
| shorewall | Fedora | no | `/etc/shorewall` (10 KB)<br>`/var/log/shorewall-init.log` (236 B) | none |
| usbguard | Fedora | no | `/var/log/usbguard` (0 B) | none |
| tor | Fedora | yes | `/etc/tor` (12 KB)<br>`/var/lib/tor` (426 B) | `toranon` |
| stubby | Fedora | yes | `/var/cache/private/stubby` (0 B) | `unbound` |
| dnscrypt-proxy | Fedora | yes | none | none |
| freeradius | Fedora | no | `/etc/raddb` (0 B)<br>`/var/lib/selinux/targeted/active/booleans.local` (87 B) | `radiusd` |
| ocserv | Fedora | no | `/etc/pki/ocserv` (17 KB) | `ocserv`<br>`unbound` |
| tinc | Fedora | no | `/etc/tinc` (2 KB) | none |
| nebula | Fedora | no | `/etc/nebula` (419 B) | none |
| n2n | Fedora |  | none | none |
| knockd | Fedora | yes | none | none |
| endlessh | Fedora | no | none | none |
| acct | Fedora | yes | `/var/account` (768 B) | none |
| opendkim | Fedora | no | `/etc/dkimkeys` (1 KB) | `opendkim` |
| fapolicyd | Fedora | no | `/etc/fapolicyd` (2 KB) | `fapolicyd` |
| setroubleshoot | Fedora |  | `/etc/audit` (583 B)<br>`/var/log/audit` (2 KB) | `polkitd`<br>`setroubleshoot` |
| unattended-upgrades | Fedora | yes | none | none |

## Network, files and mail

| Service | From | Ran | Left after `dnf remove` | Users left |
|---|---|---|---|---|
| bind9 | Fedora | yes | `/etc/rndc.key` (100 B)<br>`/var/named` (2 KB) | `named` |
| dnsmasq | Fedora | yes | none | `dnsmasq` |
| unbound | Fedora | yes | none | `unbound` |
| kea | Fedora | yes | `/etc/kea` (45 B)<br>`/var/lib/kea` (111 B)<br>`/var/log/kea` (3 KB) | `kea` |
| isc-dhcp-server | Fedora |  | none | `dhcpd` |
| keepalived | Fedora | no | none | none |
| chrony | Fedora | yes | `/etc/dhcp` (0 B) | `chrony` |
| samba | Fedora | yes | `/var/lib/samba` (5 MB)<br>`/var/log/samba` (671 B) | none |
| nfs-server | Fedora | yes | `/var/lib/nfs` (0 B) | `rpc`<br>`rpcuser` |
| vsftpd | Fedora | yes | `/etc/vsftpd` (5 KB) | none |
| glusterfs | Fedora | yes | `/var/lib/glusterd` (57 B)<br>`/var/log/glusterfs` (7 KB) | `gluster`<br>`rpc` |
| postfix | Fedora | yes | `/etc/aliases.db` (12 KB)<br>`/etc/pki/tls/certs/postfix.pem` (2 KB)<br>`/etc/pki/tls/private/postfix.key` (3 KB)<br>`/etc/postfix` (29 KB)<br>`/var/lib/postfix` (33 B)<br>`/var/spool/mail/root` (409 B)<br>`/var/spool/postfix` (0 B) | `postfix` |
| dovecot | Fedora | yes | `/etc/dovecot` (1 KB)<br>`/etc/pki/dovecot` (4 KB)<br>`/var/lib/dovecot` (58 B) | `dovecot`<br>`dovenull` |
| powerdns | Fedora | no | none | `pdns`<br>`pdns-recursor` |
| knot | Fedora | yes | `/var/lib/knot` (9 KB) | `knot` |
| nsd | Fedora | yes | `/var/lib/nsd` (826 B) | `nsd` |
| dnsdist | Fedora | no | none | `dnsdist` |
| frr | Fedora | yes | `/etc/frr` (78 B)<br>`/root/.history_frr` (26 B)<br>`/var/tmp/frr` (8 KB) | `frr` |
| bird2 | Fedora | yes | none | `bird` |
| radvd | Fedora | no | none | `radvd` |
| avahi | Fedora | yes | none | `avahi` |
| ntpsec | Fedora | yes | none | `ntp` |
| tftpd-hpa | Fedora | yes | none | none |
| proftpd | Fedora | yes | `/etc/ftpusers.rpmsave` (65 B)<br>`/var/log/proftpd` (0 B) | none |
| pure-ftpd | Fedora | yes | `/etc/pki/pure-ftpd` (4 KB)<br>`/etc/pure-ftpd` (101 B)<br>`/etc/subgid-` (21 B)<br>`/etc/subuid-` (21 B)<br>`/home/ftpdemo` (684 B)<br>`/var/spool/mail/ftpdemo` (0 B) | none |
| rsync | Fedora | yes | `/etc/rsyncd.conf.rpmsave` (475 B) | none |
| syncthing | Fedora | no | none | none |
| netatalk | Fedora | yes | `/etc/UPower` (0 B)<br>`/var/lib/netatalk` (402 B) | `usbmuxd` |
| exim4 | Fedora | yes | `/etc/pki/tls/certs/exim.pem` (2 KB)<br>`/etc/pki/tls/private/exim.pem` (2 KB)<br>`/var/log/exim` (1 KB)<br>`/var/spool/exim` (13 KB) | `exim` |
| opensmtpd | Fedora | yes | `/var/spool/mail/root` (364 B)<br>`/var/spool/smtpd` (0 B) | `smtpd`<br>`smtpq` |
| spamassassin | Fedora | yes | `/root/.spamassassin` (26 KB) | none |
| opendmarc | Fedora | yes | none | `opendmarc` |
| mailman3 | Fedora | no | `/var/lib/mailman3` (269 KB)<br>`/var/log/mailman3` (243 B)<br>`/var/spool/mailman3` (0 B) | `mailman` |
| cyrus-imapd | Fedora | yes | `/etc/pki/cyrus-imapd` (4 KB)<br>`/etc/sasl2/sasldb2` (16 KB)<br>`/var/lib/imap` (1 KB) | `cyrus` |
| roundcube | Fedora | yes | `/var/log/httpd` (911 B)<br>`/var/log/php-fpm` (281 B) | `apache`<br>`nginx` |
| postgrey | Fedora | yes | `/etc/pki/tls/certs/postfix.pem` (2 KB)<br>`/etc/pki/tls/private/postfix.key` (3 KB)<br>`/var/spool/postfix` (12 MB) | `postfix`<br>`postgrey` |
| prosody | Fedora | yes | `/etc/pki/prosody` (5 KB)<br>`/var/lib/prosody` (401 B)<br>`/var/log/prosody` (2 KB) | `prosody`<br>`unbound` |
| matrix-synapse | Fedora | no | none | `synapse` |
| coturn | Fedora | yes | `/var/log/coturn` (4 KB) | `coturn` |
| janus | Fedora | no | none | `janus` |
| cups | Fedora | yes | `/etc/cups` (30 KB)<br>`/etc/foomatic` (0 B)<br>`/var/cache/cups` (474 B)<br>`/var/spool/cups` (1 KB) | `avahi`<br>`colord` |
| autofs | Fedora | no | none | none |
| ceph | Fedora |  | `/etc/dhcp` (0 B)<br>`/etc/flexiblasrc.d` (0 B)<br>`/etc/grafana` (0 B)<br>`/etc/lsm` (0 B)<br>`/etc/prometheus` (0 B)<br>`/etc/selinux/targeted/contexts/files/file_contexts.pre` (398 KB)<br>`/usr/share/doc/ceph` (8 KB)<br>`/var/lib/containers` (0 B)<br>`/var/lib/selinux/targeted/active/booleans.local` (113 B) | `ceph`<br>`cephadm`<br>`chrony`<br>`libstoragemgmt`<br>`sshd` |
| drbd | Fedora |  | `/etc/multipath` (0 B) | none |
| iscsi | Fedora | no | `/etc/iscsi` (50 B) | none |
| targetcli | Fedora |  | `/root/.targetcli` (667 B) | none |
| lvm2 | Fedora | yes | none | none |
| mdadm | Fedora |  | none | none |
| multipath | Fedora | no | `/etc/multipath` (200 B)<br>`/etc/multipath.conf` (333 B) | none |
| davfs2 | Fedora |  | `/etc/davfs2` (3 KB) | `davfs2` |
| ngircd | Fedora | yes | none | `ngircd` |
| icecast2 | Fedora | yes | `/var/log/icecast` (795 B) | `icecast` |
| network-manager | Fedora | yes | `/etc/NetworkManager` (204 B)<br>`/var/lib/NetworkManager` (939 B) | none |
| hostapd | Fedora | no | none | none |
| openvswitch | Fedora | yes | `/etc/openvswitch` (18 KB)<br>`/etc/sysconfig/openvswitch.rpmsave` (1 KB)<br>`/var/log/openvswitch` (2 KB) | `openvswitch`<br>`unbound` |
| lldpd | Fedora | yes | none | `lldpd` |

## Virtual machines and backups

| Service | From | Ran | Left after `dnf remove` | Users left |
|---|---|---|---|---|
| cri-o | Fedora | yes | `/etc/cni` (0 B)<br>`/etc/crio` (0 B)<br>`/opt/cni` (0 B)<br>`/var/lib/containers` (5 B)<br>`/var/lib/crio` (0 B)<br>`/var/lib/selinux/targeted/active/booleans.local` (113 B)<br>`/var/log/crio` (0 B) | none |
| vagrant | hashicorp |  | `/root/.vagrant.d` (4 KB) | none |
| libvirt | Fedora | yes | `/etc/UPower` (0 B)<br>`/etc/alsa` (0 B)<br>`/root/.cache` (16 KB)<br>`/var/cache/libvirt` (220 KB)<br>`/var/lib/selinux/targeted/active/booleans.local` (113 B)<br>`/var/log/swtpm` (0 B) | `dnsmasq`<br>`geoclue`<br>`gluster`<br>`pipewire`<br>`polkitd`<br>`qemu`<br>`rpc`<br>`rpcuser`<br>`rtkit`<br>`unbound`<br>`usbmuxd` |
| qemu-guest-agent | Fedora | no | none | none |
| open-vm-tools | Fedora | no | none | none |
| bacula-fd | Fedora | yes | `/var/spool/bacula` (196 B) | `bacula` |
| bacula-director | Fedora |  | `/usr/lib64/libbaccats-15.0.3.so` (13 B) | `bacula` |
| amanda | Fedora |  | `/var/log/amanda` (145 B) | `amandabackup` |
| backuppc | Fedora | yes | `/etc/BackupPC` (0 B)<br>`/var/log/BackupPC` (832 B) | `apache`<br>`backuppc` |
| rsnapshot | Fedora |  | `/.snapshots` (21 MB) | none |
| snapper | Fedora |  | `/var/log/snapper.log` (661 B) | none |
| timeshift | Fedora |  | `/etc/UPower` (0 B)<br>`/etc/alsa` (0 B)<br>`/etc/security/console.apps` (0 B)<br>`/etc/timeshift` (0 B)<br>`/var/log/timeshift` (2 KB) | `geoclue`<br>`pipewire`<br>`polkitd`<br>`rtkit`<br>`usbmuxd` |
| rdiff-backup | Fedora |  | none | none |
| restic | Fedora |  | `/root/.cache` (1 KB) | none |
| borgbackup | Fedora |  | `/root/.cache` (45 KB)<br>`/root/.config` (52 B) | none |
| borgmatic | Fedora | yes | `/etc/borgmatic` (84 KB) | none |
| ctdb | Fedora | no | none | none |
| pacemaker | Fedora | no | `/var/lib/corosync` (0 B)<br>`/var/log/cluster` (0 B) | `hacluster`<br>`rpc`<br>`rpcuser` |
| xrdp | Fedora | yes | `/etc/tigervnc` (0 B)<br>`/etc/xrdp` (6 KB)<br>`/var/lib/dbus` (15 B)<br>`/var/lib/selinux/minimum` (0 B)<br>`/var/lib/selinux/mls` (0 B) | `xrdp` |
| tigervnc | Fedora |  | `/etc/tigervnc` (1 KB)<br>`/root/.config` (8 B)<br>`/usr/lib64/bfd-plugins` (14 B)<br>`/usr/lib64/gbm` (56 KB)<br>`/usr/share/perl5/source` (2 KB)<br>`/var/lib/alternatives/soelim` (130 B)<br>`/var/lib/dbus/machine-id` (15 B) | none |
| guacd | Fedora | yes | none | `guacd` |
| xen | Fedora |  | `/boot/efi` (0 B) | `qemu` |

## System upkeep

| Service | From | Ran | Left after `dnf remove` | Users left |
|---|---|---|---|---|
| nut | Fedora | no | none | `nut` |
| apcupsd | Fedora | yes | `/var/log/apcupsd.events` (190 B) | none |
| tuned | Fedora | yes | `/etc/tuned` (21 B)<br>`/var/log/tuned` (5 KB) | `polkitd` |
| earlyoom | Fedora | yes | none | none |
| irqbalance | Fedora | no | none | none |
| at | Fedora | yes | `/var/spool/at` (946 B) | none |
| dkms | Fedora |  | none | none |
| tlp | Fedora | yes | none | none |
| thermald | Fedora | no | `/etc/UPower` (0 B) | `usbmuxd` |
| watchdog | Fedora | yes | `/var/log/watchdog` (0 B) | none |
| ipmitool | Fedora | no | none | none |
| supervisor | Fedora | yes | `/var/log/supervisor` (818 B) | none |
| rng-tools | Fedora | no | none | none |
| lxcfs | Fedora | no | none | `unbound` |
| stratisd | Fedora | no | `/var/lib/tpm2-tss` (0 B) | `clevis` |
| mock | Fedora |  | `/etc/mock` (20 B)<br>`/etc/security/console.apps` (0 B)<br>`/var/lib/containers` (0 B)<br>`/var/lib/selinux/targeted/active/booleans.local` (113 B) | `qemu`<br>`unbound` |
