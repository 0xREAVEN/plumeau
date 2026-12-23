# Raw results: services of a server on Debian 13, `survey_services.py report`

Generated from `data/raw-results-devops-system-2026-12-23.tar.xz`; see
[FINDINGS-services.md](../FINDINGS-services.md) for the method, the limits and
what it means.

"Ran" says whether the service was running before it was removed; it is empty for a
tool that has no service. What the survey typed itself, the links that start
services and the records of dpkg are not shown.

## Containers

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| docker | docker | yes | `/opt/containerd` (0 B)<br>`/var/lib/containerd` (12 MB)<br>`/var/lib/docker` (213 KB) | `/opt/containerd` (0 B)<br>`/var/lib/containerd` (12 MB)<br>`/var/lib/docker` (213 KB) | none |
| docker.io | Debian | yes | `/etc/cni` (0 B)<br>`/var/lib/containerd` (138 KB)<br>`/var/lib/docker` (8 MB) | `/etc/cni` (0 B)<br>`/var/lib/containerd` (138 KB)<br>`/var/lib/docker` (0 B) | none |
| podman | Debian | yes | `/var/lib/containers` (8 MB) | `/var/lib/containers` (8 MB) | none |
| containerd | Debian | yes | `/etc/cni` (0 B)<br>`/var/lib/containerd` (12 MB) | `/etc/cni` (0 B)<br>`/var/lib/containerd` (12 MB) | none |
| lxc | Debian | no | none | none | `dnsmasq` |
| incus | Debian | yes | `/etc/dnsmasq.d` (0 B)<br>`/etc/subgid-` (0 B)<br>`/etc/subuid-` (0 B)<br>`/root/.cache` (0 B)<br>`/root/.config` (208 B)<br>`/usr/lib/x86_64-linux-gnu/gio` (150 B)<br>`/usr/lib/x86_64-linux-gnu/gtk-3.0` (2 KB)<br>`/usr/share/glib-2.0` (42 KB)<br>`/var/cache/incus` (137 KB)<br>`/var/lib/incus` (24 MB)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/incus` (2 KB) | `/etc/dnsmasq.d` (0 B)<br>`/etc/subgid-` (0 B)<br>`/etc/subuid-` (0 B)<br>`/root/.cache` (0 B)<br>`/root/.config` (208 B)<br>`/var/lib/incus` (0 B) | `dnsmasq` |
| kubernetes | kubernetes | no | `/etc/kubernetes` (57 KB) | `/etc/kubernetes` (57 KB) | none |
| snapd | Debian | yes | `/snap` (548 B)<br>`/var/cache/snapd` (257 B)<br>`/var/lib/snapd` (4 KB) | none | none |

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
| lighttpd | Debian | yes | `/etc/lighttpd` (11 KB)<br>`/var/log/lighttpd` (282 B)<br>`/var/www` (3 KB) | `/var/www` (3 KB) | none |
| privoxy | Debian | yes | `/etc/privoxy` (526 KB)<br>`/var/log/privoxy` (115 B) | none | `privoxy` |
| tinyproxy | Debian | yes | `/var/log/tinyproxy` (1 KB) | none | none |
| uwsgi | Debian | yes | `/etc/uwsgi` (687 B)<br>`/var/log/uwsgi` (3 KB) | `/var/log/uwsgi` (3 KB) | none |
| hitch | Debian | no | `/var/lib/hitch` (0 B) | `/var/lib/hitch` (0 B) | `_hitch` |
| stunnel | Debian | yes | `/etc/stunnel` (3 KB)<br>`/var/lib/stunnel4` (0 B)<br>`/var/log/stunnel4` (0 B) | none | `stunnel4` |
| shellinabox | Debian | yes | `/etc/shellinabox` (53 KB)<br>`/var/lib/shellinabox` (3 KB) | `/var/lib/shellinabox` (3 KB) | none |
| caddy.com | caddy | yes | `/var/lib/caddy` (5 KB)<br>`/var/log/caddy` (0 B) | none | none |
| haproxy.net | haproxy | yes | `/var/lib/haproxy` (0 B) | `/var/lib/haproxy` (0 B) | none |

## Databases and queues

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| postgresql | Debian | yes | `/etc/apt/apt.conf.d/02autoremove-postgresql` (496 B)<br>`/etc/default/sysstat` (284 B)<br>`/etc/locale.conf` (35 B)<br>`/etc/locale.gen` (9 KB)<br>`/etc/postgresql` (40 KB)<br>`/etc/postgresql-common` (4 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/cache/postgresql` (0 B)<br>`/var/lib/postgresql` (46 MB)<br>`/var/log/postgresql` (1 KB) | none | `postgres` |
| mariadb | Debian | yes | `/etc/mysql` (10 KB)<br>`/var/lib/mysql` (142 MB) | `/etc/mysql` (544 B)<br>`/var/lib/mysql` (142 MB) | `mysql` |
| mysql | mysql | yes | `/etc/mysql` (6 KB)<br>`/var/lib/mysql` (189 MB)<br>`/var/lib/mysql-files` (0 B)<br>`/var/lib/mysql-keyring` (0 B)<br>`/var/log/mysql` (4 KB) | `/var/lib/mysql` (189 MB)<br>`/var/lib/mysql-files` (0 B)<br>`/var/lib/mysql-keyring` (0 B)<br>`/var/log/mysql` (4 KB) | `mysql` |
| redis | Debian | yes | `/var/lib/redis` (98 B)<br>`/var/log/redis` (1 KB) | none | none |
| valkey | Debian | yes | `/var/lib/valkey` (99 B)<br>`/var/log/valkey` (1 KB) | none | none |
| mongodb | mongodb | yes | `/root/.mongodb` (5 KB)<br>`/var/lib/mongodb` (200 MB)<br>`/var/log/mongodb` (30 KB) | `/root/.mongodb` (5 KB)<br>`/var/lib/mongodb` (200 MB)<br>`/var/log/mongodb` (30 KB) | `mongodb` |
| memcached | Debian | yes | `/etc/memcached.conf` (1 KB) | none | none |
| rabbitmq | Debian | yes | `/etc/rabbitmq` (557 B)<br>`/var/lib/rabbitmq` (74 KB)<br>`/var/log/rabbitmq` (27 KB) | none | `rabbitmq` |
| mosquitto | Debian | yes | `/var/lib/mosquitto` (146 B)<br>`/var/log/mosquitto` (991 B) | none | none |
| etcd | Debian | yes | `/var/lib/etcd` (77 MB) | none | none |
| influxdb | influxdata | yes | `/etc/apt/sources.list.d/influxdata.list.ucf-dist` (780 B)<br>`/etc/default/influxdb2` (46 B)<br>`/etc/influxdb` (86 B)<br>`/root/.influxdbv2` (496 B)<br>`/var/lib/influxdb` (184 KB) | `/etc/apt/sources.list.d/influxdata.list.ucf-dist` (780 B)<br>`/etc/default/influxdb2` (46 B)<br>`/etc/influxdb` (86 B)<br>`/root/.influxdbv2` (496 B)<br>`/var/lib/influxdb` (184 KB) | `influxdb` |
| elasticsearch | elastic | yes | `/etc/elasticsearch` (51 KB)<br>`/var/lib/elasticsearch` (154 KB) | `/var/lib/elasticsearch` (154 KB) | none |
| openldap | Debian | yes | `/etc/ldap/slapd.d` (39 KB)<br>`/var/backups/slapd-2.6.10+dfsg-1` (39 KB)<br>`/var/lib/ldap` (44 KB) | `/var/backups/slapd-2.6.10+dfsg-1` (39 KB)<br>`/var/lib/ldap` (44 KB) | `openldap` |
| postgresql.org | pgdg | yes | `/etc/apt/apt.conf.d/02autoremove-postgresql` (496 B)<br>`/etc/default/sysstat` (284 B)<br>`/etc/locale.conf` (35 B)<br>`/etc/locale.gen` (9 KB)<br>`/etc/postgresql` (41 KB)<br>`/etc/postgresql-common` (4 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/cache/postgresql` (0 B)<br>`/var/lib/postgresql` (47 MB)<br>`/var/log/postgresql` (1 KB) | none | `postgres` |
| mariadb.org | mariadb | yes | `/etc/mysql` (9 KB)<br>`/etc/systemd/system/mariadb.service.d` (20 B)<br>`/var/lib/mysql` (143 MB)<br>`/var/lib/stunnel4` (0 B)<br>`/var/log/mysql` (0 B)<br>`/var/log/stunnel4` (0 B) | `/etc/mysql` (629 B)<br>`/etc/systemd/system/mariadb.service.d` (20 B)<br>`/var/lib/mysql` (143 MB) | `mysql`<br>`stunnel4` |
| clickhouse | clickhouse | yes | `/etc/clickhouse-server` (122 KB)<br>`/etc/security/limits.d/clickhouse.conf` (62 B)<br>`/usr/bin/clickhouse-disks` (19 B)<br>`/usr/bin/clickhouse-git-import` (19 B)<br>`/var/lib/clickhouse` (2 MB)<br>`/var/log/clickhouse-keeper` (0 B)<br>`/var/log/clickhouse-server` (64 KB) | `/etc/clickhouse-server` (0 B)<br>`/etc/security/limits.d/clickhouse.conf` (62 B)<br>`/usr/bin/clickhouse-disks` (19 B)<br>`/usr/bin/clickhouse-git-import` (19 B)<br>`/var/lib/clickhouse` (2 MB)<br>`/var/log/clickhouse-keeper` (0 B)<br>`/var/log/clickhouse-server` (74 KB) | `clickhouse` |
| neo4j | neo4j | yes | `/etc/.java` (0 B)<br>`/etc/ssl/certs/java` (165 KB)<br>`/usr/lib/x86_64-linux-gnu/gio` (39 B)<br>`/usr/lib/x86_64-linux-gnu/gtk-3.0` (2 KB)<br>`/usr/share/glib-2.0` (42 KB)<br>`/var/lib/neo4j` (516 MB)<br>`/var/log/fontconfig.log` (606 B)<br>`/var/log/neo4j` (103 KB) | none | `neo4j` |
| opensearch | opensearch | no | `/etc/opensearch` (2 MB)<br>`/var/log/opensearch` (11 KB) | `/etc/opensearch` (8 KB)<br>`/var/log/opensearch` (11 KB) | `opensearch` |
| pgbouncer | Debian | yes | `/etc/apt/apt.conf.d/02autoremove-postgresql` (472 B)<br>`/etc/postgresql-common` (4 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/cache/postgresql` (0 B)<br>`/var/log/postgresql` (633 B) | `/var/log/postgresql` (633 B) | `postgres` |
| pgpool2 | Debian | yes | `/etc/apt/apt.conf.d/02autoremove-postgresql` (472 B)<br>`/etc/pgpool2` (56 KB)<br>`/etc/postgresql-common` (4 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/cache/postgresql` (0 B)<br>`/var/log/postgresql` (0 B) | `/var/log/postgresql` (0 B) | `postgres` |
| pgbackrest | Debian | no | `/etc/apt/apt.conf.d/02autoremove-postgresql` (472 B)<br>`/etc/postgresql-common` (4 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/cache/postgresql` (0 B) | none | `postgres` |
| barman | Debian |  | `/etc/ssh/ssh_host_ecdsa_key` (505 B)<br>`/etc/ssh/ssh_host_ecdsa_key.pub` (173 B)<br>`/etc/ssh/ssh_host_ed25519_key` (399 B)<br>`/etc/ssh/ssh_host_ed25519_key.pub` (93 B)<br>`/etc/ssh/ssh_host_rsa_key` (3 KB)<br>`/etc/ssh/ssh_host_rsa_key.pub` (565 B)<br>`/etc/ssh/sshd_config` (3 KB)<br>`/var/log/barman` (0 B) | none | none |
| patroni | Debian | no | none | none | none |
| firebird | Debian | yes | `/etc/firebird` (54 KB)<br>`/var/lib/firebird` (4 MB) | none | `firebird` |
| zookeeper | Debian | yes | `/etc/.java` (0 B)<br>`/etc/ssl/certs/java` (165 KB)<br>`/usr/lib/x86_64-linux-gnu/gio` (39 B)<br>`/usr/lib/x86_64-linux-gnu/gtk-3.0` (2 KB)<br>`/usr/share/glib-2.0` (42 KB)<br>`/var/log/fontconfig.log` (606 B) | none | none |
| nats-server | Debian | yes | none | none | `nats` |
| beanstalkd | Debian | yes | none | none | `beanstalkd` |
| gearman | Debian | yes | `/etc/memcached.conf` (1 KB)<br>`/var/lib/gearman` (0 B)<br>`/var/log/gearman-job-server` (0 B) | none | none |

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
| filebeat | elastic | yes | `/etc/filebeat` (1 MB)<br>`/var/lib/filebeat` (95 B)<br>`/var/log/filebeat` (696 B) | `/etc/filebeat` (625 B)<br>`/var/lib/filebeat` (95 B)<br>`/var/log/filebeat` (696 B) | none |
| zabbix-server | zabbix | yes | `/etc/php` (2 KB)<br>`/var/lib/php` (0 B)<br>`/var/lib/snmp` (0 B)<br>`/var/log/zabbix` (8 KB) | none | `zabbix` |
| zabbix-agent2 | zabbix | yes | `/var/log/zabbix` (7 KB) | none | `zabbix` |
| icinga2 | Debian | yes | `/etc/icinga2` (32 KB)<br>`/etc/nagios-plugins` (18 KB)<br>`/var/cache/icinga2` (725 B)<br>`/var/lib/icinga2` (48 KB)<br>`/var/lib/nagios` (0 B)<br>`/var/log/icinga2` (629 B) | `/var/lib/nagios` (0 B) | `nagios` |
| munin | Debian | yes | `/etc/munin` (96 KB)<br>`/var/cache/munin` (4 MB)<br>`/var/lib/man-db` (0 B)<br>`/var/lib/munin` (12 MB)<br>`/var/lib/munin-node` (3 KB)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/munin` (245 KB) | `/etc/munin` (0 B)<br>`/var/cache/munin` (4 MB)<br>`/var/lib/munin` (12 MB) | `munin` |
| monit | Debian | yes | `/var/lib/monit` (440 B)<br>`/var/log/monit.log` (570 B) | none | none |
| collectd | Debian | yes | `/etc/.java` (0 B)<br>`/etc/owfs.conf` (1 KB)<br>`/etc/ssl/certs/java` (165 KB)<br>`/var/lib/collectd` (27 MB)<br>`/var/log/fontconfig.log` (605 B) | none | `Debian-ow` |
| snmpd | Debian | yes | `/var/agentx` (0 B)<br>`/var/lib/snmp` (1 KB) | `/var/agentx` (0 B) | none |
| sysstat | Debian | yes | `/etc/default/sysstat` (284 B)<br>`/var/log/sysstat` (15 KB) | none | none |
| rsyslog | Debian | yes | `/etc/logrotate.d/rsyslog.disabled` (248 B)<br>`/var/log/kern.log` (165 KB)<br>`/var/log/syslog` (166 KB)<br>`/var/log/user.log` (52 B) | `/var/log/kern.log` (165 KB)<br>`/var/log/syslog` (166 KB)<br>`/var/log/user.log` (52 B) | none |
| cockpit | Debian | yes | `/etc/chatscripts` (2 KB)<br>`/etc/cockpit` (3 KB)<br>`/etc/issue.d` (23 B)<br>`/etc/motd.d` (23 B)<br>`/etc/ppp` (25 KB)<br>`/etc/systemd/system/ModemManager` (9 B)<br>`/usr/lib/x86_64-linux-gnu/gio` (150 B)<br>`/usr/share/glib-2.0` (39 KB)<br>`/var/cache/cracklib` (451 KB)<br>`/var/cache/swcatalog` (30 KB)<br>`/var/lib/NetworkManager` (1007 B)<br>`/var/lib/PackageKit` (32 KB)<br>`/var/lib/sgml-base` (287 B)<br>`/var/lib/udisks2` (0 B) | `/etc/cockpit` (3 KB)<br>`/etc/issue.d` (0 B)<br>`/etc/motd.d` (0 B)<br>`/etc/systemd/system/ModemManager` (9 B)<br>`/var/lib/udisks2` (0 B) | `dnsmasq`<br>`polkitd` |
| webmin | webmin | yes | none | none | none |
| nagios | Debian | yes | `/etc/apache2` (91 KB)<br>`/etc/lighttpd` (56 B)<br>`/etc/nagios-plugins` (34 KB)<br>`/etc/nagios4` (155 KB)<br>`/etc/php` (137 KB)<br>`/etc/samba` (8 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/apache2` (0 B)<br>`/var/lib/nagios` (0 B)<br>`/var/lib/nagios4` (48 KB)<br>`/var/lib/php` (0 B)<br>`/var/log/apache2` (2 KB)<br>`/var/log/nagios4` (1 KB)<br>`/var/www` (10 KB) | `/etc/nagios-plugins` (0 B)<br>`/var/lib/apache2` (0 B)<br>`/var/lib/nagios` (0 B) | `Debian-exim`<br>`_rpc`<br>`nagios` |
| cacti | Debian | yes | `/etc/apache2` (90 KB)<br>`/etc/cacti` (6 KB)<br>`/etc/dbconfig-common` (3 KB)<br>`/etc/lighttpd` (156 B)<br>`/etc/mysql` (10 KB)<br>`/etc/php` (138 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/apache2` (0 B)<br>`/var/lib/cacti` (40 B)<br>`/var/lib/mysql` (162 MB)<br>`/var/lib/php` (1 KB)<br>`/var/lib/snmp` (0 B)<br>`/var/log/apache2` (2 KB)<br>`/var/log/cacti` (0 B)<br>`/var/log/dbconfig-common` (551 B)<br>`/var/log/fontconfig.log` (2 KB)<br>`/var/www` (10 KB) | `/etc/apache2` (0 B)<br>`/etc/dbconfig-common` (3 KB)<br>`/etc/lighttpd` (0 B)<br>`/etc/mysql` (544 B)<br>`/var/lib/apache2` (0 B)<br>`/var/lib/mysql` (162 MB) | `mysql` |
| smokeping | Debian | yes | `/etc/apache2` (88 KB)<br>`/etc/lighttpd` (56 B)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/apache2` (0 B)<br>`/var/lib/smokeping` (11 MB)<br>`/var/log/apache2` (1 KB)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/www` (10 KB) | `/var/lib/apache2` (0 B) | `Debian-exim`<br>`smokeping` |
| prometheus-blackbox-exporter | Debian | yes | none | none | `prometheus` |
| prometheus-mysqld-exporter | Debian | no | none | none | `prometheus` |
| prometheus-postgres-exporter | Debian | yes | none | none | `prometheus` |
| prometheus-pushgateway | Debian | yes | `/etc/lighttpd` (56 B)<br>`/var/lib/prometheus` (2 KB) | none | `prometheus` |
| graphite | Debian | yes | `/etc/lighttpd` (56 B)<br>`/usr/lib/x86_64-linux-gnu/gio` (39 B)<br>`/usr/lib/x86_64-linux-gnu/gtk-3.0` (2 KB)<br>`/usr/share/glib-2.0` (42 KB)<br>`/var/lib/graphite` (730 KB)<br>`/var/log/carbon` (2 KB)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/graphite` (0 B) | `/var/lib/graphite` (426 KB) | `_graphite` |
| syslog-ng | Debian | yes | `/etc/lighttpd` (56 B)<br>`/etc/logrotate.d/syslog-ng.disabled` (534 B)<br>`/var/log/auth.log` (59 B)<br>`/var/log/cron.log` (130 B)<br>`/var/log/daemon.log` (23 KB)<br>`/var/log/error` (364 B)<br>`/var/log/kern.log` (144 KB)<br>`/var/log/messages` (152 KB)<br>`/var/log/syslog` (175 KB)<br>`/var/log/user.log` (41 B) | `/var/log/auth.log` (59 B)<br>`/var/log/cron.log` (130 B)<br>`/var/log/daemon.log` (23 KB)<br>`/var/log/error` (364 B)<br>`/var/log/kern.log` (144 KB)<br>`/var/log/messages` (152 KB)<br>`/var/log/syslog` (175 KB)<br>`/var/log/user.log` (41 B) | none |
| logwatch | Debian |  | none | none | `Debian-exim` |
| logcheck | Debian | no | `/var/lib/logcheck` (0 B)<br>`/var/mail/mail` (173 KB) | `/var/mail/mail` (173 KB) | `Debian-exim`<br>`logcheck` |
| victoria-metrics | Debian | yes | `/var/lib/victoria-metrics` (19 KB) | none | `_victoria-metrics` |
| vnstat | Debian | yes | `/var/lib/vnstat` (68 KB) | none | none |
| darkstat | Debian | yes | none | none | none |
| smartmontools | Debian | no | `/var/lib/smartmontools` (473 KB) | none | none |
| lm-sensors | Debian | yes | none | none | none |
| rasdaemon | Debian | yes | none | none | none |
| atop | Debian | yes | `/var/log/atop` (14 KB) | none | none |
| nrpe | Debian | yes | `/etc/nagios-plugins` (18 KB)<br>`/var/lib/nagios` (0 B) | `/var/lib/nagios` (0 B) | `nagios` |
| nsca | Debian | no | none | none | none |
| pcp | Debian | yes | `/var/lib/pcp` (102 KB)<br>`/var/log/pcp` (287 KB) | `/var/lib/pcp` (102 KB)<br>`/var/log/pcp` (287 KB) | `pcp` |
| arpwatch | Debian | yes | `/var/lib/arpwatch` (0 B) | none | `arpwatch` |
| logstash | elastic | yes | `/root/.m2` (495 B)<br>`/usr/lib/systemd/system/logstash.service` (670 B)<br>`/usr/share/logstash` (43 MB) | `/root/.m2` (495 B)<br>`/usr/share/logstash` (43 MB) | none |
| metricbeat | elastic | yes | `/etc/metricbeat` (2 MB)<br>`/var/lib/metricbeat` (95 B)<br>`/var/log/metricbeat` (1 KB) | `/etc/metricbeat` (351 B)<br>`/var/lib/metricbeat` (95 B)<br>`/var/log/metricbeat` (1 KB) | none |
| packetbeat | elastic | yes | `/var/lib/packetbeat` (95 B) | `/var/lib/packetbeat` (95 B) | none |
| auditbeat | elastic | no | `/var/lib/auditbeat` (95 B) | `/var/lib/auditbeat` (95 B) | none |
| heartbeat | elastic | yes | `/var/lib/heartbeat` (95 B) | `/var/lib/heartbeat` (95 B) | none |
| apm-server | elastic | yes | `/var/lib/apm-server` (94 B) | `/var/lib/apm-server` (94 B) | `apm-server` |
| influxdb1 | influxdata | yes | `/etc/apt/sources.list.d/influxdata.list.ucf-dist` (780 B)<br>`/etc/default/influxdb` (0 B)<br>`/var/lib/influxdb` (65 B) | `/etc/apt/sources.list.d/influxdata.list.ucf-dist` (780 B)<br>`/etc/default/influxdb` (0 B)<br>`/var/lib/influxdb` (65 B) | `influxdb` |
| tempo | grafana | yes | `/var/tempo` (0 B) | `/var/tempo` (0 B) | `tempo` |
| mimir | grafana | yes | `/var/lib/mimir` (1 MB) | `/var/lib/mimir` (1 MB) | `mimir` |
| pyroscope | grafana | yes | `/var/lib/pyroscope` (64 MB) | `/var/lib/pyroscope` (64 MB) | `pyroscope` |
| fluent-bit | fluentbit | yes | none | none | none |
| vector | vector | no | `/var/lib/vector` (0 B) | `/var/lib/vector` (0 B) | `vector` |
| datadog-agent | datadog | yes | `/etc/apt/trusted.gpg.d/datadog-archive-keyring.gpg` (13 KB)<br>`/etc/datadog-agent` (194 B)<br>`/etc/datadog-agent-rshell` (0 B)<br>`/usr/share/keyrings/datadog-archive-keyring.gpg` (13 KB)<br>`/usr/share/keyrings/datadog-archive-keyring.gpg~` (7 KB)<br>`/var/log/datadog` (956 B) | `/etc/apt/trusted.gpg.d/datadog-archive-keyring.gpg` (13 KB)<br>`/etc/datadog-agent-rshell` (0 B)<br>`/usr/share/keyrings/datadog-archive-keyring.gpg` (13 KB)<br>`/usr/share/keyrings/datadog-archive-keyring.gpg~` (7 KB) | none |
| falco | falco | no | `/etc/falco` (65 KB) | `/etc/falco` (30 B) | none |
| monitorix | Debian | yes | `/var/lib/libxml-sax-perl` (66 B)<br>`/var/lib/monitorix` (50 MB)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/monitorix` (2 KB)<br>`/var/log/monitorix-httpd` (0 B) | `/var/log/monitorix` (2 KB)<br>`/var/log/monitorix-httpd` (0 B) | none |
| netdata | Debian | yes | `/etc/netdata` (2 KB)<br>`/etc/systemd/system/netdata-updater.timer` (9 B)<br>`/var/cache/netdata` (2 MB)<br>`/var/lib/netdata` (10 KB)<br>`/var/log/netdata` (334 B) | `/etc/netdata` (0 B)<br>`/var/log/netdata` (334 B) | `netdata` |

## CI and forges

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| jenkins | jenkins | yes | `/etc/.java` (0 B)<br>`/etc/ssl/certs/java` (165 KB)<br>`/var/cache/jenkins` (63 MB)<br>`/var/lib/jenkins` (34 KB) | none | none |
| gitlab-runner | gitlab-runner | yes | `/etc/gitlab-runner` (112 B)<br>`/home/gitlab-runner` (0 B) | `/etc/gitlab-runner` (112 B)<br>`/home/gitlab-runner` (0 B) | `gitlab-runner` |
| rundeck | rundeck | yes | `/etc/.java` (0 B)<br>`/etc/rundeck` (24 KB)<br>`/etc/ssl/certs/java` (165 KB)<br>`/var/lib/rundeck` (11 MB)<br>`/var/log/rundeck` (63 KB) | `/etc/rundeck` (145 B)<br>`/var/lib/rundeck` (11 MB)<br>`/var/log/rundeck` (63 KB) | `rundeck`<br>`uuidd` |
| gitlab | gitlab | yes | `/etc/gitlab` (198 KB)<br>`/etc/ssh/ssh_host_ecdsa_key` (505 B)<br>`/etc/ssh/ssh_host_ecdsa_key.pub` (173 B)<br>`/etc/ssh/ssh_host_ed25519_key` (399 B)<br>`/etc/ssh/ssh_host_ed25519_key.pub` (93 B)<br>`/etc/ssh/ssh_host_rsa_key` (3 KB)<br>`/etc/ssh/ssh_host_rsa_key.pub` (565 B)<br>`/etc/ssh/sshd_config` (3 KB)<br>`/etc/sysctl.d/90-omnibus-gitlab-kernel.sem.conf` (58 B)<br>`/etc/sysctl.d/90-omnibus-gitlab-kernel.shmall.conf` (61 B)<br>`/etc/sysctl.d/90-omnibus-gitlab-kernel.shmmax.conf` (61 B)<br>`/opt/gitlab` (1 MB)<br>`/usr/bin/gitlab-backup-cli` (33 B)<br>`/usr/bin/gitlab-redis-cli` (32 B)<br>`/usr/bin/gitlabsos` (48 B)<br>`/usr/lib/systemd/system/gitlab-runsvdir.service` (243 B)<br>`/var/log/gitlab` (274 KB)<br>`/var/opt/gitlab` (493 MB) | `/etc/gitlab` (198 KB)<br>`/etc/sysctl.d/90-omnibus-gitlab-kernel.sem.conf` (58 B)<br>`/etc/sysctl.d/90-omnibus-gitlab-kernel.shmall.conf` (61 B)<br>`/etc/sysctl.d/90-omnibus-gitlab-kernel.shmmax.conf` (61 B)<br>`/opt/gitlab` (1 MB)<br>`/usr/bin/gitlab-backup-cli` (33 B)<br>`/usr/bin/gitlab-redis-cli` (32 B)<br>`/usr/bin/gitlabsos` (48 B)<br>`/usr/lib/systemd/system/gitlab-runsvdir.service` (243 B)<br>`/var/log/gitlab` (274 KB)<br>`/var/opt/gitlab` (493 MB) | `git`<br>`gitlab-psql`<br>`gitlab-redis`<br>`gitlab-www` |
| gitolite | Debian |  | `/etc/ssh/ssh_host_ecdsa_key` (505 B)<br>`/etc/ssh/ssh_host_ecdsa_key.pub` (173 B)<br>`/etc/ssh/ssh_host_ed25519_key` (399 B)<br>`/etc/ssh/ssh_host_ed25519_key.pub` (93 B)<br>`/etc/ssh/ssh_host_rsa_key` (3 KB)<br>`/etc/ssh/ssh_host_rsa_key.pub` (565 B)<br>`/etc/ssh/sshd_config` (3 KB) | none | none |
| gitweb | Debian | yes | `/etc/apache2` (88 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/apache2` (0 B)<br>`/var/lib/git` (26 KB)<br>`/var/log/apache2` (935 B)<br>`/var/www` (10 KB) | `/var/lib/apache2` (0 B)<br>`/var/lib/git` (26 KB) | none |
| cgit | Debian | yes | `/etc/apache2` (88 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/apache2` (0 B)<br>`/var/log/apache2` (375 B)<br>`/var/www` (10 KB) | `/var/lib/apache2` (0 B) | none |
| buildbot | Debian | no | `/var/lib/buildbot` (449 KB) | `/var/lib/buildbot` (449 KB) | `buildbot` |
| docker-registry | Debian | yes | none | none | `docker-registry` |
| apt-cacher-ng | Debian | yes | `/etc/apt-cacher-ng` (26 KB)<br>`/var/cache/apt-cacher-ng` (2 B)<br>`/var/lib/apt-cacher-ng` (912 B)<br>`/var/log/apt-cacher-ng` (0 B) | `/var/log/apt-cacher-ng` (0 B) | none |
| aptly | Debian |  | `/root/.aptly` (651 B)<br>`/root/.aptly.conf` (11 KB) | `/root/.aptly` (651 B)<br>`/root/.aptly.conf` (11 KB) | none |
| reprepro | Debian |  | none | none | none |
| subversion | Debian |  | none | none | none |
| nodejs | nodesource |  | `/root/.npm` (7 MB)<br>`/usr/bin/http-server` (47 B)<br>`/usr/lib/node_modules` (3 MB)<br>`/usr/share/man/man1/http-server.1` (55 B) | `/root/.npm` (7 MB)<br>`/usr/bin/http-server` (47 B)<br>`/usr/lib/node_modules` (3 MB)<br>`/usr/share/man/man1/http-server.1` (55 B) | none |

## Configuration and secrets

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| puppet-agent | Debian | yes | `/etc/lighttpd` (56 B)<br>`/etc/puppet` (568 B)<br>`/var/cache/puppet` (6 KB)<br>`/var/lib/puppet` (0 B) | none | `puppet` |
| salt-minion | salt | yes | `/etc/salt` (67 KB)<br>`/root/.local` (0 B)<br>`/var/cache/salt` (0 B)<br>`/var/log/salt` (683 B) | `/etc/salt` (6 B)<br>`/root/.local` (0 B)<br>`/var/cache/salt` (0 B)<br>`/var/log/salt` (683 B) | `salt` |
| vault | hashicorp | yes | `/opt/vault` (16 KB)<br>`/root/.cache` (0 B) | `/opt/vault` (16 KB)<br>`/root/.cache` (0 B) | `vault` |
| consul | hashicorp | no | `/opt/consul` (64 MB) | `/opt/consul` (64 MB) | none |
| nomad | hashicorp | yes | `/opt/nomad` (98 KB) | `/opt/nomad` (98 KB) | none |
| boundary | hashicorp | no | none | none | none |
| puppetserver | Debian | yes | `/etc/.java` (0 B)<br>`/etc/lighttpd` (56 B)<br>`/etc/puppet` (31 KB)<br>`/etc/ssl/certs/java` (165 KB)<br>`/var/lib/puppet` (13 KB)<br>`/var/lib/puppetserver` (0 B)<br>`/var/log/puppetserver` (13 KB) | `/var/lib/puppetserver` (0 B)<br>`/var/log/puppetserver` (13 KB) | `puppet` |
| openvox-agent | openvox |  | `/etc/puppetlabs` (2 KB)<br>`/opt/puppetlabs` (19 KB) | `/etc/puppetlabs` (0 B)<br>`/opt/puppetlabs` (10 KB) | none |
| openvox-server | openvox |  | `/etc/.java` (0 B)<br>`/etc/puppetlabs` (51 KB)<br>`/etc/ssl/certs/java` (165 KB)<br>`/opt/puppetlabs` (9 KB) | `/etc/puppetlabs` (28 KB)<br>`/opt/puppetlabs` (0 B) | `puppet` |
| salt-master | salt | yes | `/etc/salt` (58 KB)<br>`/root/.local` (0 B)<br>`/var/cache/salt` (172 B)<br>`/var/log/salt` (101 B) | `/etc/salt` (2 KB)<br>`/root/.local` (0 B)<br>`/var/cache/salt` (172 B)<br>`/var/log/salt` (101 B) | `salt` |
| cfengine3 | Debian | yes | `/var/lib/cfengine3` (1014 KB) | none | none |
| etckeeper | Debian | yes | `/etc/.etckeeper` (12 KB)<br>`/etc/.git` (560 KB)<br>`/etc/.gitignore` (986 B)<br>`/root/.gitconfig` (40 B)<br>`/var/cache/etckeeper` (12 KB) | `/root/.gitconfig` (40 B) | none |
| cloud-init | Debian |  | `/etc/locale.conf` (35 B)<br>`/etc/locale.gen` (9 KB) | none | none |
| ansible | Debian |  | `/etc/ansible` (40 KB)<br>`/root/.ansible` (14 B) | `/etc/ansible` (40 KB)<br>`/root/.ansible` (14 B) | none |
| step-ca | smallstep |  | `/root/.step` (4 KB)<br>`/usr/share/bash-completion/completions/step` (449 B) | `/root/.step` (4 KB)<br>`/usr/share/bash-completion/completions/step` (449 B) | none |
| foreman-proxy | foreman | no | `/etc/lighttpd` (56 B)<br>`/var/lib/foreman-proxy` (0 B)<br>`/var/log/foreman-proxy` (1 KB) | `/var/lib/foreman-proxy` (0 B)<br>`/var/log/foreman-proxy` (1 KB) | `foreman-proxy` |
| packer | hashicorp |  | `/root/.cache` (0 B)<br>`/root/.config` (704 B) | `/root/.cache` (0 B)<br>`/root/.config` (704 B) | none |
| terraform | hashicorp |  | `/root/.terraform.d` (394 B) | `/root/.terraform.d` (394 B) | none |
| azure-cli | microsoft |  | `/etc/lighttpd` (56 B)<br>`/root/.azure` (7 KB) | `/root/.azure` (7 KB) | none |
| google-cloud-cli | google |  | `/root/.config` (3 KB) | `/root/.config` (3 KB) | none |
| powershell | microsoft |  | `/opt/microsoft` (0 B)<br>`/root/.cache` (247 KB)<br>`/root/.config` (190 B)<br>`/root/.dotnet` (0 B)<br>`/root/.local` (0 B) | `/root/.cache` (247 KB)<br>`/root/.config` (190 B)<br>`/root/.dotnet` (0 B)<br>`/root/.local` (0 B) | none |
| aws-cli | Debian |  | `/root/.aws` (29 B) | `/root/.aws` (29 B) | none |
| rclone | Debian |  | `/root/.config` (21 B) | `/root/.config` (21 B) | none |

## Security and access

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| openssh-server | Debian | yes | `/etc/ssh/ssh_host_ecdsa_key` (505 B)<br>`/etc/ssh/ssh_host_ecdsa_key.pub` (173 B)<br>`/etc/ssh/ssh_host_ed25519_key` (399 B)<br>`/etc/ssh/ssh_host_ed25519_key.pub` (93 B)<br>`/etc/ssh/ssh_host_rsa_key` (3 KB)<br>`/etc/ssh/ssh_host_rsa_key.pub` (565 B)<br>`/etc/ssh/sshd_config` (3 KB) | none | none |
| fail2ban | Debian | yes | `/etc/logrotate.d/rsyslog.disabled` (248 B)<br>`/var/lib/fail2ban` (72 KB)<br>`/var/log/fail2ban.log` (2 KB)<br>`/var/log/kern.log` (52 KB)<br>`/var/log/syslog` (54 KB) | `/var/log/kern.log` (52 KB)<br>`/var/log/syslog` (54 KB) | none |
| crowdsec | Debian | yes | `/etc/crowdsec` (53 KB)<br>`/var/lib/crowdsec` (8 MB)<br>`/var/log/crowdsec.log` (44 KB)<br>`/var/log/crowdsec_api.log` (1 KB) | none | none |
| ufw | Debian | yes | `/etc/ufw` (20 KB) | none | none |
| firewalld | Debian | yes | `/etc/firewalld` (5 KB)<br>`/var/lib/sgml-base` (287 B)<br>`/var/log/firewalld` (0 B) | `/etc/firewalld` (353 B)<br>`/var/log/firewalld` (0 B) | `polkitd` |
| nftables | Debian | yes | none | none | none |
| clamav | Debian | yes | `/etc/clamav` (3 KB)<br>`/etc/logrotate.d/clamav-daemon` (382 B)<br>`/etc/logrotate.d/clamav-freshclam` (409 B)<br>`/etc/systemd/system/clamav-daemon.service.d` (93 B)<br>`/var/lib/clamav` (90 B)<br>`/var/log/clamav` (3 KB) | none | none |
| auditd | Debian | no | `/etc/audit` (3 KB) | none | none |
| wazuh-agent | wazuh | no | `/var/ossec` (6 KB) | none | none |
| sssd | Debian | no | `/var/cache/cracklib` (451 KB) | none | `sssd` |
| teleport | teleport | yes | `/etc/teleport.yaml` (451 B)<br>`/opt/teleport` (0 B)<br>`/root/.tsh` (0 B)<br>`/usr/lib/systemd/system/teleport.service` (435 B)<br>`/var/lib/teleport` (207 KB) | `/etc/teleport.yaml` (451 B)<br>`/opt/teleport` (0 B)<br>`/root/.tsh` (0 B)<br>`/usr/lib/systemd/system/teleport.service` (435 B)<br>`/var/lib/teleport` (207 KB) | none |
| openvpn | Debian | yes | `/etc/openvpn` (2 KB)<br>`/var/lib/sgml-base` (287 B) | none | `polkitd` |
| wireguard | Debian |  | none | none | none |
| strongswan | Debian | yes | none | none | none |
| tailscale | tailscale | yes | `/var/cache/tailscale` (0 B)<br>`/var/lib/tailscale` (1 KB) | `/var/cache/tailscale` (0 B) | none |
| netbird | netbird | yes | `/etc/systemd/networkd.conf.d` (0 B)<br>`/var/lib/netbird` (2 KB)<br>`/var/log/netbird` (2 KB) | `/etc/systemd/networkd.conf.d` (0 B)<br>`/var/lib/netbird` (2 KB)<br>`/var/log/netbird` (2 KB) | none |
| zerotier | zerotier | yes | `/var/lib/zerotier-one` (1 KB) | `/var/lib/zerotier-one` (1 KB) | `zerotier-one` |
| cloudflared | cloudflared |  | none | none | none |
| kerberos | Debian | yes | `/etc/default/krb5-kdc` (279 B)<br>`/etc/krb5kdc` (584 B)<br>`/var/lib/krb5kdc` (16 KB) | `/etc/krb5kdc` (76 B)<br>`/var/lib/krb5kdc` (16 KB) | none |
| samba-ad-dc | Debian | yes | `/etc/krb5.conf` (2 KB)<br>`/etc/samba` (314 B)<br>`/var/cache/samba` (10 KB)<br>`/var/lib/samba` (45 MB)<br>`/var/log/samba` (13 KB) | none | none |
| freeipa-client | Debian |  | `/etc/krb5.conf` (2 KB)<br>`/var/cache/cracklib` (451 KB)<br>`/var/lib/certmonger` (5 KB) | none | `_chrony`<br>`sssd` |
| aide | Debian |  | `/etc/aide` (158 KB)<br>`/etc/cron.daily/dailyaidecheck` (510 B)<br>`/etc/default/aide` (4 KB)<br>`/var/lib/aide` (9 MB)<br>`/var/log/aide` (1 KB) | `/etc/aide` (158 KB)<br>`/etc/cron.daily/dailyaidecheck` (510 B)<br>`/etc/default/aide` (4 KB)<br>`/var/log/aide` (1 KB) | `Debian-exim`<br>`_aide` |
| rkhunter | Debian |  | `/etc/default/rkhunter` (930 B)<br>`/etc/lighttpd` (56 B)<br>`/var/lib/rkhunter` (60 KB)<br>`/var/log/rkhunter.log` (122 KB)<br>`/var/log/rkhunter.log.old` (4 KB) | `/var/log/rkhunter.log` (122 KB)<br>`/var/log/rkhunter.log.old` (4 KB) | `Debian-exim` |
| chkrootkit | Debian | no | `/var/log/chkrootkit` (32 KB)<br>`/var/mail/mail` (12 KB) | `/var/mail/mail` (12 KB) | `Debian-exim` |
| tripwire | Debian |  | `/etc/tripwire` (17 KB) | none | `Debian-exim` |
| samhain | Debian | no | none | none | none |
| lynis | Debian | yes | `/var/log/lynis-report.dat` (40 KB)<br>`/var/log/lynis.log` (671 KB) | none | none |
| suricata | Debian | yes | `/var/lib/suricata` (50 MB)<br>`/var/log/suricata` (88 KB) | `/var/lib/suricata` (50 MB)<br>`/var/log/suricata` (88 KB) | none |
| psad | Debian | yes | `/etc/logrotate.d/rsyslog.disabled` (248 B)<br>`/etc/psad` (115 KB)<br>`/var/lib/psad` (0 B)<br>`/var/log/kern.log` (186 KB)<br>`/var/log/messages` (0 B)<br>`/var/log/psad` (1 KB)<br>`/var/log/syslog` (191 KB)<br>`/var/mail/mail` (1 KB) | `/var/log/kern.log` (186 KB)<br>`/var/log/messages` (0 B)<br>`/var/log/syslog` (191 KB)<br>`/var/mail/mail` (1 KB) | `Debian-exim` |
| sshguard | Debian | yes | none | none | none |
| shorewall | Debian | no | `/etc/shorewall` (206 KB)<br>`/var/lib/shorewall` (146 KB)<br>`/var/log/shorewall-init.log` (9 KB) | `/etc/shorewall` (198 KB)<br>`/var/log/shorewall-init.log` (9 KB) | none |
| iptables-persistent | Debian | yes | `/etc/iptables` (997 B) | none | none |
| opensnitch | Debian | yes | `/etc/opensnitchd` (7 KB)<br>`/etc/xdg/autostart` (450 B)<br>`/usr/lib/x86_64-linux-gnu/gio` (39 B)<br>`/usr/lib/x86_64-linux-gnu/gtk-3.0` (2 KB)<br>`/usr/share/glib-2.0` (42 KB)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/opensnitchd.log` (3 KB) | `/etc/opensnitchd` (0 B)<br>`/etc/xdg/autostart` (0 B)<br>`/var/log/opensnitchd.log` (3 KB) | none |
| usbguard | Debian | no | `/etc/usbguard` (7 KB)<br>`/var/log/usbguard` (0 B) | `/etc/usbguard` (57 B)<br>`/var/log/usbguard` (0 B) | none |
| tor | Debian | yes | `/var/lib/tor` (426 B)<br>`/var/log/tor` (0 B) | none | `debian-tor` |
| i2pd | Debian | yes | `/var/lib/i2pd` (2 KB)<br>`/var/log/i2pd` (2 KB) | none | `i2pd` |
| stubby | Debian | yes | none | none | none |
| dnscrypt-proxy | Debian | yes | `/var/cache/dnscrypt-proxy` (280 KB)<br>`/var/log/dnscrypt-proxy` (0 B) | `/var/cache/dnscrypt-proxy` (280 KB)<br>`/var/log/dnscrypt-proxy` (0 B) | `_dnscrypt-proxy` |
| freeradius | Debian | no | `/etc/freeradius` (1 MB)<br>`/etc/freetds` (1 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/log/freeradius` (8 KB) | none | none |
| ocserv | Debian | yes | `/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/ocserv` (0 B) | `/var/lib/ocserv` (0 B) | `dnsmasq`<br>`ocserv` |
| tinc | Debian | yes | `/etc/tinc` (2 KB) | `/etc/tinc` (2 KB) | none |
| nebula | Debian |  | `/etc/nebula` (409 B) | `/etc/nebula` (409 B) | none |
| n2n | Debian | yes | none | none | none |
| xl2tpd | Debian | yes | `/etc/chatscripts` (2 KB)<br>`/etc/ppp` (25 KB) | none | none |
| knockd | Debian | yes | none | none | none |
| endlessh | Debian | no | `/etc/endlessh` (0 B) | `/etc/endlessh` (0 B) | none |
| unattended-upgrades | Debian | yes | `/etc/apt/apt.conf.d/20auto-upgrades` (80 B)<br>`/etc/apt/apt.conf.d/50unattended-upgrades` (7 KB)<br>`/etc/apt/sources.list` (0 B)<br>`/var/log/unattended-upgrades` (793 B) | `/etc/apt/sources.list` (0 B)<br>`/var/log/unattended-upgrades` (793 B) | none |
| needrestart | Debian |  | none | none | none |
| acct | Debian | yes | `/var/log/account` (6 KB) | none | none |
| opendkim | Debian | yes | `/etc/dkimkeys` (3 KB) | `/etc/dkimkeys` (2 KB) | `opendkim` |
| fwknop | Debian | no | none | none | none |
| crowdsec.net | crowdsec | yes | `/etc/crowdsec` (819 KB)<br>`/var/lib/crowdsec` (57 MB)<br>`/var/log/crowdsec.log` (8 KB)<br>`/var/log/crowdsec_api.log` (895 B) | `/var/log/crowdsec.log` (8 KB)<br>`/var/log/crowdsec_api.log` (895 B) | none |
| warp | cloudflarewarp | yes | `/usr/lib/x86_64-linux-gnu/gio` (150 B)<br>`/usr/lib/x86_64-linux-gnu/gtk-3.0` (2 KB)<br>`/usr/share/glib-2.0` (42 KB)<br>`/var/lib/xfonts` (107 B)<br>`/var/log/fontconfig.log` (4 KB) | none | `tss` |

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
| nfs-server | Debian | no | `/etc/default/nfs-kernel-server` (225 B)<br>`/etc/idmapd.conf` (171 B)<br>`/etc/nfs.conf` (2 KB)<br>`/var/lib/nfs` (16 KB) | `/var/lib/nfs` (16 KB) | `_rpc`<br>`statd` |
| vsftpd | Debian | yes | `/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB) | none | `ftp` |
| glusterfs | Debian | yes | `/etc/idmapd.conf` (171 B)<br>`/etc/nfs.conf` (2 KB)<br>`/var/lib/glusterd` (57 B)<br>`/var/log/glusterfs` (4 KB) | none | `_rpc`<br>`statd` |
| postfix | Debian | yes | `/etc/aliases` (51 B)<br>`/etc/aliases.db` (12 KB)<br>`/etc/postfix` (29 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/postfix` (33 B)<br>`/var/mail/root` (391 B)<br>`/var/spool/postfix` (33 B) | `/etc/aliases` (51 B)<br>`/etc/aliases.db` (12 KB)<br>`/var/mail/root` (391 B) | `postfix` |
| dovecot | Debian | yes | `/etc/dovecot` (67 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/dovecot` (58 B) | `/etc/dovecot` (67 KB)<br>`/var/lib/dovecot` (58 B) | none |
| isc-dhcp-server | Debian | no | `/etc/default/isc-dhcp-server` (625 B)<br>`/etc/selinux/config` (584 B)<br>`/var/lib/dhcp` (444 B) | none | none |
| powerdns | Debian | no | `/var/lib/powerdns` (0 B)<br>`/var/spool/powerdns` (0 B) | `/var/lib/powerdns` (0 B)<br>`/var/spool/powerdns` (0 B) | `pdns` |
| knot | Debian | yes | `/var/lib/knot` (9 KB) | none | none |
| nsd | Debian | yes | `/etc/nsd` (8 KB)<br>`/var/lib/nsd` (826 B) | none | none |
| dnsdist | Debian | yes | none | none | `_dnsdist` |
| frr | Debian | yes | `/etc/frr` (12 KB)<br>`/root/.history_frr` (26 B)<br>`/var/lib/frr` (0 B)<br>`/var/tmp/frr` (8 KB) | `/etc/frr` (489 B)<br>`/root/.history_frr` (26 B)<br>`/var/tmp/frr` (8 KB) | `frr` |
| bird2 | Debian | yes | `/etc/bird` (6 KB) | none | none |
| radvd | Debian | no | none | none | `radvd` |
| avahi | Debian | yes | none | none | none |
| ntpsec | Debian | yes | `/var/lib/ntpsec` (0 B) | none | none |
| openntpd | Debian | yes | `/var/lib/openntpd` (0 B) | none | `ntpd` |
| tftpd-hpa | Debian | no | none | none | `tftp` |
| proftpd | Debian | yes | `/etc/proftpd` (1 MB)<br>`/var/log/proftpd` (306 B) | none | none |
| pure-ftpd | Debian | yes | `/etc/default/pure-ftpd-common` (817 B)<br>`/etc/inetd.conf` (1 KB)<br>`/etc/pure-ftpd` (12 KB)<br>`/etc/subgid-` (21 B)<br>`/etc/subuid-` (21 B) | `/etc/subgid-` (21 B)<br>`/etc/subuid-` (21 B) | none |
| rsync | Debian | yes | none | none | none |
| syncthing | Debian | yes | `/root/.local` (20 KB)<br>`/root/Sync` (113 B) | `/root/.local` (20 KB)<br>`/root/Sync` (113 B) | none |
| syncthing.net | syncthing | yes | `/root/.local` (91 KB) | `/root/.local` (91 KB) | none |
| minidlna | Debian | yes | `/var/cache/minidlna` (76 KB)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/minidlna` (0 B) | none | `minidlna` |
| netatalk | Debian | yes | `/etc/cups` (40 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/root/.cache` (0 B)<br>`/usr/lib/x86_64-linux-gnu/gio` (150 B)<br>`/usr/share/glib-2.0` (42 KB)<br>`/var/cache/cracklib` (451 KB)<br>`/var/cache/cups` (296 KB)<br>`/var/lib/colord` (0 B)<br>`/var/lib/netatalk` (402 B)<br>`/var/lib/saned` (0 B)<br>`/var/lib/sgml-base` (287 B)<br>`/var/lib/xfonts` (107 B)<br>`/var/log/cups` (623 B) | `/etc/cups` (91 B)<br>`/root/.cache` (0 B)<br>`/var/lib/netatalk` (402 B)<br>`/var/lib/saned` (0 B) | `colord`<br>`polkitd` |
| exim4 | Debian | yes | `/etc/aliases` (185 B)<br>`/etc/default/exim4` (269 B)<br>`/etc/exim4` (146 KB)<br>`/etc/mailname` (7 B)<br>`/var/lib/exim4` (25 KB)<br>`/var/log/exim4` (953 B)<br>`/var/mail/mail` (423 B)<br>`/var/spool/exim4` (0 B) | `/etc/aliases` (185 B)<br>`/etc/mailname` (7 B)<br>`/var/mail/mail` (423 B) | `Debian-exim` |
| opensmtpd | Debian | yes | `/etc/aliases` (344 B)<br>`/var/spool/smtpd` (0 B) | `/etc/aliases` (344 B) | none |
| rspamd | Debian | yes | `/etc/lighttpd` (56 B)<br>`/var/lib/rspamd` (2 MB)<br>`/var/lib/valkey` (89 B)<br>`/var/log/rspamd` (24 KB)<br>`/var/log/valkey` (1 KB) | none | `_rspamd` |
| spamassassin | Debian | yes | `/root/.spamassassin` (26 KB)<br>`/var/lib/libxml-sax-perl` (66 B) | `/root/.spamassassin` (26 KB) | `debian-spamd` |
| opendmarc | Debian | yes | `/etc/dbconfig-common` (3 KB)<br>`/var/log/dbconfig-common` (169 B) | `/etc/dbconfig-common` (3 KB) | `opendmarc` |
| amavisd-new | Debian | yes | `/var/lib/amavis` (0 B) | none | `Debian-exim` |
| mailman3 | Debian | no | `/etc/dbconfig-common` (6 KB)<br>`/etc/lighttpd` (56 B)<br>`/etc/mailman3` (23 KB)<br>`/etc/nginx` (27 KB)<br>`/etc/odbcinst.ini` (0 B)<br>`/var/lib/mailman3` (13 MB)<br>`/var/lib/nginx` (0 B)<br>`/var/lib/sgml-base` (356 B)<br>`/var/log/dbconfig-common` (180 B)<br>`/var/log/fontconfig.log` (3 KB)<br>`/var/log/mailman3` (3 KB)<br>`/var/log/nginx` (220 B)<br>`/var/www` (615 B) | `/etc/dbconfig-common` (6 KB)<br>`/etc/mailman3` (0 B)<br>`/var/lib/mailman3` (0 B)<br>`/var/log/mailman3` (0 B)<br>`/var/www` (615 B) | `Debian-exim` |
| cyrus-imapd | Debian | no | `/usr/lib/cyrus` (48 B)<br>`/var/lib/cyrus` (1017 B)<br>`/var/spool/cyrus` (0 B)<br>`/var/spool/sieve` (0 B) | `/var/lib/cyrus` (1017 B)<br>`/var/spool/cyrus` (0 B)<br>`/var/spool/sieve` (0 B) | `Debian-exim`<br>`cyrus` |
| roundcube | Debian | yes | `/etc/apache2` (89 KB)<br>`/etc/dbconfig-common` (3 KB)<br>`/etc/lighttpd` (56 B)<br>`/etc/php` (138 KB)<br>`/etc/roundcube` (74 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/apache2` (0 B)<br>`/var/lib/dbconfig-common` (184 KB)<br>`/var/lib/php` (0 B)<br>`/var/log/apache2` (2 KB)<br>`/var/log/dbconfig-common` (122 B)<br>`/var/www` (10 KB) | `/etc/dbconfig-common` (3 KB)<br>`/var/lib/apache2` (0 B)<br>`/var/lib/dbconfig-common` (184 KB) | none |
| courier-imap | Debian | yes | `/etc/courier` (59 KB)<br>`/var/lib/courier` (0 B) | `/var/lib/courier` (0 B) | `Debian-exim`<br>`courier` |
| postgrey | Debian | yes | `/etc/default/postgrey` (460 B)<br>`/etc/postgrey` (11 KB)<br>`/var/lib/postgrey` (11 MB) | none | `postfix`<br>`postgrey` |
| prosody | Debian | yes | `/etc/prosody` (13 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/prosody` (401 B)<br>`/var/log/prosody` (2 KB) | `/etc/prosody` (0 B) | none |
| ejabberd | Debian | no | `/etc/default/ejabberd` (6 KB)<br>`/etc/ejabberd` (10 KB)<br>`/var/lib/ejabberd` (1 MB)<br>`/var/log/ejabberd` (18 KB) | none | none |
| coturn | Debian | yes | `/var/lib/turn` (68 KB)<br>`/var/log/turn_439_2026-12-23.log` (90 B) | `/var/log/turn_439_2026-12-23.log` (90 B) | none |
| mumble-server | Debian | yes | `/var/lib/mumble-server` (112 KB) | none | `ice` |
| cups | Debian | yes | `/etc/cups` (41 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/usr/lib/x86_64-linux-gnu/gio` (39 B)<br>`/usr/share/glib-2.0` (408 B)<br>`/var/cache/cups` (297 KB)<br>`/var/lib/colord` (0 B)<br>`/var/lib/saned` (0 B)<br>`/var/lib/sgml-base` (287 B)<br>`/var/lib/xfonts` (107 B)<br>`/var/log/cups` (1 KB)<br>`/var/spool/cups` (1 KB) | `/etc/cups` (91 B)<br>`/var/lib/saned` (0 B) | `colord`<br>`polkitd` |
| autofs | Debian | no | `/etc/auto.misc` (519 B)<br>`/etc/auto.net` (2 KB)<br>`/etc/auto.smb` (2 KB)<br>`/etc/autofs.conf` (16 KB)<br>`/etc/default/autofs` (339 B)<br>`/etc/idmapd.conf` (171 B)<br>`/etc/nfs.conf` (2 KB) | none | `_rpc`<br>`statd` |
| ceph | Debian |  | `/etc/ceph` (155 B)<br>`/etc/lighttpd` (56 B)<br>`/etc/nvme` (289 B)<br>`/var/lib/smartmontools` (473 KB) | none | `_chrony`<br>`ceph`<br>`uuidd` |
| drbd | Debian |  | none | none | `Debian-exim` |
| iscsi | Debian | no | `/etc/iscsi` (16 KB) | none | none |
| targetcli | Debian |  | `/root/.targetcli` (667 B) | `/root/.targetcli` (667 B) | none |
| lvm2 | Debian | yes | none | none | none |
| mdadm | Debian |  | `/etc/default/mdadm` (854 B) | none | none |
| multipath | Debian | no | `/etc/initramfs-tools` (2 KB)<br>`/etc/multipath` (200 B) | `/etc/multipath` (200 B) | none |
| moosefs | Debian | no | none | none | none |
| radicale | Debian | no | `/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/cache/radicale` (0 B)<br>`/var/log/radicale` (0 B) | none | `radicale` |
| davfs2 | Debian |  | none | none | `davfs2` |
| xinetd | Debian | yes | `/etc/xinetd.d` (5 KB) | none | none |
| ngircd | Debian | yes | none | none | none |
| icecast2 | Debian | yes | `/var/log/icecast2` (795 B) | none | none |
| network-manager | Debian | yes | `/etc/NetworkManager` (262 B)<br>`/etc/chatscripts` (2 KB)<br>`/etc/ppp` (25 KB)<br>`/etc/systemd/system/ModemManager` (9 B)<br>`/var/lib/NetworkManager` (1007 B)<br>`/var/lib/sgml-base` (287 B) | `/etc/NetworkManager` (204 B)<br>`/etc/systemd/system/ModemManager` (9 B) | `dnsmasq`<br>`polkitd` |
| netplan | Debian |  | `/usr/share/netplan` (259 KB) | `/usr/share/netplan` (259 KB) | none |
| openvswitch | Debian | yes | `/etc/openvswitch` (101 B)<br>`/var/lib/openvswitch` (17 KB)<br>`/var/log/openvswitch` (1 KB) | `/var/lib/openvswitch` (17 KB)<br>`/var/log/openvswitch` (0 B) | `uuidd` |
| hostapd | Debian | no | none | none | none |
| lldpd | Debian | yes | none | none | none |

## Virtual machines and backups

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| libvirt | Debian | yes | `/etc/iscsi` (16 KB)<br>`/etc/libvirt` (90 KB)<br>`/root/.cache` (20 KB)<br>`/usr/lib/x86_64-linux-gnu/gio` (150 B)<br>`/usr/lib/x86_64-linux-gnu/gtk-3.0` (2 KB)<br>`/usr/share/glib-2.0` (42 KB)<br>`/var/cache/libvirt` (204 KB)<br>`/var/lib/libvirt` (193 KB)<br>`/var/lib/machines` (0 B)<br>`/var/lib/portables` (0 B)<br>`/var/lib/sgml-base` (287 B)<br>`/var/lib/swtpm-localca` (0 B)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/libvirt` (3 KB) | `/etc/libvirt` (3 KB)<br>`/root/.cache` (20 KB)<br>`/var/lib/libvirt` (193 KB)<br>`/var/lib/machines` (0 B)<br>`/var/lib/portables` (0 B)<br>`/var/lib/swtpm-localca` (0 B) | `dnsmasq`<br>`libvirt-qemu`<br>`polkitd`<br>`tss` |
| borgmatic | Debian | yes | `/etc/borgmatic` (55 KB) | `/etc/borgmatic` (55 KB) | none |
| bacula-fd | Debian | yes | `/etc/bacula` (2 KB)<br>`/etc/default/bacula-fd` (214 B)<br>`/var/lib/bacula` (196 B) | `/etc/bacula` (0 B) | `bacula` |
| pacemaker | Debian | yes | `/etc/initramfs-tools` (2 KB)<br>`/etc/lighttpd` (56 B)<br>`/etc/pacemaker` (4 KB)<br>`/var/lib/corosync` (8 B)<br>`/var/lib/heartbeat` (0 B)<br>`/var/lib/pacemaker` (4 KB)<br>`/var/lib/pcsd` (4 KB)<br>`/var/lib/sgml-base` (356 B)<br>`/var/log/corosync` (5 KB)<br>`/var/log/pacemaker` (55 KB)<br>`/var/log/pcsd` (2 KB) | `/var/lib/heartbeat` (0 B) | `hacluster` |
| cri-o | crio | yes | `/etc/crio` (0 B)<br>`/opt/cni` (0 B)<br>`/var/lib/containers` (69 B)<br>`/var/lib/crio` (0 B)<br>`/var/log/crio` (0 B) | `/etc/crio` (0 B)<br>`/opt/cni` (0 B)<br>`/var/lib/containers` (69 B)<br>`/var/lib/crio` (0 B)<br>`/var/log/crio` (0 B) | none |
| qemu-guest-agent | Debian | no | none | none | none |
| open-vm-tools | Debian | no | none | none | none |
| proxmox-backup-client | proxmox |  | none | none | none |
| bareos | bareos | yes | `/etc/bareos` (1 KB)<br>`/var/lib/bareos` (192 B) | `/etc/bareos` (0 B)<br>`/var/lib/bareos` (192 B) | `bareos` |
| bareos-server | bareos | yes | `/etc/apt/apt.conf.d/02autoremove-postgresql` (496 B)<br>`/etc/bareos` (14 KB)<br>`/etc/dbconfig-common` (3 KB)<br>`/etc/default/sysstat` (284 B)<br>`/etc/locale.conf` (35 B)<br>`/etc/locale.gen` (9 KB)<br>`/etc/postgresql` (40 KB)<br>`/etc/postgresql-common` (4 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/cache/postgresql` (0 B)<br>`/var/lib/postgresql` (39 MB)<br>`/var/log/dbconfig-common` (78 B)<br>`/var/log/postgresql` (1 KB) | `/etc/bareos` (0 B)<br>`/etc/dbconfig-common` (3 KB) | `Debian-exim`<br>`bareos`<br>`postgres` |
| bacula-director | Debian |  | `/etc/bacula` (62 KB)<br>`/etc/dbconfig-common` (3 KB)<br>`/etc/default/bacula-sd` (370 B)<br>`/var/lib/bacula` (392 KB)<br>`/var/log/dbconfig-common` (122 B) | `/etc/dbconfig-common` (3 KB) | `bacula` |
| amanda | Debian |  | `/etc/inetd.conf` (1 KB)<br>`/var/backups/.amandahosts` (16 B)<br>`/var/backups/.profile` (23 B)<br>`/var/lib/amanda` (0 B)<br>`/var/lib/libxml-sax-perl` (66 B)<br>`/var/log/amanda` (147 B) | `/var/backups/.profile` (23 B) | `Debian-exim` |
| burp | Debian | yes | `/etc/burp` (44 KB)<br>`/var/spool/burp` (87 B) | `/etc/burp` (31 KB)<br>`/var/spool/burp` (87 B) | none |
| backuppc | Debian | yes | `/etc/apache2` (88 KB)<br>`/etc/backuppc` (178 KB)<br>`/etc/samba` (8 KB)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/var/lib/apache2` (0 B)<br>`/var/lib/backuppc` (1 KB)<br>`/var/log/apache2` (935 B)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/www` (10 KB) | `/etc/apache2` (0 B)<br>`/etc/backuppc` (0 B)<br>`/var/lib/apache2` (0 B)<br>`/var/lib/backuppc` (1 KB) | `Debian-exim`<br>`backuppc` |
| rsnapshot | Debian |  | `/var/cache/rsnapshot` (949 KB) | `/var/cache/rsnapshot` (949 KB) | none |
| snapper | Debian |  | `/var/log/snapper.log` (659 B) | `/var/log/snapper.log` (659 B) | none |
| timeshift | Debian |  | `/etc/timeshift` (1 KB)<br>`/root/.temp` (0 B)<br>`/usr/lib/x86_64-linux-gnu/gio` (39 B)<br>`/usr/lib/x86_64-linux-gnu/gtk-3.0` (2 KB)<br>`/usr/share/glib-2.0` (45 KB)<br>`/var/lib/sgml-base` (287 B)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/timeshift` (2 KB) | `/etc/timeshift` (548 B)<br>`/root/.temp` (0 B)<br>`/var/log/timeshift` (2 KB) | `polkitd` |
| rdiff-backup | Debian |  | none | none | none |
| backupninja | Debian |  | `/var/log/backupninja.log` (88 B) | `/var/log/backupninja.log` (88 B) | `Debian-exim` |
| restic | Debian |  | `/etc/lighttpd` (56 B)<br>`/root/.cache` (1 KB) | `/root/.cache` (1 KB) | none |
| borgbackup | Debian |  | `/root/.cache` (45 KB)<br>`/root/.config` (52 B) | `/root/.cache` (45 KB)<br>`/root/.config` (52 B) | none |
| ganeti | Debian | yes | `/etc/ssh/ssh_host_ecdsa_key` (505 B)<br>`/etc/ssh/ssh_host_ecdsa_key.pub` (173 B)<br>`/etc/ssh/ssh_host_ed25519_key` (399 B)<br>`/etc/ssh/ssh_host_ed25519_key.pub` (93 B)<br>`/etc/ssh/ssh_host_rsa_key` (3 KB)<br>`/etc/ssh/ssh_host_rsa_key.pub` (565 B)<br>`/etc/ssh/sshd_config` (3 KB)<br>`/usr/lib/x86_64-linux-gnu/gio` (150 B)<br>`/usr/lib/x86_64-linux-gnu/gtk-3.0` (2 KB)<br>`/usr/share/glib-2.0` (42 KB)<br>`/var/lib/dumpdates` (0 B)<br>`/var/log/fontconfig.log` (605 B) | none | `Debian-exim` |
| ctdb | Debian | no | none | none | none |
| xrdp | Debian | yes | `/etc/X11/Xwrapper.config` (630 B)<br>`/etc/default/keyboard` (150 B)<br>`/etc/ssl/certs/4b80c212.0` (21 B)<br>`/etc/ssl/certs/ssl-cert-snakeoil.pem` (1 KB)<br>`/etc/ssl/private/ssl-cert-snakeoil.key` (2 KB)<br>`/etc/xrdp` (272 KB)<br>`/var/lib/man-db` (0 B)<br>`/var/lib/xfonts` (183 B)<br>`/var/log/xrdp-sesman.log` (252 B)<br>`/var/log/xrdp.log` (473 B) | none | none |
| tigervnc | Debian |  | `/root/.config` (8 B)<br>`/var/lib/xfonts` (101 B) | `/root/.config` (8 B) | none |
| vagrant | hashicorp |  | `/root/.vagrant.d` (4 KB) | `/root/.vagrant.d` (4 KB) | none |
| virt-manager | Debian |  | `/etc/iscsi` (16 KB)<br>`/etc/libvirt` (87 KB)<br>`/usr/lib/x86_64-linux-gnu/gio` (150 B)<br>`/usr/lib/x86_64-linux-gnu/gtk-3.0` (2 KB)<br>`/usr/share/glib-2.0` (47 KB)<br>`/var/lib/libvirt` (0 B)<br>`/var/lib/machines` (0 B)<br>`/var/lib/portables` (0 B)<br>`/var/lib/sgml-base` (287 B)<br>`/var/lib/swtpm-localca` (0 B)<br>`/var/log/fontconfig.log` (605 B)<br>`/var/log/libvirt` (0 B) | `/etc/libvirt` (0 B)<br>`/var/lib/libvirt` (0 B)<br>`/var/lib/machines` (0 B)<br>`/var/lib/portables` (0 B)<br>`/var/lib/swtpm-localca` (0 B) | `dnsmasq`<br>`polkitd`<br>`tss` |

## System upkeep

| Service | From | Ran | Left after `remove`, not seen by plumeau | Still there after `purge` | Users left |
|---|---|---|---|---|---|
| nut | Debian | no | `/etc/systemd/system/nut-driver@.service.d` (81 B) | `/etc/systemd/system/nut-driver@.service.d` (81 B) | `nut` |
| apcupsd | Debian | yes | `/var/log/apcupsd.events` (190 B) | `/var/log/apcupsd.events` (190 B) | none |
| tuned | Debian | yes | `/var/lib/sgml-base` (287 B)<br>`/var/log/tuned` (3 KB) | `/var/log/tuned` (3 KB) | `polkitd` |
| earlyoom | Debian | yes | none | none | none |
| irqbalance | Debian | no | none | none | none |
| zram-tools | Debian | no | none | none | none |
| at | Debian | yes | `/var/spool/cron/atjobs` (782 B) | none | `Debian-exim` |
| anacron | Debian | yes | `/var/spool/anacron` (0 B) | none | none |
| dkms | Debian |  | none | none | none |
| tlp | Debian | yes | `/etc/chatscripts` (2 KB)<br>`/etc/ppp` (25 KB)<br>`/etc/systemd/system/ModemManager` (9 B)<br>`/var/lib/NetworkManager` (1007 B)<br>`/var/lib/sgml-base` (287 B) | `/etc/systemd/system/ModemManager` (9 B) | `dnsmasq`<br>`polkitd` |
| thermald | Debian | no | `/var/lib/sgml-base` (287 B) | none | `polkitd` |
| schroot | Debian | yes | none | none | none |
| nullmailer | Debian | yes | `/etc/mailname` (7 B)<br>`/etc/nullmailer` (5 B)<br>`/var/spool/nullmailer` (257 B) | `/etc/mailname` (7 B)<br>`/var/spool/nullmailer` (257 B) | none |
| msmtp | Debian |  | none | none | none |
| quota | Debian | yes | none | none | none |
| watchdog | Debian | yes | `/etc/default/watchdog` (245 B) | none | none |
| kdump | Debian | yes | `/etc/default/kdump-tools` (4 KB)<br>`/etc/default/kexec` (227 B)<br>`/etc/initramfs-tools` (2 KB)<br>`/var/crash` (0 B) | `/var/crash` (0 B) | none |
| ipmitool | Debian | no | none | none | none |
| supervisor | Debian | yes | `/etc/supervisor` (1 KB)<br>`/var/log/supervisor` (843 B) | `/var/log/supervisor` (843 B) | none |
| runit | Debian | yes | `/etc/sv` (4 KB)<br>`/usr/share/runit` (42 B) | none | `_runit-log` |
| rng-tools | Debian | no | none | none | none |
| lxcfs | Debian | no | none | none | none |
