# What Homebrew packages leave on Linux

Made with `survey_brew.py report` on 2026-12-23. Findings: `../FINDINGS-homebrew.md`. A `*` marks a place that the test itself names, and may have written.

| Package | Left in the home (observed) | Left in Homebrew's folder | Written in the home by Homebrew's own test | Shared with other apps |
|---|---|---|---|---|
| a2ps | none | `etc/a2ps-site.cfg` (2 KB)<br>`etc/a2ps.cfg` (13 KB)<br>`etc/paperspecs` (1 KB) | none | none |
| a52dec | none | none | none | none |
| aarch64-elf-binutils | `~/a.out` (656 B) | none | none | none |
| aarch64-elf-gcc | none | none | none | none |
| aarch64-elf-gdb | none | none | none | none |
| ab-av1 | none | none | `~/.cache/ab-av1` (512 KB)* | none |
| abcmidi | none | none | none | none |
| abtop | none | none | none | none |
| ack | none | none | none | none |
| acl2 | none | none | none | none |
| acme.sh | none | none | none | none |
| acpica | none | none | none | none |
| act | `~/.config/act` (0 B)<br>`~/.local/state/gh` (36 B) | none | `~/.actrc` (154 B)*<br>`~/.cache/act` (36 B)*<br>`~/.config/act` (0 B)*<br>`~/.local/state/gh` (36 B)* | none |
| actionlint | none | none | none | none |
| actions-up | none | none | `~/.github` (191 B)*<br>`~/.local/state/gh` (36 B) | none |
| activemq | none | none | none | none |
| ada-url | none | none | none | none |
| adb-enhanced | none | none | none | none |
| addlicense | none | none | none | none |
| adns | none | none | none | none |
| adr-tools | none | none | none | none |
| adrs | none | none | `~/.adr-dir` (14 B) | none |
| afflib | none | none | none | none |
| agda | none | none | `~/.config/agda` (177 B)* | none |
| age-plugin-se | none | none | none | none |
| age-plugin-yubikey | none | `etc/default` (530 B) | none | none |
| age | none | none | none | none |
| agent-browser | none | none | none | none |
| agent-deck | `~/.local/share/agent-deck` (250 KB)<br>`~/.local/state/gh` (36 B) | none | `~/.local/share/agent-deck` (216 KB)* | none |
| agent-desktop | none | none | none | none |
| agent-manager | `~/.config/agent-manager` (186 KB) | none | `~/.config/agent-manager` (172 KB)* | none |
| agg | none | none | none | none |
| aha | none | none | none | none |
| ai-cli | none | none | none | none |
| aichat | none | none | none | none |
| aicommit2 | `~/.local/state/aicommit2` (1 KB) | none | `~/.config/aicommit2` (21 B)*<br>`~/.git` (27 KB)<br>`~/.local/state/aicommit2` (1 KB)* | none |
| aicommits | none | none | `~/.git` (27 KB) | none |
| aide | none | none | none | none |
| aider | `~/.aider` (210 B)<br>`~/.aider.chat.history.md` (179 B) | `etc/openssl@3` (51 KB) | `~/.aider` (6 MB) | none |
| air | none | none | none | none |
| aircrack-ng | none | `etc/aircrack-ng` (0 B) | none | none |
| aiven-client | none | none | none | none |
| akamai | `~/.akamai-cli` (75 B) | none | `~/.akamai-cli` (103 B) | none |
| aklomp-base64 | none | none | none | none |
| alass | none | none | none | none |
| alejandra | none | none | none | none |
| alembic | none | none | none | none |
| aliyun-cli | `~/.aliyun` (725 B) | none | `~/.aliyun` (9 KB)* | none |
| all-smi | none | none | none | none |
| allure | none | none | none | none |
| alsa-lib | none | none | none | none |
| amass | none | none | `~/.config/amass` (998 KB)* | none |
| angular-cli | none | none | none | none |
| ansible-builder | none | none | none | none |
| ansible-creator | none | none | none | none |
| ansible-language-server | none | none | none | none |
| ansible-lint | `~/.ansible` (0 B) | none | `~/.ansible` (0 B)*<br>`~/.git` (0 B)* | none |
| ansible | `~/.ansible` (0 B) | none | `~/.ansible` (0 B)* | none |
| ansifilter | none | none | none | none |
| ant | none | none | none | none |
| anycable-go | none | none | none | none |
| anyenv | none | none | `~/.profile` (228 B)* | none |
| anyzig | none | none | none | none |
| aoe | `~/.config/agent-of-empires` (904 KB) | none | `~/.agent-of-empires` (712 B)*<br>`~/.config/agent-of-empires` (925 KB)* | none |
| aom | none | none | none | none |
| apache-arrow | none | `etc/clang` (0 B) | none | none |
| apache-flink | none | none | none | none |
| apache-spark | `~/.beeline` (0 B) | none | none | none |
| apify-cli | none | none | `~/.actor` (155 B)<br>`~/.apify` (167 B)*<br>`~/.gitignore` (27 B) | none |
| apkeep | none | none | none | none |
| apko | none | none | `~/.cache/dev.chainguard.go-apk` (3 MB) | none |
| apktool | none | none | none | none |
| apm | none | none | `~/.apm` (0 B)<br>`~/.apm-local` (0 B) | none |
| apngasm | none | none | none | none |
| appium | `~/.appium` (37 B)<br>`~/.cache/appium` (0 B) | none | `~/.appium` (37 B)<br>`~/.cache/appium` (0 B)* | none |
| apprise | none | none | none | none |
| appstream | none | none | none | none |
| apptainer | `~/.apptainer` (0 B) | `etc/apptainer` (47 KB)<br>`var/apptainer` (0 B) | `~/.apptainer` (0 B) | none |
| appwrite | `~/.appwrite` (54 B) | none | none | none |
| apr-util | none | `etc/ODBCDataSources` (0 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B) | none | none |
| apr | none | none | none | none |
| apt-dater | `~/.config/apt-dater` (6 KB) | none | `~/.config/apt-dater` (6 KB)* | none |
| aptos | none | none | none | none |
| aqtinstall | `~/.local/share/aqt` (0 B)<br>`~/aqtinstall.log` (0 B) | `lib/python3.15/site-packages/cffi/__pycache__` (136 KB)<br>`lib/python3.15/site-packages/pycparser/__pycache__` (256 KB) | `~/.local/share/aqt` (0 B)* | none |
| aqua | none | none | none | none |
| arcane-cli | none | none | none | none |
| archi-steam-farm | none | `etc/asf` (0 B) | `~/.dotnet` (0 B) | none |
| arduino-cli | none | none | `~/.arduino15` (108 B) | none |
| arf | `~/.config/arf` (0 B)<br>`~/.local/share/arf` (0 B)<br>`~/.local/state/arf` (201 KB) | none | `~/.config/arf` (2 KB)* | none |
| argc | none | none | none | none |
| argo | none | none | none | none |
| argocd | none | none | none | none |
| argon2 | none | none | none | none |
| argyll-cms | none | none | none | none |
| aria2 | none | none | none | none |
| arjun | none | none | none | none |
| arkade | none | none | none | none |
| arm-linux-gnueabihf-binutils | `~/a.out` (536 B) | none | none | none |
| arm-none-eabi-binutils | `~/a.out` (536 B) | none | none | none |
| arm-none-eabi-gcc | none | none | none | none |
| arm-none-eabi-gdb | none | none | none | none |
| arp-scan | none | none | none | none |
| arping | none | none | none | none |
| arxiv_latex_cleaner | none | none | none | none |
| asc | none | none | `~/.asc` (1 KB) | none |
| ascii | none | none | none | none |
| asciidoctor | none | none | none | none |
| asciinema | none | none | `~/.local/state/asciinema` (36 B)* | none |
| asciiquarium | none | none | none | none |
| asdf | none | none | none | none |
| asimov | `~/.cache/asimov` (53 B) | none | `~/.cache/asimov` (53 B)* | none |
| ask-cli | none | none | none | none |
| aspell | none | none | none | none |
| assimp | none | none | none | none |
| ast-grep | none | none | none | none |
| astro | `~/.astro` (18 B) | none | `~/.astro` (136 B)* | none |
| astroterm | none | none | none | none |
| astyle | none | none | none | none |
| async-profiler | none | none | none | none |
| asyncapi | none | none | `~/.asyncapi-analytics` (101 B) | none |
| atac | `~/.config/atac` (268 B) | none | `~/.config/atac` (63 B)* | none |
| atari800 | `~/.atari800.cfg` (5 KB) | none | none | `~/.config/pulse` |
| atlantis | none | none | `~/.atlantis` (32 KB) | none |
| atlas | `~/.atlas` (46 B) | none | `~/.atlas` (51 B) | none |
| atmos | `~/.local/state/gh` (36 B) | none | `~/.cache/atmos` (140 B)* | none |
| atomgit-cli | none | none | `~/.config/ag-cli` (45 B)* | none |
| atomicparsley | none | none | none | none |
| atop | none | none | none | none |
| atuin-server | none | `etc/atuin-server` (1 KB) | none | none |
| atuin | `~/.atuin` (1 MB) | none | `~/.atuin` (490 KB) | none |
| aube | none | none | `~/.cache/aube` (3 MB)* | none |
| augeas | `~/.augeas` (0 B) | none | none | none |
| auth0 | none | none | none | none |
| auto-editor | none | none | none | none |
| autobrr | `~/autobrr.db` (384 KB)<br>`~/config.toml` (7 KB) | `var/autobrr` (391 KB) | none | none |
| autoconf | `~/autoscan.log` (0 B)<br>`~/configure.scan` (398 B) | none | none | none |
| autocorrect | none | none | none | none |
| autogen | none | none | none | none |
| autojump | none | none | `~/.local/share/autojump` (26 B)* | none |
| automake | none | none | `~/.deps` (70 B) | none |
| autopep8 | none | none | none | none |
| autossh | none | none | none | none |
| avrdude | none | `etc/avrdude.conf` (886 KB) | none | none |
| avro-c | none | none | none | none |
| avro-cpp | none | none | none | none |
| avro-tools | none | none | none | none |
| awk | none | none | none | none |
| aws-amplify | `~/.amplify` (61 MB)<br>`~/.config/configstore` (55 B) | none | `~/.amplify` (61 MB)<br>`~/.config/configstore` (55 B) | none |
| aws-cdk | none | none | none | none |
| aws-console | none | none | none | none |
| aws-elasticbeanstalk | none | none | `~/.elasticbeanstalk` (0 B) | none |
| aws-google-auth | `~/.aws` (0 B) | none | `~/.aws` (0 B) | none |
| aws-iam-authenticator | none | none | none | none |
| aws-lc | none | none | none | none |
| aws-nuke | none | none | none | none |
| aws-sam-cli | none | none | `~/.aws-sam` (94 B) | none |
| aws-shell | none | `lib/python3.15/site-packages/certifi/__pycache__` (3 KB) | none | none |
| aws-sso-cli | none | none | none | none |
| aws-sso-util | none | none | none | none |
| aws-vault | none | none | `~/.aws` (0 B) | none |
| awscli-local | none | `lib/python3.15/site-packages/certifi/__pycache__` (3 KB) | `~/.aws` (20 KB) | none |
| awscli | `~/.lesshst` (20 B) | none | none | none |
| awscli@1 | none | `lib/python3.15/site-packages/certifi/__pycache__` (3 KB) | none | none |
| awscurl | none | none | none | none |
| awslogs | none | `lib/python3.15/site-packages/certifi/__pycache__` (3 KB) | none | none |
| awsume | `~/%TEMP%temp.txt` (0 B)<br>`~/.awsume` (959 B) | `lib/python3.15/site-packages/certifi/__pycache__` (3 KB) | `~/.awsume` (0 B)<br>`~/.config/awsume` (49 B)* | none |
| axel | none | none | none | none |
| azcopy | `~/.azcopy` (403 B) | none | `~/.azcopy` (467 B) | none |
| azion | `~/.azion` (527 B) | none | `~/.azion` (527 B)* | none |
| azqr | none | none | none | none |
| aztfexport | `~/.aztfexport` (83 B) | none | `~/.aztfexport` (83 B) | none |
| azure-dev | `~/.azd` (138 B) | none | none | none |
| azurite | `~/AzuriteConfig` (53 B)<br>`~/__azurite_db_blob__.json` (4 KB)<br>`~/__azurite_db_blob_extent__.json` (1 KB)<br>`~/__azurite_db_queue__.json` (3 KB)<br>`~/__azurite_db_queue_extent__.json` (1 KB)<br>`~/__azurite_db_table__.json` (2 KB)<br>`~/__blobstorage__` (0 B)<br>`~/__queuestorage__` (0 B) | none | none | none |
| b2-tools | none | none | `~/.config/b2` (24 KB)* | none |
| b3sum | none | none | none | none |
| b4 | none | none | `~/.local/share/b4` (0 B)* | none |
| b4n | `~/.config/b4n` (0 B)<br>`~/.local/share/b4n` (218 B) | none | `~/.config/b4n` (0 B)*<br>`~/.local/share/b4n` (240 B)* | none |
| babel | none | none | none | none |
| backlog-md | none | none | `~/.git` (27 KB) | none |
| bacon | none | none | `~/.rustup` (585 MB) | none |
| baidupcs-go | `~/.config/BaiduPCS-Go` (771 B) | none | `~/.config/BaiduPCS-Go` (804 B)* | none |
| balena-cli | `~/.balena` (131 KB)<br>`~/.config/configstore` (55 B) | none | `~/.balena` (42 B)*<br>`~/.config/configstore` (55 B) | none |
| ballerina | `~/.ballerina` (0 B) | none | none | none |
| baml | `~/.baml` (108 KB) | none | `~/.baml` (2 KB) | none |
| bandcamp-dl | `~/.config/bandcamp-dl.json` (361 B) | none | `~/.config/bandcamp-dl.json` (394 B) | none |
| bandit | none | none | `~/.cache/python-entrypoints` (8 KB) | none |
| bandwhich | none | none | none | none |
| bao | none | none | none | none |
| baresip | `~/.baresip` (9 KB) | none | `~/.baresip` (9 KB)* | none |
| base64 | none | none | none | none |
| basedpyright | none | none | none | none |
| basex | `~/basex` (4 KB) | none | none | `~/.java` |
| bash-language-server | none | none | none | none |
| bash | none | none | none | none |
| basis_universal | none | none | none | none |
| bastet | none | `var/games` (0 B) | `~/.bastetrc` (165 B)<br>`~/.bastetscores` (981 B) | none |
| bat-extras | `~/.lesshst` (20 B) | none | none | none |
| bat | `~/.lesshst` (20 B) | none | none | none |
| bats-core | none | none | none | none |
| bazel-diff | none | none | none | none |
| bazel | none | none | none | none |
| bazel@8 | none | none | none | none |
| bazelisk | none | none | `~/.cache/bazelisk` (118 MB)* | none |
| bbrew | none | none | `~/.cache/bbrew` (0 B)* | none |
| bc | none | none | none | none |
| bcftools | none | none | none | none |
| bchunk | none | none | none | none |
| bcrypt | none | none | none | none |
| beads | `~/.beads` (65 B)<br>`~/.config/bd` (111 B) | `etc/dolt` (0 B) | `~/.beads` (2 MB)*<br>`~/.beads.gate.lock` (0 B)<br>`~/.claude` (218 B)<br>`~/.config/bd` (111 B)*<br>`~/.dolt` (2 B)<br>`~/.git` (27 KB)* | none |
| beads_viewer | none | none | none | none |
| bear | none | none | none | none |
| beautysh | none | none | none | none |
| bedtools | none | none | none | none |
| bend | none | `etc/clang` (0 B) | `~/.bun` (467 KB) | none |
| benthos | none | none | none | none |
| bento4 | none | none | none | none |
| berglas | none | none | none | none |
| berkeley-db | `~/log.0000000001` (10 MB) | none | none | none |
| berkeley-db@5 | `~/log.0000000001` (10 MB) | none | none | none |
| beszel-agent | none | `var/lib/beszel-agent` (0 B) | `~/.config/beszel` (0 B)* | none |
| bettercap | none | none | none | none |
| betterleaks | none | none | none | none |
| bfg | none | none | none | none |
| bfs | `~/.lesshst` (20 B) | none | none | none |
| bgpq4 | none | none | none | none |
| biber | none | none | none | none |
| binaryen | none | none | none | none |
| bind | none | `etc/bind` (401 B)<br>`var/log/named` (15 KB)<br>`var/named` (785 B)<br>`var/run/named` (106 B) | none | none |
| bindgen | none | `etc/clang` (0 B) | none | none |
| binutils | `~/a.out` (544 B) | none | none | none |
| binwalk | none | none | none | none |
| biome | none | none | `~/.cache/biome` (0 B)* | none |
| bison | none | none | none | none |
| bitbucket-cli | none | none | none | none |
| bitcoin | `~/.bitcoin` (16 MB) | none | none | none |
| bitrise | `~/.bitrise` (0 B) | none | `~/.bitrise` (220 MB)<br>`~/.config/bitrise` (21 B)*<br>`~/.config/go` (16 KB)* | none |
| bittensor | none | `lib/python3.15/site-packages/cffi/__pycache__` (136 KB)<br>`lib/python3.15/site-packages/pycparser/__pycache__` (256 KB) | `~/.bittensor` (530 KB) | none |
| bitwarden-cli | `~/.config/Bitwarden CLI` (8 KB) | none | `~/.config/Bitwarden CLI` (96 B) | none |
| bitwuzla | none | none | none | none |
| bkcrack | none | none | none | none |
| bkmr | none | none | `~/.config/bkmr` (0 B)* | none |
| bkt | none | none | none | none |
| black | none | none | `~/.cache/black` (20 KB)* | none |
| blast | none | none | none | none |
| bloaty | none | none | none | none |
| block-goose-cli | `~/.local/share/goose` (7 MB)<br>`~/.local/state/goose` (198 B) | none | `~/.local/state/goose` (410 B)* | none |
| bmake | none | none | none | none |
| bmon | none | `etc/libnl` (3 KB) | none | none |
| bob | `~/.config/bob` (1 KB) | none | `~/.local/share/bob` (33 MB)*<br>`~/.local/share/nvim-bin` (0 B)* | none |
| bochs | none | none | none | none |
| bombardier | none | none | none | none |
| bookokrat | `~/.config/bookokrat` (3 KB)<br>`~/.local/share/bookokrat` (0 B)<br>`~/.local/state/bookokrat` (2 KB) | none | `~/.cache/bookokrat` (0 B)*<br>`~/.config/bookokrat` (3 KB)*<br>`~/.local/share/bookokrat` (0 B)*<br>`~/.local/state/bookokrat` (1 KB)* | none |
| boost-build | none | none | none | none |
| bore-cli | none | none | none | none |
| borgbackup | none | none | `~/.cache/borg` (45 KB)*<br>`~/.config/borg` (81 B)* | none |
| borgmatic | none | none | `~/.local/state/borgmatic` (0 B)* | none |
| boring | none | none | `~/.config/boring` (86 B)* | none |
| bosh-cli | `~/.bosh` (0 B) | none | `~/.bosh` (0 B) | none |
| botan | none | none | none | none |
| bottom | `~/.config/bottom` (16 KB) | none | none | none |
| bowtie2 | none | none | none | none |
| boxes | none | none | none | none |
| bpython | none | none | none | none |
| bpytop | `~/.config/bpytop` (1 KB) | none | `~/.config/bpytop` (2 KB)* | none |
| bqlog | none | none | none | none |
| breezy | none | none | `~/.cache/breezy` (5 KB)*<br>`~/.config/breezy` (50 B)* | none |
| brew-gem | none | none | none | none |
| brogue | none | `var/brogue` (168 B) | none | none |
| broot | `~/.config/broot` (195 B)<br>`~/.local/share/broot` (595 B) | none | none | none |
| brotli | none | none | none | none |
| brpc | none | none | none | none |
| bruno-cli | none | none | none | none |
| bsdiff | none | none | none | none |
| btop | `~/.config/btop` (0 B) | none | `~/.config/btop` (65 B)*<br>`~/.local/state/btop.log` (966 B)* | none |
| bubblewrap | none | none | none | none |
| buf | none | none | `~/.cache/buf` (0 B)* | none |
| buildifier | none | none | none | none |
| buildkit | none | none | none | none |
| buildkitd | none | none | none | none |
| buildkite | none | none | `~/.bk.yaml` (37 B) | none |
| buildozer | none | none | none | none |
| buku | `~/.local/share/buku` (12 KB) | none | `~/.local/share/buku` (12 KB)* | none |
| bulk_extractor | none | none | none | none |
| bump-my-version | none | none | none | none |
| bun | none | none | `~/.bun` (48 MB)<br>`~/.gitignore` (388 B) | none |
| bundletool | none | none | none | none |
| butane | none | none | none | none |
| bwa | none | none | none | none |
| byacc | none | none | none | none |
| byobu | `~/.claude` (3 B)<br>`~/.config/byobu` (8 KB) | `lib/python3.15/site-packages/__pycache__` (50 KB) | `~/.config/byobu` (8 B)* | none |
| bzip2 | none | none | none | none |
| bzip3 | none | none | none | none |
| c-ares | none | none | none | none |
| c2048 | none | none | none | none |
| c2patool | none | none | none | none |
| c7n | none | `lib/python3.15/site-packages/certifi/__pycache__` (3 KB) | none | none |
| cabal-install | none | none | none | none |
| cabextract | none | none | none | none |
| cadaver | none | none | none | none |
| caddy | none | none | `~/.config/caddy` (311 B)*<br>`~/.local/share/caddy` (142 B)* | none |
| cadical | none | none | none | none |
| cairo | none | `etc/ca-certificates` (169 KB)<br>`etc/dbus-1` (2 KB)<br>`etc/fonts` (76 KB)<br>`etc/openssl@4` (51 KB)<br>`lib/gio` (0 B)<br>`libexec` (0 B)<br>`var/cache` (22 KB)<br>`var/lib` (33 B)<br>`var/run` (0 B) | none | none |
| calc | `~/.lesshst` (20 B) | none | none | none |
| calcurse | `~/.config/calcurse` (1 KB)<br>`~/.local/share/calcurse` (0 B) | none | none | none |
| calicoctl | none | none | none | none |
| calm-cli | none | none | none | none |
| capnp | none | none | none | none |
| capstone | none | none | none | none |
| carapace | none | none | none | none |
| cargo-about | none | none | `~/.rustup` (585 MB) | none |
| cargo-audit | none | none | none | none |
| cargo-auditable | none | none | `~/.rustup` (585 MB) | none |
| cargo-binstall | none | none | `~/.local/state/gh` (36 B) | none |
| cargo-bundle | none | none | `~/.rustup` (585 MB) | none |
| cargo-c | none | none | none | none |
| cargo-deny | none | none | `~/.rustup` (585 MB) | none |
| cargo-dist | none | none | `~/.rustup` (585 MB) | none |
| cargo-edit | none | none | `~/.rustup` (585 MB) | none |
| cargo-expand | none | none | `~/.rustup` (599 MB) | none |
| cargo-fuzz | none | none | `~/.rustup` (585 MB) | none |
| cargo-geiger | none | none | `~/.rustup` (1 GB) | none |
| cargo-generate | none | none | none | none |
| cargo-hack | none | none | `~/.rustup` (585 MB) | none |
| cargo-insta | none | none | `~/.rustup` (1 GB) | none |
| cargo-llvm-cov | none | none | `~/.rustup` (585 MB) | none |
| cargo-mutants | none | none | `~/.rustup` (599 MB) | none |
| cargo-nextest | `~/.lesshst` (20 B) | none | `~/.rustup` (585 MB) | none |
| cargo-outdated | none | none | `~/.rustup` (585 MB) | none |
| cargo-shear | none | none | `~/.rustup` (585 MB) | none |
| cargo-sort | none | none | `~/.rustup` (585 MB) | none |
| cargo-sweep | none | none | `~/.rustup` (585 MB) | none |
| cargo-udeps | none | none | `~/.rustup` (585 MB) | none |
| cargo-update | none | none | `~/.rustup` (585 MB) | none |
| cargo-zigbuild | none | `etc/clang` (0 B) | `~/.cache/cargo-zigbuild` (2 KB)*<br>`~/.rustup` (729 MB) | none |
| cask | none | none | `~/.cask` (5 MB)* | `~/.emacs.d` |
| cassandra | `~/.cassandra` (0 B) | `etc/cassandra` (311 KB)<br>`etc/openssl@3` (51 KB)<br>`var/lib/cassandra` (0 B)<br>`var/log/cassandra` (0 B) | `~/.cassandra` (0 B) | none |
| cava | `~/.config/cava` (43 KB) | `etc/security` (514 B) | none | none |
| cbindgen | none | none | none | none |
| cbmc | none | none | none | none |
| cbonsai | none | none | none | none |
| cc-connect | `~/.cc-connect` (751 B) | `etc/cc-connect` (140 KB)<br>`var/cc-connect` (0 B)<br>`var/log/cc-connect.log` (410 B) | `~/.config.toml.lock` (4 B) | none |
| cc-switch-cli | `~/.cc-switch` (898 KB) | none | none | none |
| cc65 | none | none | none | none |
| ccache | none | none | `~/.cache/ccache` (3 KB)* | none |
| ccmux | `~/.config/ccmux` (445 B) | none | none | none |
| ccusage | none | none | none | none |
| cdk | none | none | none | none |
| cdk8s | `~/.cdk8s-cli.version` (9 B) | none | none | none |
| cdncheck | `~/.config/cdncheck` (2 KB) | none | `~/.config/cdncheck` (2 KB)* | none |
| cdo | none | none | none | none |
| cdrdao | none | none | none | none |
| cdrtools | none | none | none | none |
| cdxgen | `~/bom.json` (33 KB)<br>`~/bom.spdx.json` (82 KB) | `lib/python3.15/site-packages/pip/__pycache__` (2 KB)<br>`lib/python3.15/site-packages/pip/_internal/__pycache__` (26 KB)<br>`lib/python3.15/site-packages/pip/_internal/cli/__pycache__` (90 KB)<br>`lib/python3.15/site-packages/pip/_internal/commands/__pycache__` (5 KB)<br>`lib/python3.15/site-packages/pip/_internal/exceptions/__pycache__` (69 KB)<br>`lib/python3.15/site-packages/pip/_internal/locations/__pycache__` (33 KB)<br>`lib/python3.15/site-packages/pip/_internal/models/__pycache__` (19 KB)<br>`lib/python3.15/site-packages/pip/_internal/utils/__pycache__` (96 KB)<br>`lib/python3.15/site-packages/pip/_vendor/__pycache__` (5 KB)<br>`lib/python3.15/site-packages/pip/_vendor/packaging/__pycache__` (305 KB)<br>`lib/python3.15/site-packages/pip/_vendor/platformdirs/__pycache__` (149 KB)<br>`lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/__pycache__` (24 KB)<br>`lib/python3.15/site-packages/pip/_vendor/pyproject_hooks/_in_process/__pycache__` (1 KB)<br>`lib/python3.15/site-packages/pip/_vendor/rich/__pycache__` (338 KB)<br>`lib/python3.15/site-packages/pip/_vendor/rich/_unicode_data/__pycache__` (4 KB) | none | none |
| certbot | none | none | none | none |
| certigo | none | none | none | none |
| certstrap | none | none | none | none |
| cf-terraforming | none | none | none | none |
| cf | none | none | none | none |
| cf2tf | none | none | none | none |
| cffi | none | none | none | none |
| cfitsio | none | none | none | none |
| cfn-lint | none | none | none | none |
| cfr-decompiler | none | none | none | none |
| cfssl | none | none | none | none |
| cgal | `~/CMakeLists.txt` (236 B)<br>`~/CMakeLists.txt.bak` (753 B) | none | none | none |
| chafa | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | none | none |
| chainloop-cli | none | none | `~/.config/chainloop` (181 B)* | none |
| chainsaw | none | none | none | none |
| chamber | none | none | none | none |
| changie | none | none | `~/.changes` (304 B)<br>`~/.changie.yaml` (586 B) | none |
| chardet | none | none | none | none |
| chart-releaser | none | none | none | none |
| chart-testing | none | `etc/ct` (2 KB) | none | none |
| chawan | none | none | none | none |
| cheat | none | none | none | none |
| check-jsonschema | none | none | none | none |
| check | none | none | none | none |
| checkbashisms | none | none | none | none |
| checkdmarc | none | none | none | none |
| checkmake | none | none | none | none |
| checkov | none | none | `~/.cache/checkov` (47 B)* | none |
| checksec | none | none | none | none |
| checkstyle | none | none | none | none |
| chezmoi | none | none | `~/.local/share/chezmoi` (27 KB)* | none |
| chezscheme | `~/.chezscheme_history` (0 B) | none | none | none |
| chibi-scheme | none | none | none | none |
| chicken | none | none | none | none |
| chisel-tunnel | none | none | none | none |
| chkrootkit | none | none | none | none |
| choose-rust | none | none | none | none |
| chroma | none | none | none | none |
| chromaprint | none | none | none | none |
| chrome-devtools-mcp | `~/.cache/chrome-devtools-mcp` (20 B)<br>`~/.local/share/chrome-devtools-mcp` (0 B)<br>`~/.npm` (589 B) | none | `~/.cache/chrome-devtools-mcp` (20 B)* | none |
| chrony | none | `var/lib/chrony` (0 B) | none | none |
| chruby | none | none | none | none |
| chsrc | none | none | none | none |
| cilium-cli | none | none | none | none |
| circleci | `~/.config/circleci` (48 B) | none | `~/.circleci.yml` (14 B)*<br>`~/.config/circleci` (48 B)* | none |
| circumflex | none | none | `~/.config/circumflex` (181 B)* | none |
| ckan | `~/.local/share/CKAN` (105 B) | none | none | none |
| clamav | none | `etc/clamav` (39 KB)<br>`var/lib/clamav` (0 B) | none | none |
| clang-format | none | none | `~/.git` (27 KB)* | none |
| clang-format@11 | none | none | none | none |
| clarinet | none | none | none | none |
| claude-cmd | none | none | none | none |
| claude-code-router | `~/.claude-code-router` (15 MB) | none | `~/.claude-code-router` (15 MB)* | none |
| claude-code-templates | none | none | `~/.cache/claude-code-templates` (280 KB)*<br>`~/.claude` (3 KB)* | none |
| claude-squad | none | none | none | none |
| cli53 | none | none | none | none |
| cline | `~/.cline` (242 KB)<br>`~/.npm` (3 MB) | none | `~/.cline` (271 KB) | none |
| clinfo | none | `etc/clang` (0 B) | none | `~/.cache/pocl` |
| clingo | none | none | none | none |
| clipboard | `~/.local/state/clipboard` (0 B) | none | `~/.local/state/clipboard` (0 B)* | none |
| cliproxyapi | `~/.cli-proxy-api` (32 KB) | `etc/cliproxyapi.conf` (97 KB)<br>`etc/static` (4 MB) | none | none |
| cljfmt | none | none | none | none |
| cloc | none | none | none | none |
| clojure-lsp | none | none | none | none |
| clojure | `~/.clojure` (185 B)<br>`~/.m2` (0 B) | none | `~/.config/clojure` (185 B)* | none |
| closure-compiler | none | none | none | none |
| cloud-nuke | none | none | none | none |
| cloud-provider-kind | none | none | none | none |
| cloud-sql-proxy | none | none | none | none |
| cloudflare-cli | `~/.config/cloudflare` (187 B) | none | `~/.config/cloudflare` (236 B)* | none |
| cloudflare-cli4 | none | none | `~/.cloudflare` (134 B)* | none |
| cloudflare-speed-cli | none | none | none | none |
| cloudflared | none | none | none | none |
| cloudformation-cli | `~/rpdk.log` (278 B) | none | `~/.config/go` (32 KB)*<br>`~/.gitignore` (117 B)<br>`~/.rpdk-config` (666 B)* | none |
| cloudformation-guard | none | none | none | none |
| cloudfoundry-cli | `~/.cf` (848 B) | none | `~/.cf` (848 B) | none |
| cloudquery | none | none | `~/.local/share/cloudquery` (0 B)* | none |
| clusterctl | none | none | none | none |
| cmake | none | none | none | none |
| cmark-gfm | none | none | none | none |
| cmark | none | none | none | none |
| cmatrix | none | none | none | none |
| cmctl | none | none | none | none |
| cmigemo | none | none | none | none |
| cocoapods | none | none | none | none |
| cocogitto | none | none | `~/.git` (27 KB) | none |
| codanna | none | none | `~/.codanna` (14 KB)*<br>`~/.codannaignore` (965 B)<br>`~/.fastembed_cache` (0 B) | none |
| code-cli | `~/.vscode-oss` (0 B) | none | `~/.vscode-oss` (0 B) | none |
| code-server | none | `etc/openssl@3` (51 KB) | none | none |
| code2prompt | none | none | none | none |
| codebook-lsp | none | none | none | none |
| codeburn | `~/.cache/codeburn` (2 MB) | none | `~/.cache/codeburn` (782 B)* | none |
| codec2 | none | none | none | none |
| coder | none | none | `~/.config/coderv2` (0 B) | none |
| codespell | none | none | none | none |
| codex-acp | `~/.codex` (1023 KB) | none | `~/.codex` (1023 KB) | none |
| cog | none | none | `~/.config/cog` (90 B)*<br>`~/.dockerignore` (366 B) | none |
| colima | `~/.config/colima` (8 KB) | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | `~/.config/colima` (0 B)* | none |
| collectd | none | `var/db` (0 B)<br>`var/lib/collectd` (0 B) | none | none |
| colordiff | `~/.lesshst` (20 B) | `etc/colordiffrc` (978 B) | none | none |
| commitizen | none | none | `~/.git` (27 KB)* | none |
| commitlint | none | none | none | none |
| composer | `~/.config/composer` (13 B)<br>`~/.local/share/composer` (13 B) | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/php` (166 KB)<br>`etc/pool.conf` (219 B)<br>`lib/php` (0 B)<br>`share/pear` (2 MB)<br>`var/db` (0 B)<br>`var/log/php-fpm.log` (0 B) | `~/.config/composer` (13 B)*<br>`~/.local/share/composer` (13 B)* | none |
| comrak | `~/.config/comrak` (0 B) | none | `~/.config/comrak` (0 B)* | none |
| conan | `~/.conan2` (44 KB) | none | `~/.conan2` (413 KB) | none |
| concord | `~/.config/concord` (0 B)<br>`~/.local/state/concord` (1 KB) | `etc/security` (514 B) | none | none |
| conduit | none | none | none | none |
| confluence-markdown-exporter | `~/.config/confluence-markdown-exporter` (0 B) | none | none | none |
| conftest | none | none | none | none |
| connect | none | none | none | none |
| consul-template | none | none | none | none |
| container-structure-test | none | none | none | none |
| containerd | none | none | none | none |
| contentful-cli | none | none | none | none |
| context7-mcp | none | none | none | none |
| convmv | none | none | none | none |
| cookcli | none | none | none | none |
| cookiecutter | none | none | `~/.cookiecutter_replay` (1 KB) | none |
| copa | none | none | none | none |
| copier | none | none | `~/.cache/copier` (96 KB)* | none |
| copilot | none | none | none | none |
| copyparty | `~/.config/copyparty` (27 KB) | none | `~/.config/copyparty` (27 KB)* | none |
| coredns | none | none | none | none |
| corepack | none | none | `~/.cache/node` (160 B)* | none |
| coreutils | none | none | none | none |
| corkscrew | none | none | none | none |
| cosign | none | none | none | none |
| coturn | none | `var/db` (68 KB) | none | none |
| couchdb | `~/.erlang.cookie` (20 B) | `var/couchdb` (0 B) | `~/.erlang.cookie` (20 B) | none |
| coursier | none | none | none | none |
| cowsay | none | none | none | none |
| cpanminus | `~/.cpanm` (1 KB) | none | `~/.cpanm` (6 MB) | none |
| cpdf | none | none | none | none |
| cpio | none | none | none | none |
| cpp-peglib | none | none | none | none |
| cppcheck | none | none | none | none |
| cppunit | none | none | none | none |
| cpufetch | none | none | none | none |
| cpuid | none | none | none | none |
| cpulimit | none | none | none | none |
| crane | none | none | none | none |
| cri-tools | none | none | none | none |
| crit | none | none | none | none |
| croc | `~/.config/croc` (0 B) | none | `~/.config/croc` (47 B)* | none |
| cronboard | `~/.config/cronboard` (27 B) | none | `~/.config/cronboard` (27 B)* | none |
| crossplane | none | none | `~/.cache/goimports` (0 B) | none |
| crowdin | none | none | none | none |
| cruft | none | none | none | none |
| crun | none | none | none | none |
| crunch | none | none | none | none |
| cryptominisat | none | none | none | none |
| crystal | none | `etc/clang` (0 B) | `~/.cache/crystal` (7 MB)* | none |
| cscope | none | none | none | none |
| cspell | none | none | none | none |
| csvkit | none | none | none | none |
| csvlens | none | none | none | none |
| csvq | `~/.csvq_history` (0 B) | none | none | none |
| csvtk | none | none | none | none |
| ctags | none | none | none | none |
| ctlptl | none | none | `~/.tilt-dev` (0 B) | none |
| ctop | none | none | none | none |
| ctx7 | `~/.local/state/context7` (132 B) | none | none | none |
| cubejs-cli | none | none | `~/.cubecloud` (105 B)* | none |
| cue | none | none | none | none |
| cuetools | none | none | none | none |
| cups | none | none | none | none |
| curl-impersonate | none | none | none | none |
| curl | none | none | none | none |
| curlie | none | none | none | none |
| cve-bin-tool | `~/.cache/cve-bin-tool` (1 MB) | none | none | none |
| cvs | none | `etc/security` (0 B) | none | none |
| cx | none | none | none | none |
| cyclonedx-cli | none | none | none | none |
| cyclonedx-python | none | none | none | none |
| cycode | `~/.cycode` (65 B) | none | `~/.cycode` (65 B) | none |
| cymbal | none | none | `~/.cache/cymbal` (88 KB)*<br>`~/.git` (27 KB)* | none |
| cyme | none | none | none | none |
| cypher-shell | none | none | none | none |
| cyrus-sasl | none | none | none | none |
| cython | none | none | none | none |
| czkawka | `~/.config/czkawka` (0 B)<br>`~/.config/krokiet` (59 KB) | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (3 KB)<br>`share/icons/hicolor` (616 B)<br>`share/mime` (3 MB) | `~/.cache/czkawka` (4 KB)*<br>`~/.config/czkawka` (0 B)* | `~/.config/glib-2.0`<br>`~/.config/gtk-4.0` |
| czmq | none | none | none | none |
| d2 | none | none | none | none |
| dagger | none | none | `~/.local/state/dagger` (25 B)* | none |
| dagu | `~/.config/dagu` (15 KB)<br>`~/.local/share/dagu` (4 KB) | none | `~/.config/dagu` (15 KB)*<br>`~/.local/share/dagu` (27 KB)* | none |
| dalfox | `~/.config/dalfox` (6 KB) | none | `~/.config/dalfox` (6 KB)* | none |
| dart-sass | none | none | none | none |
| dart-sdk | `~/.dart-tool` (2 KB) | none | `~/.dart-tool` (1 KB)<br>`~/.local/state/Dart` (211 B)*<br>`~/.pub-cache` (34 MB) | none |
| dartaotruntime | none | none | `~/.dart-tool` (1 KB)<br>`~/.local/state/Dart` (210 B)*<br>`~/.pub-cache` (34 MB) | none |
| dasel | none | none | none | none |
| dash-shell | none | none | none | none |
| dasm | `~/a.out` (0 B) | none | none | none |
| datadog-static-analyzer | none | none | none | none |
| datafusion | none | none | none | none |
| datalad | none | none | `~/.cache/datalad` (0 B)* | none |
| datasette | none | none | none | none |
| dateutils | none | none | none | none |
| dav1d | none | none | none | none |
| davmail | `~/.config/davmail` (2 KB) | none | none | none |
| dblab | none | none | none | none |
| dbmate | none | none | `~/.env` (33 B)* | none |
| dbml-cli | `~/.cache/snowflake` (0 B) | none | `~/.cache/snowflake` (0 B)* | none |
| dbus-glib | none | none | none | none |
| dbus | none | `etc/dbus-1` (2 KB)<br>`libexec` (0 B)<br>`var/lib` (33 B)<br>`var/run` (0 B) | none | none |
| dbx-cli | none | none | none | none |
| dbxcli | none | none | none | none |
| dcm2niix | none | none | none | none |
| dcmtk | none | none | none | none |
| dcraw | none | none | none | none |
| ddgr | none | none | none | none |
| ddns-go | none | none | none | none |
| ddrescue | none | none | none | none |
| deck | none | none | none | none |
| deepline | none | none | none | none |
| defuddle | none | none | none | none |
| deja-gnu | `~/testrun.log` (573 B)<br>`~/testrun.sum` (185 B) | `etc/openssl@3` (51 KB) | none | none |
| deja-vu | none | none | `~/.cache/deja` (5 KB)* | none |
| deja | none | none | `~/.local/share/deja` (129 KB)* | none |
| dekit | none | none | none | none |
| delve | `~/.config/dlv` (3 KB)<br>`~/.config/go` (16 KB) | none | `~/.config/dlv` (3 KB)*<br>`~/.config/go` (16 KB)* | none |
| deno | none | none | `~/.cache/deno` (6 MB)* | none |
| dep-scan | `~/.local/share/vdb` (174 MB) | none | `~/.cache/vdb` (0 B)*<br>`~/.local/share/vdb` (0 B)* | none |
| dependabot | none | none | `~/.sigstore` (19 KB) | none |
| dependency-check | none | `etc/dependencycheck` (7 KB)<br>`var/dependencycheck` (0 B) | none | none |
| depot | `~/.config/depot` (213 B) | none | `~/.config/depot` (0 B)* | none |
| designcraft-cli | none | none | none | none |
| desktop-file-utils | none | none | none | none |
| detect-secrets | none | none | none | none |
| detekt | none | none | none | none |
| devcontainer | none | none | `~/.devcontainer.json` (107 B)* | none |
| devspace | none | none | none | none |
| dex2jar | none | none | none | none |
| dezoomify-cli | none | none | none | none |
| dfc | none | none | none | none |
| dfu-programmer | none | none | none | none |
| dfu-util | none | none | none | none |
| dhcpdump | none | none | none | none |
| dialog | none | none | none | none |
| diamond | none | none | none | none |
| diff-pdf | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| diff-so-fancy | none | none | none | none |
| diffle | none | none | `~/.git` (27 KB)<br>`~/.local/state/gh` (36 B) | none |
| diffnav | none | none | `~/.git` (27 KB)* | none |
| diffoci | none | none | `~/.cache/diffoci` (16 KB)* | none |
| diffoscope | none | none | none | none |
| difftastic | none | none | none | none |
| diffutils | none | none | none | none |
| dillo | `~/.dillo` (13 B) | `etc/clang` (0 B) | `~/.dillo` (13 B)* | `~/.fltk` |
| direnv | none | none | `~/.envrc` (18 B)*<br>`~/.local/share/direnv` (48 B)* | none |
| direwolf | none | none | none | none |
| diskwatch | none | none | none | none |
| distrobox | none | none | none | `~/.local/bin` |
| dita-ot | none | none | none | none |
| dive | none | none | none | none |
| djlint | none | none | none | none |
| djvulibre | none | none | none | none |
| dmg2img | none | none | none | none |
| dnote | `~/.config/dnote` (76 B)<br>`~/.local/share/dnote` (80 KB) | none | none | none |
| dnscontrol | none | none | none | none |
| dnscrypt-proxy | none | `etc/dnscrypt-proxy.toml` (39 KB)<br>`etc/public-resolvers.md` (301 KB)<br>`etc/public-resolvers.md.minisig2` (10 KB)<br>`etc/relays.md` (45 KB)<br>`etc/relays.md.minisig2` (10 KB) | none | none |
| dnsgen | none | none | `~/.cache/python-tldextract` (162 KB) | none |
| dnsglobe | none | none | none | none |
| dnsmasq | none | `etc/dnsmasq.conf` (27 KB)<br>`etc/dnsmasq.d` (0 B)<br>`var/lib/misc` (0 B)<br>`var/run/dnsmasq` (0 B) | none | none |
| dnsperf | `~/20261223-0502.output` (158 B) | none | none | none |
| dnstwist | none | none | none | none |
| dnsx | `~/.config/dnsx` (3 KB) | none | `~/.config/dnsx` (3 KB)* | none |
| docbook-xsl | none | `etc/xml` (4 KB) | none | none |
| docker-agent | `~/.config/cagent` (36 B) | none | `~/.cache/cagent` (0 B)<br>`~/.config/cagent` (36 B) | none |
| docker-buildx | none | none | `~/.docker` (62 B)* | none |
| docker-compose | none | none | none | none |
| docker-credential-helper-ecr | `~/.ecr` (0 B) | none | `~/.ecr` (0 B) | none |
| docker-credential-helper | none | none | none | none |
| docker-engine | none | none | none | none |
| docker-language-server | none | none | none | none |
| docker-machine | none | none | none | none |
| docker-squash | none | none | none | none |
| docker | none | none | none | none |
| dockerfile-language-server | none | none | none | none |
| dockerfmt | none | none | none | none |
| dockerize | none | none | none | none |
| docmd | none | none | none | none |
| doctl | none | none | none | none |
| docutils | none | none | none | none |
| doggo | none | none | none | none |
| dolphie | none | none | none | none |
| dolt | `~/.dolt` (237 B) | `etc/dolt` (0 B)<br>`var/dolt` (776 B) | `~/.dolt` (313 B)* | none |
| doltlite | none | none | none | none |
| domain-check | none | none | none | none |
| doppler | `~/.doppler` (58 B) | none | `~/.doppler` (58 B)* | none |
| dos2unix | none | none | none | none |
| dosbox-x | `~/.config/dosbox-x` (120 KB) | `etc/security` (514 B) | none | none |
| dotdrop | none | none | none | none |
| dotnet | none | none | `~/.dotnet` (352 KB)*<br>`~/.local/share/NuGet` (873 KB)<br>`~/.nuget` (205 B) | none |
| dotnet@10 | `~/.dotnet` (3 KB)<br>`~/.local/share/NuGet` (0 B) | none | none | none |
| dotnet@8 | `~/.dotnet` (2 KB)<br>`~/.local/share/NuGet` (0 B) | `etc/openssl@3` (51 KB) | none | none |
| dotnet@9 | `~/.dotnet` (2 KB)<br>`~/.local/share/NuGet` (0 B) | `etc/openssl@3` (51 KB) | none | none |
| dotslash | none | none | `~/.cache/dotslash` (192 MB)* | none |
| dovecot | `~/dovecot-sysreport-8d342b338341-1798002099.tar.gz` (1019 B) | `etc/dovecot` (1 KB)<br>`etc/security` (0 B) | none | none |
| dovi_tool | none | none | none | none |
| doxygen | none | none | none | none |
| dpkg | none | `etc/alternatives` (100 B)<br>`etc/dpkg` (28 B)<br>`var/lib/dpkg` (0 B) | none | none |
| dprint | none | none | `~/.cache/dprint` (19 MB)* | none |
| draco | none | none | none | none |
| droast | none | none | none | none |
| drogon | `~/drogon.261223-061456.000000.log` (94 B)<br>`~/drogon.261223-061508.000000.log` (188 B)<br>`~/uploads` (0 B) | none | none | none |
| dropbear | none | `etc/security` (0 B) | none | none |
| drydock | none | none | none | none |
| dsh | none | none | none | none |
| dskditto | `~/.dskditto.log` (162 B) | none | `~/.dskditto.log` (408 B) | none |
| dstack | `~/.cache/.dstack` (32 B) | none | `~/.cache/.dstack` (32 B)<br>`~/.dstack` (3 KB) | none |
| dtach | none | none | none | none |
| dtc | none | none | none | none |
| dtop | none | none | none | none |
| dua-cli | none | none | none | none |
| duck | none | none | none | `~/.ssh` |
| duckdb | none | none | none | none |
| duf | none | none | none | none |
| dufs | none | none | none | none |
| dumbpipe | none | none | none | none |
| dump1090-fa | none | none | none | none |
| dune | none | none | `~/.cache/dune` (0 B)* | none |
| durdraw | `~/.config/durdraw` (8 KB) | `etc/durdraw` (5 KB) | `~/.config/durdraw` (0 B)* | none |
| dust | none | none | none | none |
| dvdauthor | none | none | none | none |
| dvdbackup | none | none | none | none |
| dwarfutils | none | none | none | none |
| dyff | none | none | none | none |
| dylibbundler | none | none | none | none |
| dysk | none | none | none | none |
| e1s | none | none | none | none |
| e2b | `~/.config/simple-update-notifier` (0 B) | none | none | none |
| e2fsprogs | none | `etc/e2scrub.conf` (685 B)<br>`etc/mke2fs.conf` (813 B) | none | none |
| e2tools | none | `etc/e2scrub.conf` (685 B)<br>`etc/mke2fs.conf` (813 B) | none | none |
| eas-cli | none | none | `~/.cache/eas-cli` (34 B)* | none |
| easy-rsa | none | `etc/easy-rsa` (16 KB) | none | none |
| ec | none | none | `~/.git` (29 KB) | none |
| eccodes | none | none | none | none |
| ed | none | none | none | none |
| editorconfig-checker | none | none | `~/.editorconfig` (30 B)* | none |
| editorconfig | none | none | none | none |
| efm-langserver | `~/.config/efm-langserver` (0 B) | none | none | none |
| egctl | none | none | none | none |
| eget | none | none | none | none |
| ejdb | `~/ejdb2.db` (8 KB) | none | none | none |
| ekphos | `~/.config/ekphos` (4 KB) | none | `~/.config/ekphos` (4 KB)* | none |
| eksctl | none | none | none | none |
| elan-init | `~/.elan` (46 B) | none | `~/.elan` (3 GB)*<br>`~/.profile` (37 B) | none |
| elfutils | none | none | none | none |
| elio | none | none | none | none |
| elixir | none | `etc/ODBCDataSources` (0 B)<br>`etc/clang` (0 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| elm | none | none | `~/.elm` (138 KB)* | none |
| emacs | `~/BROWSE` (116 B) | none | none | `~/.emacs.d` |
| emscripten | none | none | none | none |
| enchant | none | none | none | `~/.config/enchant` |
| engram | none | none | none | none |
| ente-cli | none | none | none | none |
| entire-cli | `~/.config/entire` (57 B) | none | `~/.cache/entire` (0 B)*<br>`~/.claude` (4 KB)*<br>`~/.config/entire` (57 B)*<br>`~/.entire` (174 B)<br>`~/.git` (28 KB)* | none |
| entr | none | none | none | none |
| envchain | none | none | none | none |
| envoy | none | none | none | none |
| epubcheck | none | none | none | none |
| erdtree | none | none | none | none |
| erlang | `~/.erlang.cookie` (20 B)<br>`~/all_runs.html` (5 KB)<br>`~/ct_default.css` (5 KB)<br>`~/ct_log_cache` (622 B)<br>`~/ct_run.ct@004e56ef0be3.2026-12-23_01.37.38` (156 KB)<br>`~/ct_run.ct@004e56ef0be3.2026-12-23_01.37.44` (156 KB)<br>`~/index.html` (5 KB)<br>`~/jquery-latest.js` (77 KB)<br>`~/jquery-migrate.js` (13 KB)<br>`~/jquery.tablesorter.min.js` (43 KB)<br>`~/suite.log.latest.html` (302 B)<br>`~/variables-ct@004e56ef0be3` (110 B) | `etc/ODBCDataSources` (0 B)<br>`etc/clang` (0 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | `~/.erlang.cookie` (20 B) | none |
| erofs-utils | none | `etc/fuse.conf` (725 B)<br>`etc/init.d` (2 KB)<br>`etc/udev/rules.d/99-fuse3.rules` (28 B) | none | none |
| esbuild | none | none | none | none |
| eslint | none | none | none | none |
| eslint_d | none | `var/eslint_d` (0 B) | none | none |
| espeak-ng | none | none | none | `~/.config/pulse` |
| espflash | none | none | none | none |
| esphome | none | none | `~/.cache/esphome` (316 MB)*<br>`~/.esphome` (69 MB)<br>`~/.gitignore` (170 B) | none |
| esptool | none | none | none | none |
| et | none | `etc/et.cfg` (525 B) | none | none |
| etcd | `~/default.etcd` (77 MB) | `var/default.etcd` (77 MB) | none | none |
| ethereum | none | none | none | none |
| evernote-backup | none | none | none | none |
| evernote2md | none | none | none | none |
| evnx | none | none | `~/.env` (54 B)*<br>`~/.env.example` (67 B)*<br>`~/.evnx.toml` (308 B)<br>`~/.gitignore` (269 B) | none |
| evtx | none | none | none | none |
| exercism | none | none | none | none |
| exiftool | none | none | none | none |
| exiv2 | none | none | none | none |
| expat | none | none | none | none |
| expect | `~/.dislocate` (38 B)<br>`~/script.exp` (2 KB) | `etc/openssl@3` (51 KB) | none | none |
| expert | none | none | `~/.cache/expert` (5 KB)*<br>`~/.expert` (4 KB) | none |
| exploitdb | none | `etc/searchsploit_rc` (796 B) | none | none |
| eye-d3 | none | none | none | none |
| eza | none | none | `~/.git` (27 KB)* | none |
| f2 | none | none | none | none |
| f3 | none | none | none | none |
| faac | none | none | none | none |
| faas-cli | none | none | none | none |
| fabric-ai | `~/.config/fabric` (0 B) | none | `~/.cache/goimports` (0 B)<br>`~/.config/fabric` (2 B)* | none |
| fabric-installer | none | none | none | `~/.java` |
| fail2ban | none | `etc/fail2ban` (299 KB)<br>`lib/python3.15/site-packages/fail2ban` (2 MB)<br>`var/lib/fail2ban` (72 KB)<br>`var/log/fail2ban.log` (2 KB)<br>`var/run/fail2ban` (0 B) | none | none |
| fakecloud | none | none | none | none |
| faker | none | none | none | none |
| fakeroot | none | none | none | none |
| falco | none | none | none | none |
| fallow | `~/.config/fallow` (100 B)<br>`~/.fallow` (92 B) | none | `~/.config/fallow` (0 B)*<br>`~/.git` (27 KB)* | none |
| fancy-cat | none | `etc/clang` (0 B) | none | none |
| fanficfare | none | none | none | none |
| far2l-tty | `~/.config/far2l` (360 B) | none | none | none |
| fastapi | none | none | none | none |
| fastfetch | none | none | none | none |
| fastlane | `~/.fastlane` (1 B)<br>`~/.lesshst` (20 B) | none | `~/.fastlane` (1 B) | none |
| fastly | `~/.config/fastly` (1 KB) | none | `~/.config/fastly` (1 KB)* | none |
| fastmcp | none | none | none | none |
| fastmod | none | none | none | none |
| fastp | none | none | none | none |
| fastqc | none | none | none | `~/.java` |
| fatsort | none | none | none | none |
| fava | none | none | none | none |
| fbthrift | none | none | none | none |
| fcgi | none | none | none | none |
| fclones | none | none | none | none |
| fcrackzip | none | none | none | none |
| fd | none | none | none | none |
| fdupes | none | none | none | none |
| feh | none | none | none | none |
| fence | none | none | `~/.claude` (3 B)*<br>`~/.fence.json` (329 B)* | none |
| fend | `~/.local/state/fend` (0 B) | none | none | none |
| fern-api | none | none | none | none |
| fernflower | none | none | none | none |
| feroxbuster | none | none | none | none |
| fetch | none | none | none | none |
| fetchmail | none | none | none | none |
| ffind | none | none | none | none |
| ffmpeg-full | `~/cvelist` (0 B)<br>`~/cvelist-our` (0 B)<br>`~/cvelist.diff` (0 B) | none | none | none |
| ffmpeg | none | none | none | none |
| ffmpeg@8 | `~/cvelist` (0 B)<br>`~/cvelist-our` (0 B)<br>`~/cvelist.diff` (0 B) | none | none | none |
| ffmpegthumbnailer | none | none | none | none |
| ffms2 | none | none | none | none |
| fftw | none | none | none | none |
| ffuf | `~/.config/ffuf` (433 B) | none | `~/.config/ffuf` (2 KB)* | none |
| figlet | none | none | none | none |
| file-formula | none | none | none | none |
| filebeat | none | `etc/filebeat` (615 KB)<br>`var/lib/filebeat` (95 B)<br>`var/log/filebeat` (31 KB) | none | none |
| filebrowser | `~/filebrowser.db` (64 KB) | none | none | none |
| filmcraft-cli | none | none | none | none |
| findent | none | none | none | none |
| findomain | none | none | none | none |
| findutils | none | `var/locate` (1 MB) | none | none |
| fio | none | none | none | none |
| firebase-cli | `~/.config/configstore` (57 B) | none | `~/.config/configstore` (57 B) | none |
| firefoxpwa | none | none | `~/.local/share/firefoxpwa` (0 B)* | none |
| fish-lsp | none | none | `~/.cache/fish` (0 B)*<br>`~/.config/fish` (87 B)*<br>`~/.local/share/fish` (0 B)* | none |
| fish | `~/.config/fish` (87 B)<br>`~/.local/share/fish` (0 B) | `etc/fish` (425 B) | `~/.cache/fish` (0 B)*<br>`~/.config/fish` (87 B)*<br>`~/.local/share/fish` (0 B)* | none |
| flac | none | none | none | none |
| flake8 | none | none | none | none |
| flang | none | `etc/clang` (0 B) | none | none |
| flann | none | none | none | none |
| flarectl | none | none | none | none |
| flatbuffers | none | none | none | none |
| fleet-cli | none | none | none | none |
| flex | none | none | none | none |
| flexget | none | none | none | none |
| flix | none | none | `~/.github` (924 B)<br>`~/.gitignore` (68 B) | none |
| flow | none | none | `~/.flowconfig` (58 B) | none |
| flowrs | none | none | none | none |
| fltk | none | `etc/clang` (0 B) | none | `~/.config/fltk.org` |
| fluent-bit | none | none | none | none |
| fluid-synth | none | `etc/security` (514 B) | none | none |
| flux | `~/.cache/snowflake` (0 B) | none | `~/.cache/snowflake` (0 B) | none |
| fluxcd | none | none | none | none |
| flyctl | `~/.fly` (2 KB) | none | `~/.cache/goimports` (0 B)<br>`~/.fly` (634 B) | none |
| flyway | none | none | none | none |
| fn | `~/.fn` (136 B) | none | `~/.fn` (136 B) | none |
| fnm | none | none | `~/.local/share/fnm` (144 MB)* | none |
| fnox | none | none | none | none |
| fontconfig | none | `etc/fonts` (76 KB)<br>`libexec` (0 B)<br>`var/cache` (22 KB) | none | none |
| fontforge | `~/.config/fontforge` (0 B) | `lib/python3.15/__pycache__` (425 KB)<br>`lib/python3.15/collections/__pycache__` (76 KB)<br>`lib/python3.15/encodings/__pycache__` (23 KB)<br>`lib/python3.15/importlib/__pycache__` (6 KB)<br>`lib/python3.15/pathlib/__pycache__` (80 KB)<br>`lib/python3.15/re/__pycache__` (101 KB) | `~/.config/fontforge` (0 B)* | none |
| fonttools | none | none | none | none |
| foot | none | none | `~/.config/foot` (21 B)* | none |
| fop | none | none | none | none |
| foreman | none | none | none | none |
| foremost | `~/output` (572 B) | `etc/foremost.conf.default` (9 KB) | none | none |
| forgejo-cli | none | none | none | none |
| forgejo-runner | none | `etc/forgejo-runner` (11 KB)<br>`var/lib/forgejo-runner` (0 B) | none | none |
| forgejo | none | none | none | none |
| forgit | none | none | `~/.git` (27 KB) | none |
| fortio | none | none | none | none |
| fortune | none | none | none | none |
| fossil | none | none | `~/.config/fossil.db` (8 KB) | none |
| foundry | `~/.local/share/svm` (15 MB) | none | `~/.foundry` (40 B)<br>`~/.svm` (30 MB) | none |
| fpc | none | none | none | none |
| fping | none | none | none | none |
| fplll | none | none | none | none |
| fpm | none | none | none | none |
| freeipmi | none | none | none | none |
| freeradius-server | none | `var/db` (0 B)<br>`var/lib/collectd` (0 B)<br>`var/log/radius` (0 B)<br>`var/run/radiusd` (0 B) | none | none |
| freerdp | `~/.config/freerdp` (3 KB) | `etc/fuse.conf` (725 B)<br>`etc/init.d` (2 KB)<br>`etc/udev/rules.d/99-fuse3.rules` (28 B) | none | none |
| freetds | none | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/pool.conf` (219 B) | none | none |
| freetype | none | none | none | none |
| fresh-editor | `~/.config/fresh` (417 KB)<br>`~/.local/share/fresh` (80 B)<br>`~/.local/state/fresh` (223 KB) | none | `~/.local/state/fresh` (0 B)* | none |
| fribidi | none | none | none | none |
| fricas | none | none | none | none |
| frpc | none | `etc/frp` (142 B) | none | none |
| frps | none | `etc/frp` (16 B) | none | none |
| fselect | none | none | `~/.config/fselect` (2 KB)* | none |
| fswatch | none | none | none | none |
| futhark | none | none | none | none |
| fvm | none | none | none | none |
| fwup | none | none | none | none |
| fwupd | none | none | none | none |
| fx-agent | `~/.fx` (138 KB) | none | none | none |
| fx | none | none | none | none |
| fzf-make | none | none | `~/.cache/update-informer-rs` (6 B) | none |
| fzf | none | none | none | none |
| fzy | none | none | none | none |
| gallery-dl | none | none | none | none |
| gam | none | `etc/default` (530 B) | `~/.gam` (4 KB)* | none |
| gambit-scheme | none | none | none | none |
| gamdl | none | none | `~/.gamdl` (2 KB)* | none |
| gammu | none | none | none | none |
| garage | none | none | none | none |
| garble | none | none | `~/.cache/garble` (10 MB)*<br>`~/.config/go` (96 KB)* | none |
| gastown | none | `etc/dolt` (0 B) | `~/.beads` (3 KB)<br>`~/.beads.gate.lock` (0 B)<br>`~/.config/bd` (111 B)*<br>`~/.dolt` (444 B)<br>`~/.dolt-data` (8 MB)<br>`~/.gitignore` (105 B) | none |
| gator | none | none | none | none |
| gau | none | none | none | none |
| gauche | none | none | none | none |
| gauge | `~/.gauge` (7 KB) | none | `~/.gauge` (22 MB)* | none |
| gawk | none | none | none | none |
| gcalcli | none | none | none | none |
| gcc | none | `lib/libatomic.so.1` (65 B)<br>`lib/libgcc_s.so.1` (64 B)<br>`lib/libgomp.so.1` (63 B)<br>`lib/libstdc++.so.6` (65 B)<br>`libexec` (0 B) | none | none |
| gcc@10 | none | none | none | none |
| gcc@11 | none | none | none | none |
| gcc@12 | none | none | none | none |
| gcc@13 | none | none | none | none |
| gcc@14 | none | none | none | none |
| gcc@15 | none | none | none | none |
| gcc@9 | none | none | none | none |
| gci | none | none | none | none |
| gcli | none | none | none | none |
| gcovr | none | none | none | none |
| gcx | `~/.local/state/gcx` (39 B) | none | `~/.cache/goimports` (0 B)<br>`~/.config/gcx` (131 B)*<br>`~/.local/state/gcx` (39 B)* | none |
| gd | none | none | none | none |
| gdb | none | none | none | none |
| gdbm | none | none | none | none |
| gdcm | none | none | none | none |
| gdk-pixbuf | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | none | none |
| gdown | none | none | `~/.cache/gdown` (114 B)* | none |
| gdrive | none | none | `~/.config/gdrive3` (0 B) | none |
| gdtoolkit | none | none | `~/.cache/gdtoolkit` (976 KB)* | none |
| gdu | none | none | none | none |
| geckodriver | none | none | none | none |
| gemini-api-cli | none | none | none | none |
| genact | none | none | none | none |
| gengetopt | `~/cmdline.c` (8 KB)<br>`~/cmdline.h` (6 KB) | none | none | none |
| geoipupdate | none | `etc/GeoIP.conf` (2 KB)<br>`var/GeoIP` (0 B) | none | none |
| geos | none | none | none | none |
| gerbv | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | none | none |
| gersemi | none | none | `~/.cache/gersemi` (20 KB)* | none |
| get_iplayer | `~/.get_iplayer` (0 B) | none | `~/.get_iplayer` (114 B) | none |
| getmail6 | none | none | none | none |
| gettext | none | `etc/ca-certificates` (169 KB)<br>`etc/keyutils` (0 B)<br>`etc/openldap` (500 KB)<br>`etc/openssl@4` (51 KB)<br>`etc/request-key.conf` (2 KB)<br>`etc/request-key.d` (0 B)<br>`libexec` (0 B)<br>`var/run` (0 B) | none | none |
| gflags | none | none | none | none |
| gforth | `~/.gforth-history` (0 B) | none | `~/.gforth-history` (0 B) | none |
| ggc | `~/.ggcconfig.yaml` (760 B) | none | `~/.ggcconfig.yaml` (812 B) | `~/.gitconfig` |
| ggshield | none | none | `~/.cache/ggshield` (29 B)* | none |
| gh | `~/.local/state/gh` (36 B) | none | `~/.local/state/gh` (36 B)* | none |
| ghalint | none | none | `~/.github` (110 B)* | none |
| ghc | `~/.config/ghc` (0 B)<br>`~/.local/share/ghc` (0 B) | none | none | none |
| ghcup | none | none | `~/.ghcup` (703 KB) | none |
| ghidra | `~/.config/ghidra` (11 MB) | none | none | none |
| ghorg | none | none | none | none |
| ghostscript | none | none | none | none |
| ghostunnel | none | none | none | none |
| ghq | none | none | none | none |
| ghr | none | none | none | none |
| ghz | none | none | none | none |
| gibo | none | none | `~/.cache/gibo` (349 KB)* | none |
| giflib | none | none | none | none |
| gifsicle | none | none | none | none |
| gifski | none | none | none | none |
| gimme-aws-creds | none | none | `~/.okta_aws_login_config` (0 B)* | none |
| git-absorb | none | none | `~/.git` (28 KB)* | none |
| git-annex | none | none | `~/.git` (30 KB) | none |
| git-bug | none | none | none | none |
| git-cliff | none | none | `~/.cache/update-informer-rs` (6 B)<br>`~/.git` (29 KB) | none |
| git-credential-libsecret | none | none | none | none |
| git-credential-oauth | none | none | none | none |
| git-crypt | none | none | none | none |
| git-delete-merged-branches | none | none | none | none |
| git-delta | none | none | `~/.git` (28 KB)* | none |
| git-extras | none | none | `~/.git` (27 KB)* | none |
| git-filter-repo | none | none | `~/.git` (30 KB) | none |
| git-flow-next | none | none | `~/.git` (29 KB)* | none |
| git-format-staged | none | none | `~/.git` (27 KB)* | none |
| git-graph | `~/.config/git-graph` (2 KB) | none | `~/.config/git-graph` (2 KB)*<br>`~/.git` (27 KB)* | none |
| git-gui | none | none | none | none |
| git-interactive-rebase-tool | none | none | none | none |
| git-lfs | none | none | `~/.git` (28 KB)*<br>`~/.gitattributes` (41 B)* | none |
| git-machete | none | none | `~/.git` (29 KB)* | none |
| git-pages-cli | none | none | none | none |
| git-pkgs | none | none | `~/.git` (27 KB)* | none |
| git-quick-stats | none | none | `~/.git` (27 KB) | none |
| git-remote-codecommit | none | `lib/python3.15/site-packages/certifi/__pycache__` (3 KB) | none | none |
| git-remote-gcrypt | `~/.git` (0 B) | none | `~/.git` (0 B) | `~/.gnupg` |
| git-review | none | none | `~/.git` (19 MB)* | none |
| git-secrets | none | none | `~/.git` (27 KB)* | none |
| git-sizer | none | none | `~/.git` (27 KB)* | none |
| git-spice | none | none | `~/.git` (28 KB)* | none |
| git-svn | none | `etc/ODBCDataSources` (0 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B) | none | `~/.subversion` |
| git-town | none | none | `~/.git` (27 KB)* | none |
| git-xargs | none | none | none | none |
| git-xet | none | none | `~/.git` (28 KB)*<br>`~/.gitattributes` (41 B)* | none |
| git | none | none | `~/.git` (27 KB)* | none |
| gita | none | none | `~/.config/gita` (72 B)*<br>`~/.git` (27 KB) | none |
| gitea-cli | none | none | none | none |
| gitea-mcp-server | none | none | none | none |
| gitea-runner | none | `etc/gitea-runner` (23 KB)<br>`var/lib/gitea-runner` (0 B) | `~/.runner.lock` (0 B) | none |
| gitea | none | none | none | none |
| github-mcp-server | none | none | none | none |
| gitlab-ci-local | none | none | `~/.git` (28 KB)*<br>`~/.gitlab-ci-local` (345 B)<br>`~/.gitlab-ci.yml` (253 B)* | none |
| gitlab-runner | `~/.gitlab-runner` (14 B) | none | none | none |
| gitleaks | none | none | `~/.git` (27 KB)* | none |
| gitlint | none | none | `~/.git` (28 KB)* | none |
| gitlogue | none | none | none | none |
| gitmoji | `~/.config/configstore` (55 B) | none | `~/.config/configstore` (55 B)<br>`~/.config/gitmoji-nodejs` (171 B)<br>`~/.gitmoji` (10 KB) | none |
| gitmux | none | none | `~/.git` (27 KB) | none |
| gitoxide | none | none | none | none |
| gittype | `~/.gittype` (4 KB)<br>`~/gittype_error_20261223_061925.log` (375 B) | none | `~/.gittype` (1 KB) | none |
| gitu | none | none | `~/.git` (27 KB)* | none |
| gitui | `~/.config/gitui` (0 B) | none | `~/.config/gitui` (0 B)* | none |
| gitup | none | none | `~/.config/gitup` (0 B)* | none |
| gitversion | none | none | `~/.dotnet` (0 B)<br>`~/.git` (28 KB) | none |
| gixy | none | none | none | none |
| gjs | none | none | none | none |
| glab | `~/.config/glab-cli` (10 KB) | none | `~/.config/glab-cli` (10 KB) | none |
| glances | none | none | `~/.local/share/glances` (675 B)* | none |
| gleam | none | `etc/ODBCDataSources` (0 B)<br>`etc/clang` (0 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | `~/.cache/gleam` (159 KB)* | none |
| glew | none | `etc/clang` (0 B) | none | none |
| glib | none | `etc/ca-certificates` (169 KB)<br>`etc/dbus-1` (2 KB)<br>`etc/openssl@4` (51 KB)<br>`lib/gio` (0 B)<br>`libexec` (0 B)<br>`var/lib` (33 B)<br>`var/run` (0 B) | none | none |
| glibc | none | `etc/ld.so.cache` (54 KB)<br>`etc/ld.so.conf.d` (770 B)<br>`etc/localtime` (14 B)<br>`etc/rpc` (2 KB) | none | none |
| glibc@2.13 | none | `etc/localtime` (14 B) | none | none |
| glibc@2.17 | none | `etc/ld.so.cache` (5 KB)<br>`etc/localtime` (14 B)<br>`etc/rpc` (2 KB) | none | none |
| global | `~/GPATH` (16 KB)<br>`~/GRTAGS` (16 KB)<br>`~/GTAGS` (16 KB)<br>`~/HTML` (6 KB) | `etc/gtags.conf` (23 KB) | none | none |
| glooctl | none | none | `~/.gloo` (271 B) | none |
| glow | `~/.config/glow` (468 B) | none | `~/.cache/glow` (0 B)*<br>`~/.config/glow` (468 B)* | none |
| glpk | none | none | none | none |
| glslang | none | none | none | none |
| gmailctl | none | none | none | none |
| gmic | `~/.config/gmic` (6 MB) | none | `~/.config/gmic` (0 B)* | none |
| gmp-ecm | none | none | none | none |
| gmsh | none | `etc/clang` (0 B) | none | `~/.config/fltk.org` |
| gnhf | `~/.gnhf` (2 KB) | none | `~/.gnhf` (2 KB) | none |
| gnirehtet | none | none | none | none |
| gnmic | none | none | none | none |
| gnu-getopt | none | none | none | none |
| gnu-indent | none | none | none | none |
| gnu-sed | none | none | none | none |
| gnu-tar | none | none | none | none |
| gnu-time | none | none | none | none |
| gnu-which | none | none | none | none |
| gnucobol | none | none | none | none |
| gnupg | none | none | none | `~/.gnupg` |
| gnuplot | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| gnutls | none | `etc/ca-certificates` (169 KB)<br>`etc/gnutls` (55 B)<br>`etc/pkcs11` (902 B)<br>`etc/pkcs11.conf.example` (409 B)<br>`libexec` (0 B) | none | none |
| go-air | none | none | `~/.config/go` (16 KB)* | none |
| go-hass-agent | `~/.config/go-hass-agent` (1 KB) | none | `~/.config/go-hass-agent` (2 KB)* | none |
| go-jsonnet | none | none | none | none |
| go-librespot | `~/.config/go-librespot` (139 B) | `etc/go-librespot` (139 B) | none | none |
| go-parquet-tools | none | none | none | none |
| go-size-analyzer | none | none | `~/.config/go` (64 KB)* | none |
| go-task | none | none | none | none |
| go | `~/.config/go` (32 KB) | none | `~/.config/go` (96 KB)* | none |
| go@1.24 | `~/.config/go` (32 KB) | none | none | none |
| go@1.25 | `~/.config/go` (32 KB) | none | none | none |
| go@1.26 | `~/.config/go` (32 KB) | none | none | none |
| goaccess | none | none | none | none |
| goat | none | none | none | none |
| gobject-introspection | none | none | none | none |
| gobuster | none | none | none | none |
| goenv | none | none | none | none |
| gofumpt | none | none | none | none |
| gogcli | `~/.local/share/gogcli` (0 B) | none | `~/.local/share/gogcli` (0 B)* | none |
| goimports | `~/.config/go` (16 KB) | none | `~/.cache/goimports` (0 B)*<br>`~/.config/go` (32 KB)* | none |
| gojq | none | none | none | none |
| golang-migrate | none | none | none | none |
| golangci-lint-langserver | none | none | none | none |
| golangci-lint | none | none | `~/.cache/goimports` (0 B)<br>`~/.cache/golangci-lint` (794 B)*<br>`~/.config/go` (32 KB)* | none |
| golines | none | none | `~/.cache/goimports` (0 B) | none |
| gollama | `~/.config/gollama` (6 KB) | none | `~/.config/gollama` (6 KB)*<br>`~/.ollama` (2 KB) | none |
| gomi | `~/.config/gomi` (1019 B)<br>`~/.local/share/gomi` (7 KB) | none | `~/.config/gomi` (1 KB)*<br>`~/.gomi` (27 B)*<br>`~/.local/share/gomi` (17 KB)* | `~/.local/share/Trash` |
| gomplate | none | none | none | none |
| gonzo | none | none | none | none |
| google-authenticator-libpam | none | `etc/security` (0 B) | `~/.google_authenticator` (141 B) | none |
| google-java-format | none | none | none | none |
| googleworkspace-cli | none | none | `~/.config/gws` (264 KB)* | none |
| goose-lang | none | none | none | none |
| goose | none | none | none | none |
| gopass | `~/.config/gopass` (51 B)<br>`~/.local/share/gopass` (0 B) | none | `~/.cache/gopass` (0 B)*<br>`~/.config/gopass` (206 B)*<br>`~/.git` (41 KB)*<br>`~/.gitattributes` (15 B)<br>`~/.gpg-id` (41 B)<br>`~/.local/share/gopass` (0 B)*<br>`~/.public-keys` (2 KB) | `~/.gnupg` |
| gopls | `~/.config/go` (16 KB) | none | `~/.cache/goimports` (0 B)<br>`~/.cache/gopls` (0 B)*<br>`~/.config/go` (16 KB)* | none |
| goreleaser | none | none | `~/.gitignore` (34 B)<br>`~/.goreleaser.yml` (1 KB)* | none |
| gosec | none | none | `~/.config/go` (64 KB)* | none |
| gost | none | `etc/gost.yml` (3 KB) | `~/.gost` (901 B) | none |
| got | none | none | none | none |
| gotests | none | none | `~/.cache/goimports` (0 B)<br>`~/.config/go` (16 KB)* | none |
| gotestsum | none | none | `~/.config/go` (80 KB)* | none |
| gotop | none | none | `~/.config/gotop` (1 KB)* | none |
| govc | none | none | none | none |
| govulncheck | `~/.config/go` (16 KB) | none | `~/.config/go` (80 KB)* | none |
| gowall | `~/.config/gowall` (0 B)<br>`~/Pictures/gowall` (0 B) | `etc/clang` (0 B) | `~/.config/gowall` (0 B)* | none |
| gpac | `~/.gpac` (134 KB) | none | `~/.gpac` (134 KB) | none |
| gpatch | none | none | none | none |
| gperf | none | none | none | none |
| gpgme | none | none | none | none |
| gphoto2 | none | none | none | none |
| gping | none | none | none | none |
| gpk | `~/.npm` (711 B) | `lib/python3.15/site-packages/pip/__pycache__` (944 B)<br>`lib/python3.15/site-packages/pip/_internal/__pycache__` (905 B)<br>`lib/python3.15/site-packages/pip/_internal/cli/__pycache__` (66 KB)<br>`lib/python3.15/site-packages/pip/_internal/utils/__pycache__` (3 KB)<br>`lib/python3.15/site-packages/pip/_vendor/__pycache__` (5 KB)<br>`lib/python3.15/site-packages/pip/_vendor/packaging/__pycache__` (136 KB)<br>`lib/python3.15/site-packages/pip/_vendor/rich/__pycache__` (319 KB)<br>`lib/python3.15/site-packages/pip/_vendor/rich/_unicode_data/__pycache__` (4 KB) | none | none |
| gprof2dot | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | none | none |
| gpsd | none | none | none | none |
| gptfdisk | none | none | none | none |
| gptme | `~/.config/gptme` (0 B)<br>`~/.local/share/gptme` (0 B) | none | `~/.config/gptme` (1 KB)*<br>`~/.local/share/gptme` (27 KB)* | none |
| graalvm | none | none | none | none |
| gradle-profiler | none | none | none | none |
| gradle | `~/.gradle` (656 KB) | none | `~/.gradle` (120 B)* | none |
| gradle@8 | `~/.gradle` (746 KB) | none | none | none |
| grafana-alloy | `~/.cache/snowflake` (0 B) | `etc/grafana-alloy` (0 B)<br>`var/lib/grafana-alloy` (112 B) | `~/.cache/snowflake` (0 B) | none |
| grafana | none | `etc/grafana` (208 KB)<br>`var/lib/grafana` (134 MB)<br>`var/log/grafana` (307 KB) | none | none |
| grafanactl | none | none | `~/.config/grafanactl` (50 B)* | none |
| grails | `~/.m2` (0 B) | none | none | none |
| granted | `~/.granted` (552 B) | none | `~/.granted` (425 B)* | none |
| graphicsmagick | none | none | none | none |
| graphite2 | none | none | none | none |
| graphql-inspector | none | none | none | none |
| graphviz | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | none | none |
| grc | none | `etc/grc.conf` (4 KB)<br>`etc/grc.fish` (968 B)<br>`etc/grc.sh` (2 KB)<br>`etc/grc.zsh` (965 B) | none | none |
| greenmask | none | none | none | none |
| grep | none | none | none | none |
| grex | none | none | none | none |
| gridcraft-cli | none | none | none | none |
| grip | none | none | none | none |
| groff | none | `etc/groff` (3 KB)<br>`etc/paperspecs` (1 KB) | none | none |
| grok | none | none | none | none |
| grokj2k | none | none | none | none |
| gron | none | none | none | none |
| groonga | `~/.groonga-history` (13 B) | `etc/groonga` (404 B)<br>`etc/mecabrc` (311 B) | none | none |
| groovy | `~/.groovy` (0 B) | none | none | `~/.java` |
| groovysdk | none | none | none | `~/.java` |
| grpc | none | none | none | none |
| grpcui | none | none | none | none |
| grpcurl | none | none | none | none |
| grype | none | none | none | none |
| gsasl | none | none | none | none |
| gsl | none | none | none | none |
| gtk+3 | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| gtk-doc | none | `etc/xml` (4 KB) | none | none |
| gtk4 | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (3 KB)<br>`share/icons/hicolor` (616 B)<br>`share/mime` (3 MB) | none | `~/.config/glib-2.0` |
| gtop | none | none | none | none |
| gts | none | none | none | none |
| guile | none | none | none | none |
| gum | none | none | none | none |
| gup | none | none | `~/.config/go` (64 KB)* | none |
| gurk | none | none | none | none |
| gws | none | none | `~/.cache.gws` (199 B)<br>`~/.projects.gws` (11 B) | none |
| gyb | none | `etc/gyb` (0 B) | none | none |
| gzip | none | none | none | none |
| h2 | none | none | none | `~/.java` |
| hackrf | none | none | none | none |
| hadolint | none | none | none | none |
| hadoop | none | none | none | none |
| hamlib | none | none | none | none |
| handbrake | none | none | none | none |
| haproxy | none | none | none | none |
| harbor-cli | none | none | `~/.config/harbor-cli` (44 B)*<br>`~/.local/share/harbor-cli` (88 B)* | none |
| harfbuzz | none | `etc/ca-certificates` (169 KB)<br>`etc/dbus-1` (2 KB)<br>`etc/fonts` (76 KB)<br>`etc/openssl@4` (51 KB)<br>`lib/gio` (0 B)<br>`libexec` (0 B)<br>`var/cache` (22 KB)<br>`var/lib` (33 B)<br>`var/run` (0 B) | none | none |
| harper | none | none | none | none |
| hashcat | none | `etc/clang` (0 B)<br>`lib/python3.15/site-packages/cryptography/__pycache__` (12 KB)<br>`lib/python3.15/site-packages/cryptography/hazmat/__pycache__` (243 B)<br>`lib/python3.15/site-packages/cryptography/hazmat/bindings/__pycache__` (247 B)<br>`lib/python3.15/site-packages/cryptography/hazmat/decrepit/__pycache__` (247 B)<br>`lib/python3.15/site-packages/cryptography/hazmat/decrepit/ciphers/__pycache__` (12 KB)<br>`lib/python3.15/site-packages/cryptography/hazmat/primitives/__pycache__` (10 KB)<br>`lib/python3.15/site-packages/cryptography/hazmat/primitives/ciphers/__pycache__` (25 KB) | none | none |
| haskell-stack | none | none | `~/.stack` (181 KB) | none |
| hatch | `~/.config/hatch` (573 B) | none | `~/.cache/hatch` (1 KB)*<br>`~/.cache/virtualenv` (6 MB)*<br>`~/.config/hatch` (642 B)*<br>`~/.local/share/hatch` (87 B)* | none |
| havn | none | none | none | none |
| hawkeye | none | none | none | none |
| haxe | none | `etc/ODBCDataSources` (0 B)<br>`etc/clang` (0 B)<br>`etc/httpd` (196 KB)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB)<br>`var/cache/httpd` (0 B)<br>`var/log/httpd` (0 B)<br>`var/run/httpd` (0 B)<br>`var/www` (4 KB) | none | none |
| hblock | none | none | none | none |
| hcl2json | none | none | none | none |
| hcledit | none | none | none | none |
| hcloud | none | none | `~/.config/hcloud` (68 B)* | none |
| hcxtools | none | none | none | none |
| hdf5-mpi | none | `etc/openmpi-mca-params.conf` (3 KB)<br>`etc/openmpi-totalview.tcl` (1 KB)<br>`etc/pmix-mca-params.conf` (3 KB)<br>`etc/prte-default-hostfile` (2 KB)<br>`etc/prte-mca-params.conf` (3 KB)<br>`etc/prte.conf` (3 KB) | none | none |
| hdf5 | none | none | none | none |
| headscale-cli | none | none | none | none |
| heimdal | none | none | none | none |
| helix | `~/.config/helix` (0 B) | none | `~/.cache/helix` (0 B)*<br>`~/.config/helix` (0 B)* | none |
| hello | none | none | none | none |
| helm-docs | none | none | none | none |
| helm-ls | none | none | none | none |
| helm | none | none | none | none |
| helm@3 | none | none | none | none |
| helmfile | none | none | `~/.cache/helm` (9 MB)*<br>`~/.config/helm` (251 B)* | none |
| help2man | none | none | none | none |
| herdr | `~/.config/herdr` (5 KB)<br>`~/.local/state/herdr` (54 KB) | none | none | none |
| hermes-agent | `~/.hermes` (667 B)<br>`~/.local/state/gh` (36 B) | none | `~/.hermes` (60 KB)*<br>`~/.local/state/gh` (36 B) | none |
| hermit | none | none | `~/.cache/hermit` (0 B)* | none |
| heroku | none | none | `~/.cache/heroku` (163 B)* | none |
| hex | none | none | none | none |
| hexedit | none | none | none | none |
| hexyl | none | none | none | none |
| hey | none | none | none | none |
| hf-mcp-server | none | none | none | none |
| hf-mount | none | `etc/fuse.conf` (725 B)<br>`etc/init.d` (2 KB)<br>`etc/udev/rules.d/99-fuse3.rules` (28 B) | none | none |
| hf | none | none | `~/.cache/huggingface` (0 B)* | none |
| hfsutils | `~/.hcwd` (0 B) | none | `~/.hcwd` (77 B) | none |
| hidapi | none | none | none | none |
| hidapitester | none | none | none | none |
| highlight | none | `etc/highlight` (11 KB) | none | none |
| highs | none | none | none | none |
| himalaya | none | none | none | none |
| hivemind | none | none | none | none |
| hivex | `~/.hivexsh` (0 B) | none | `~/.hivexsh` (0 B) | none |
| hk | `~/docs` (0 B) | none | `~/.cache/hk` (19 KB)*<br>`~/.cache/pklr` (185 KB) | none |
| hl | none | none | none | none |
| hledger | `~/.lesshst` (20 B) | none | `~/.cache/hledger` (96 B)* | none |
| hlint | none | none | none | none |
| hmmer | none | none | none | none |
| homeassistant-cli | none | none | none | none |
| hookdeck | none | none | `~/.config/hookdeck` (0 B)* | none |
| hopenpgp-tools | none | none | none | none |
| howdoi | none | none | `~/.cache/howdoi` (9 B)* | none |
| hq | none | none | none | none |
| hstr | none | none | `~/.hh_test` (5 B)* | none |
| html2markdown | none | none | none | none |
| htmldoc | none | none | none | none |
| htmlq | none | none | none | none |
| htop | `~/.config/htop` (0 B) | none | `~/.config/htop` (2 KB)* | none |
| htslib | none | none | none | none |
| http-prompt | `~/.config/http-prompt` (1 KB)<br>`~/.local/share/http-prompt` (0 B) | none | `~/.config/http-prompt` (1 KB)*<br>`~/.local/share/http-prompt` (83 B)* | none |
| http-server | none | none | none | none |
| httpd | none | `etc/ODBCDataSources` (0 B)<br>`etc/httpd` (196 KB)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`var/cache/httpd` (0 B)<br>`var/log/httpd` (0 B)<br>`var/run/httpd` (0 B)<br>`var/www` (4 KB) | none | none |
| httpie | none | none | none | none |
| httping | none | none | none | none |
| httptap | none | none | none | none |
| httpx | `~/.config/httpx` (11 KB) | none | `~/.config/httpx` (11 KB)* | none |
| httpx2 | none | none | none | none |
| httrack | none | none | none | none |
| hub | none | none | `~/.git` (27 KB)* | none |
| hubble | none | none | none | none |
| hugo | `~/.hugo_build.lock` (0 B)<br>`~/public` (2 KB) | none | `~/.cache/hugo_cache` (0 B) | none |
| humanbound | `~/.humanbound` (71 B) | none | `~/.humanbound` (128 B)* | none |
| humanlog | none | none | `~/.config/humanlog` (0 B)*<br>`~/.state` (199 B) | none |
| hunk | none | none | none | none |
| hunspell | `~/--help.dic` (1 B)<br>`~/affixcompress0.tmp` (0 B)<br>`~/affixcompress1.tmp` (0 B)<br>`~/affixcompress2.tmp` (0 B)<br>`~/affixcompress3.tmp` (0 B) | none | none | none |
| hurl | none | `etc/clang` (0 B) | none | none |
| hwatch | none | none | none | none |
| hwloc | none | none | none | none |
| hydra | none | none | none | none |
| hyfetch | `~/.config/neofetch` (22 KB)<br>`~/.npm` (710 B) | none | `~/.cache/hyfetch` (0 B)*<br>`~/.config/hyfetch.json` (395 B)*<br>`~/.config/neofetch` (22 KB)* | none |
| hyperfine | none | none | none | none |
| hysteria | none | none | none | none |
| i2p | none | none | none | none |
| i386-elf-gdb | none | none | none | none |
| i686-elf-gcc | none | none | none | none |
| iamb | none | none | none | none |
| ibazel | none | none | none | none |
| icann-rdap | `~/.config/rdap` (2 KB) | none | `~/.cache/rdap` (11 KB)*<br>`~/.config/rdap` (0 B)*<br>`~/.config/rdap.env` (2 KB) | none |
| icarus-verilog | none | none | none | none |
| icdiff | none | none | `~/.git` (27 KB)* | none |
| ice | none | none | none | none |
| icecast | none | `etc/icecast.xml` (9 KB)<br>`var/log/icecast` (898 B) | none | none |
| icloudpd | none | none | `~/.pyicloud` (0 B) | none |
| icoutils | none | none | none | none |
| icu4c@78 | none | none | none | none |
| icu4c@79 | none | none | none | none |
| id3v2 | none | none | none | none |
| ideviceinstaller | none | none | none | none |
| idris2 | none | none | none | none |
| ifstat | none | none | none | none |
| ijq | none | none | none | none |
| ike-scan | none | none | none | none |
| imagemagick-full | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | none | none |
| imagemagick | none | none | none | none |
| imagemagick@6 | none | none | none | none |
| imapfilter | `~/.imapfilter` (0 B) | none | none | none |
| imapsync | none | none | none | none |
| imessage-exporter | none | none | none | none |
| img2pdf | none | none | none | none |
| imlib2 | none | none | none | none |
| immich-cli | none | none | none | none |
| immich-go | none | none | `~/.cache/immich-go` (3 KB)* | none |
| incus | none | none | `~/.cache/incus` (0 B)*<br>`~/.config/incus` (318 B)* | none |
| inetutils | none | none | none | none |
| infisical | none | none | none | none |
| influxdb-cli | none | none | `~/.cache/snowflake` (0 B) | none |
| influxdb | `~/.influxdb` (697 B) | `var/lib/influxdb` (706 B) | none | none |
| influxdb@1 | `~/.cache/snowflake` (0 B)<br>`~/.influxdb` (20 B) | `etc/influxdb.conf` (29 KB)<br>`var/influxdb` (20 B) | none | none |
| influxdb@2 | `~/.cache/snowflake` (0 B)<br>`~/.influxdbv2` (184 KB) | `etc/influxdb2` (2 KB)<br>`var/lib/influxdb2` (184 KB)<br>`var/log/influxdb2` (0 B) | none | none |
| infracost | none | none | none | none |
| ingress2gateway | none | none | none | none |
| innoextract | none | none | none | none |
| inotify-tools | none | none | none | none |
| inshellisense | none | none | none | none |
| instaloader | none | none | none | none |
| intelli-shell | `~/.local/share/intelli-shell` (0 B) | none | `~/.local/share/intelli-shell` (209 KB)* | none |
| internetarchive | none | none | none | none |
| intltool | none | none | none | none |
| inxi | `~/.local/share/inxi` (0 B) | none | `~/.inxi` (0 B) | none |
| io | none | none | `~/.cache/wasmtime` (718 KB)* | none |
| iodine | none | none | none | none |
| ios-webkit-debug-proxy | none | none | none | none |
| ipatool | none | none | `~/.ipatool` (0 B) | none |
| ipcalc | none | none | none | none |
| iperf | none | none | none | none |
| iperf3 | none | none | none | none |
| ipinfo-cli | `~/.config/ipinfo` (53 B)<br>`~/.lesshst` (20 B) | none | `~/.config/ipinfo` (53 B)* | none |
| ipmitool | none | none | none | none |
| ipopt | none | none | `~/.coin-or` (6 KB)<br>`~/.gitattributes` (178 B)<br>`~/.github` (65 B)*<br>`~/.travis.yml` (7 KB) | none |
| ipsw | none | none | none | none |
| ipv6calc | none | none | none | none |
| ipython | none | none | none | `~/.ipython` |
| iqtree3 | none | none | none | none |
| irssi | `~/.irssi` (0 B) | none | `~/.irssi` (0 B) | none |
| isa-l | none | none | none | none |
| isort | none | none | none | none |
| ispell | none | none | none | none |
| istioctl | none | none | none | none |
| isync | none | none | none | none |
| itstool | none | none | none | none |
| jack | none | none | none | none |
| jackett | `~/.config/Jackett` (5 KB) | none | none | none |
| jadx | `~/.config/jadx` (2 B) | none | `~/.config/jadx` (0 B)* | `~/.java` |
| jags | none | none | none | none |
| janet | none | `bin/jpm` (281 B)<br>`lib/janet` (106 KB)<br>`share/man/man1/jpm.1` (9 KB) | none | none |
| jaq | none | none | none | none |
| jasper | none | none | none | none |
| jbang | `~/.jbang` (0 B) | none | none | none |
| jbig2dec | none | none | none | none |
| jbig2enc | none | none | none | none |
| jbigkit | none | none | none | none |
| jc | none | none | none | none |
| jcode | `~/.jcode` (1 MB) | none | `~/.jcode` (61 KB) | none |
| jd | none | none | none | none |
| jdtls | none | none | none | none |
| jdupes | none | none | none | none |
| jello | none | none | none | none |
| jemalloc | none | none | none | none |
| jena | none | none | none | none |
| jenkins-lts | `~/.jenkins` (63 MB) | none | `~/.lastStarted` (0 B) | `~/.java` |
| jenkins | `~/.jenkins` (63 MB) | `var/log/jenkins` (0 B) | `~/.lastStarted` (0 B) | `~/.java` |
| jenv | none | none | `~/.jenv` (11 B)* | none |
| jfrog-cli | `~/.jfrog` (48 B) | none | `~/.jfrog` (48 B)* | none |
| jid | none | none | none | none |
| jinja2-cli | none | none | none | none |
| jira-cli | none | none | none | none |
| jiratui | `~/.config/jiratui` (0 B) | none | `~/.config/jiratui` (0 B)* | none |
| jj | `~/.lesshst` (20 B) | none | `~/.git` (14 KB)*<br>`~/.jj` (3 KB) | none |
| jjui | none | none | none | none |
| jless | none | none | none | none |
| jmeter | `~/jmeter.log` (3 KB) | none | none | `~/.java` |
| jnv | `~/.config/jnv` (6 KB) | none | `~/.config/jnv` (6 KB)* | none |
| jo | none | none | none | none |
| joe | `~/DEADJOE` (3 KB) | none | none | none |
| john-jumbo | `~/.john` (0 B) | none | `~/.john` (84 KB) | none |
| john | `~/--help` (0 B)<br>`~/.john` (0 B) | none | `~/.john` (580 B) | none |
| jose | none | none | none | none |
| jp2a | none | none | none | none |
| jpeg-turbo | none | none | none | none |
| jpeg-xl | none | none | none | none |
| jpeg | none | none | none | none |
| jpegoptim | none | none | none | none |
| jq | none | none | none | none |
| jqfmt | none | none | none | none |
| jql | none | none | none | none |
| jqp | none | none | none | none |
| jrnl | `~/.config/jrnl` (0 B)<br>`~/.local/share/jrnl` (0 B) | none | `~/.config/jrnl` (343 B)*<br>`~/.local/share/jrnl` (0 B)* | none |
| jruby | none | none | `~/.local/state/gem` (10 B)* | none |
| jscpd | none | none | none | none |
| jsign | none | none | none | none |
| json-glib | none | none | none | none |
| jsongrep | none | none | none | none |
| jsonlint | none | none | none | none |
| jsonnet-bundler | none | none | none | none |
| jsonnet | none | none | none | none |
| juicefs | none | none | `~/.juicefs` (36 B) | none |
| juju | `~/.local/share/juju` (21 KB) | none | `~/.local/share/juju` (509 B)* | none |
| julia | `~/.julia` (0 B) | `etc/julia` (162 B) | `~/.julia` (8 MB) | none |
| juliaup | `~/.julia` (374 MB) | none | `~/.julia` (0 B) | none |
| jump | `~/.jump` (0 B) | none | none | none |
| jupyterlab | `~/.jupyter` (32 B)<br>`~/.npm` (714 B) | none | `~/.jupyter` (32 B) | `~/.ipython`<br>`~/.local/share/jupyter` |
| jupytext | none | none | none | `~/.local/share/jupyter` |
| just-lsp | none | none | none | none |
| just | none | none | none | none |
| jwt-cli | none | none | none | none |
| k0sctl | none | none | `~/.cache/k0sctl` (140 B)* | none |
| k3d | none | none | none | none |
| k3sup | none | none | none | none |
| k6 | none | none | `~/.config/k6` (36 B)* | none |
| k8sgpt | `~/.config/k8sgpt` (0 B) | none | `~/.config/k8sgpt` (94 B)* | none |
| k9s | `~/.config/k9s` (155 B)<br>`~/.local/share/k9s` (0 B)<br>`~/.local/state/k9s` (641 B) | none | `~/.local/state/k9s` (0 B)* | none |
| kafka | none | `etc/kafka` (54 KB)<br>`var/lib/kraft-combined-logs` (20 MB)<br>`var/log/kafka` (0 B) | none | none |
| kafkactl | none | none | `~/.config/kafkactl` (94 B)* | none |
| kagent | none | none | none | none |
| kakoune | none | none | none | none |
| kanata | none | none | none | none |
| kapp | none | none | none | none |
| kargo | `~/.config/kargo` (0 B) | none | `~/.config/kargo` (0 B)* | none |
| kaskade | none | none | `~/.local/state/kaskade` (0 B)* | none |
| kata | none | none | `~/.gitignore` (17 B)<br>`~/.kata.toml` (174 B) | none |
| katago | none | none | none | none |
| katana | `~/.config/katana` (9 KB) | none | `~/.config/katana` (9 KB)* | none |
| kbld | none | none | none | none |
| kcat | none | none | none | none |
| kcov | none | none | none | none |
| kdash | none | none | none | none |
| keep-sorted | none | none | none | none |
| keeper-commander | none | none | `~/.local/share/.keeper` (39 B)* | none |
| keploy | none | none | none | none |
| kepubify | none | none | none | none |
| ketch | none | none | none | none |
| kew | `~/.config/kew` (7 KB)<br>`~/.local/state/kew` (22 B) | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | `~/.config/kew` (40 KB)*<br>`~/.local/state/kew` (22 B)*<br>`~/.local/state/kewstaterc` (251 B)<br>`~/.local/state/library.dat` (104 B) | `~/.config/pulse` |
| keychain | `~/.keychain` (144 B) | none | `~/.keychain` (33 B)* | none |
| keyring | none | none | none | none |
| keystone | none | none | none | none |
| khal | none | none | `~/.calendar` (40 KB)*<br>`~/.config/khal` (281 B)* | none |
| khard | none | `etc/khard` (2 KB) | `~/.config/khard` (174 B)*<br>`~/.contacts` (111 B)* | none |
| kics | none | none | none | none |
| kimi-cli | `~/.kimi` (38 KB) | none | `~/.kimi` (13 KB) | none |
| kimi-code | `~/.kimi-code` (4 KB) | none | `~/.kimi-code` (767 B) | none |
| kind | none | none | none | none |
| kingfisher | none | none | `~/.cache/kingfisher` (10 MB)* | none |
| kiota | none | none | none | none |
| kissat | none | none | none | none |
| kn | `~/.config/kn` (356 B) | none | `~/.config/kn` (356 B)* | none |
| knot-resolver | none | `etc/knot-resolver` (7 KB)<br>`etc/knot.conf` (249 B)<br>`var/cache/knot-resolver` (0 B)<br>`var/knot` (0 B)<br>`var/run/knot` (0 B)<br>`var/run/knot-resolver` (0 B) | none | none |
| knot | none | `etc/knot.conf` (249 B)<br>`var/knot` (0 B)<br>`var/run/knot` (0 B) | none | none |
| ko | none | none | `~/.docker` (71 B)* | none |
| koka | `~/.koka` (9 MB) | none | `~/.koka` (56 MB) | none |
| komac | none | none | none | none |
| kompose | none | none | none | none |
| kondo | none | none | none | none |
| kopia | none | none | `~/.cache/kopia` (48 KB)*<br>`~/.config/kopia` (0 B)* | none |
| kops | none | none | none | none |
| kor | none | none | none | none |
| kosli-cli | none | none | none | none |
| kotlin-language-server | none | none | none | none |
| kotlin | none | none | none | none |
| kpt | none | none | none | none |
| krakend | none | none | none | none |
| krb5 | none | none | none | none |
| krew | none | none | none | none |
| ktfmt | none | none | none | none |
| ktlint | none | none | none | none |
| ktmpl | none | none | none | none |
| ktop | `~/.ktop` (844 B) | none | `~/.ktop` (844 B) | none |
| ktor | `~/.ktor` (0 B) | none | `~/.ktor` (321 MB) | none |
| kube-bench | none | none | none | none |
| kube-linter | none | none | none | none |
| kube-score | none | none | none | none |
| kubebuilder | none | none | `~/.cache/goimports` (0 B)<br>`~/.config/go` (16 KB)* | none |
| kubecfg | none | none | none | none |
| kubecm | none | none | none | none |
| kubecolor | none | none | none | none |
| kubeconform | none | none | none | none |
| kubectl-cnpg | none | none | none | none |
| kubectl-radar | none | none | none | none |
| kubectx | none | none | none | none |
| kubefwd | none | none | none | none |
| kubelogin | none | none | `~/.kube` (0 B) | none |
| kubent | none | none | none | none |
| kubernetes-cli | none | none | none | none |
| kubernetes-cli@1.35 | none | none | none | none |
| kubernetes-mcp-server | none | none | none | none |
| kubescape | none | none | none | none |
| kubeseal | none | none | none | none |
| kubeshark | none | none | none | none |
| kubetail | none | none | `~/.kubetail` (178 B)* | none |
| kubevela | `~/.vela` (0 B) | none | `~/.cache/kubebuilder-envtest` (0 B)<br>`~/.vela` (0 B) | none |
| kubevpn | `~/.kubevpn` (1 KB) | none | `~/.kubevpn` (1 KB)* | none |
| kubie | none | none | `~/.kube` (314 B)* | none |
| kubo | none | none | `~/.ipfs` (6 KB)* | none |
| kumactl | none | none | `~/.kumactl` (160 B) | none |
| kuna | none | none | `~/.cache/kuna` (16 MB)* | none |
| kustomize | none | none | none | none |
| kyverno | none | none | none | none |
| labctl | none | none | none | none |
| lacework-cli | `~/.config/lacework` (0 B) | none | `~/.config/lacework` (0 B)* | none |
| ladybug | `~/.lbdb` (0 B)<br>`~/history.txt` (0 B) | none | `~/.lbdb` (0 B) | none |
| lame | none | none | none | none |
| lammps | `~/log.lammps` (57 B) | `etc/openmpi-mca-params.conf` (3 KB)<br>`etc/openmpi-totalview.tcl` (1 KB)<br>`etc/pmix-mca-params.conf` (3 KB)<br>`etc/prte-default-hostfile` (2 KB)<br>`etc/prte-mca-params.conf` (3 KB)<br>`etc/prte.conf` (3 KB) | none | none |
| langgraph-cli | none | none | none | none |
| languagetool | `~/.config/LanguageTool` (0 B) | `etc/languagetool` (0 B) | none | `~/.java` |
| lastpass-cli | `~/.config/lpass` (0 B) | none | `~/.config/lpass` (0 B)*<br>`~/.lpass` (0 B) | none |
| latexdiff | none | none | none | none |
| latexindent | `~/indent.log` (2 KB) | none | none | none |
| latexml | `~/.lesshst` (20 B) | none | none | none |
| lavinmq | none | `etc/lavinmq` (604 B)<br>`var/lavinmq` (943 B) | none | none |
| lazy-tmux | none | none | none | none |
| lazydocker | `~/.config/lazydocker` (0 B) | none | none | none |
| lazygit | `~/.config/lazygit` (0 B)<br>`~/.local/state/lazygit` (0 B) | none | `~/.git` (27 KB)*<br>`~/.local/state/lazygit` (0 B)* | none |
| lazyjournal | none | none | none | none |
| lazymake | none | none | none | none |
| lazyrsync | none | none | none | none |
| lazysql | none | none | `~/.config/lazysql` (0 B)* | none |
| lazyssh | `~/.lazyssh` (160 B) | none | `~/.lazyssh` (0 B) | none |
| lc0 | none | none | none | none |
| lcov | none | none | none | none |
| ldapvi | `~/.ldapvi_history` (0 B) | none | none | none |
| ldcli | `~/.config/ldcli` (3 B) | none | `~/.config/ldcli` (75 B)* | none |
| ldid-procursus | none | none | none | none |
| ldid | none | `etc/openssl@3` (51 KB) | none | none |
| ldns | none | none | none | none |
| leaf-markdown-viewer | none | none | none | none |
| leaf | none | none | none | none |
| lefthook | none | none | `~/.git` (29 KB)* | none |
| legit | `~/.config/legit` (62 B) | none | `~/.config/legit` (62 B)*<br>`~/.git` (29 KB)* | none |
| lego | none | none | `~/.lego` (0 B)*<br>`~/.lego.yml` (129 B)* | none |
| leiningen | none | none | none | none |
| lemon | none | none | none | none |
| lensfun | `~/.local/share/lensfun` (5 MB) | `lib/python3.15/site-packages/lensfun` (4 KB) | `~/.local/share/lensfun` (5 MB)* | none |
| leptonica | none | none | none | none |
| lerna | none | none | `~/.git` (27 KB)<br>`~/.gitignore` (13 B) | none |
| less | none | none | none | none |
| lesspipe | none | none | none | none |
| leveldb | none | none | none | none |
| levelrail | none | none | none | none |
| lexicon | none | none | `~/.lexicon_tld_set` (551 KB) | none |
| lf | none | none | none | none |
| lfk | `~/.local/share/lfk` (304 B) | none | none | none |
| lft | none | none | none | none |
| lftp | `~/.config/lftp` (0 B)<br>`~/.local/share/lftp` (0 B) | none | `~/.config/lftp` (0 B)*<br>`~/.local/share/lftp` (144 B)* | none |
| lhasa | none | none | none | none |
| libaacs | `~/.config/aacs` (20 B) | none | none | none |
| libarchive | none | none | none | none |
| libassuan | none | none | none | none |
| libavif | none | none | none | none |
| libbladerf | `~/.config/Nuand` (0 B) | none | none | none |
| libbluray | none | none | none | none |
| libcap | none | none | none | none |
| libcdio-paranoia | none | none | none | none |
| libcdio | none | none | none | none |
| libcdr | none | none | none | none |
| libcec | none | none | none | none |
| libdap | none | none | none | none |
| libdatrie | none | none | none | none |
| libdeflate | none | none | none | none |
| libdnet | none | none | none | none |
| libevent | none | none | none | none |
| libewf | `~/image.E01` (3 KB) | none | none | none |
| libfaketime | none | none | none | none |
| libfido2 | none | none | none | none |
| libfreenect | `~/--help` (0 B) | none | none | none |
| libfuse | none | `etc/fuse.conf` (725 B)<br>`etc/init.d` (2 KB)<br>`etc/udev/rules.d/99-fuse3.rules` (28 B) | none | none |
| libgcrypt | none | none | none | none |
| libgeotiff | none | none | none | none |
| libgit2 | none | none | none | none |
| libgit2@1.8 | none | none | none | none |
| libgpg-error | none | none | none | none |
| libgphoto2 | none | none | none | none |
| libgsf | none | none | none | none |
| libheif | none | none | none | none |
| libidn | none | none | none | none |
| libidn2 | none | none | none | none |
| libimobiledevice | none | none | none | none |
| libiodbc | none | none | none | none |
| libirecovery | none | none | none | none |
| libjwt | none | none | none | none |
| libksba | none | none | none | none |
| liblinear | none | none | none | none |
| liblo | none | none | none | none |
| libmatio | none | none | none | none |
| libmaxminddb | none | none | none | none |
| libmemcached | none | none | none | none |
| libmikmod | none | none | none | none |
| libmtp | none | none | none | none |
| libnatpmp | none | none | none | none |
| libnfc | none | `etc/default` (530 B) | none | none |
| libnfs | none | none | none | none |
| libnice | none | none | none | none |
| libnotify | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | none | none |
| libopenmpt | none | none | none | none |
| libpaho-mqtt | none | none | none | none |
| libpcap | none | none | none | none |
| libplist | none | none | none | none |
| libpng | none | none | none | none |
| libpq | none | none | none | none |
| libpq@16 | none | none | none | none |
| libpq@17 | none | none | none | none |
| libproxy | none | none | none | none |
| libpsl | none | none | none | none |
| libpst | none | none | none | none |
| libraw | none | none | none | none |
| librcsc | none | none | none | none |
| librealsense | `~/.99-realsense-libusb.rules` (12 KB) | `etc/clang` (0 B) | none | none |
| libredwg | none | none | none | none |
| librespot | none | none | none | none |
| libressl | none | `etc/libressl` (2 KB) | none | none |
| librist | none | none | none | none |
| librsvg | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | none | none |
| librtlsdr | none | none | none | none |
| libsecret | none | none | none | none |
| libshout | none | none | none | none |
| libsixel | none | none | none | none |
| libsmi | none | none | none | none |
| libsndfile | none | none | none | none |
| libsolv | none | `etc/rpm` (0 B)<br>`var/lib/rpm` (240 KB) | none | none |
| libtasn1 | none | none | none | none |
| libtensorflow | none | none | none | none |
| libtiff | none | none | none | none |
| libtool | `~/ltmain.sh` (81 B) | none | none | none |
| libultrahdr | none | none | none | none |
| libusb-compat | none | none | none | none |
| libusbmuxd | none | none | none | none |
| libvirt | `~/.config/libvirt` (0 B) | `etc/libnl` (3 KB)<br>`etc/libvirt` (206 KB)<br>`etc/logrotate.d` (3 KB)<br>`etc/sasl2` (2 KB)<br>`etc/ssh` (228 B)<br>`var/cache/libvirt` (0 B)<br>`var/lib/libvirt` (0 B)<br>`var/log/libvirt` (0 B)<br>`var/log/swtpm` (0 B)<br>`var/run/libvirt` (0 B) | none | none |
| libvisio | none | none | none | none |
| libvmaf | none | none | none | none |
| libvterm | none | none | none | none |
| libwmf | none | none | none | none |
| libxc | none | none | none | none |
| libxkbcommon | none | none | none | none |
| libxml2 | none | none | none | none |
| libxmlb | none | none | none | none |
| libxmlsec1 | none | none | none | none |
| libxpm | none | none | none | none |
| libxslt | none | none | none | none |
| libzip | none | none | none | none |
| license-eye | none | none | none | none |
| licensed | none | none | `~/.licensed.yml` (30 B)* | none |
| lightcraft-cli | none | none | none | none |
| lightgbm | none | none | none | none |
| lighthouse | none | none | `~/.lighthouse` (4 MB) | none |
| lighttpd | none | `etc/lighttpd` (95 KB)<br>`var/lighttpd` (0 B)<br>`var/log/lighttpd` (0 B)<br>`var/www` (0 B) | none | none |
| likec4 | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | `~/.config/likec4-nodejs` (42 B) | none |
| lilypond | none | `var/cache/fontconfig/04a145bc3a08579a624d5e4e3b290671-le64.cache-10` (108 KB)<br>`var/cache/fontconfig/04a145bc3a08579a624d5e4e3b290671-le64.cache-11` (108 KB)<br>`var/cache/fontconfig/04a145bc3a08579a624d5e4e3b290671-le64.cache-12` (108 KB)<br>`var/cache/fontconfig/04a145bc3a08579a624d5e4e3b290671-le64.cache-9` (108 KB)<br>`var/cache/fontconfig/a6341800d209075be1c6fe6beeef3999-le64.cache-10` (46 B)<br>`var/cache/fontconfig/a6341800d209075be1c6fe6beeef3999-le64.cache-11` (46 B)<br>`var/cache/fontconfig/a6341800d209075be1c6fe6beeef3999-le64.cache-12` (61 KB)<br>`var/cache/fontconfig/a6341800d209075be1c6fe6beeef3999-le64.cache-9` (46 B) | none | `~/.cache/fontconfig` |
| lima | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| limine | none | none | none | none |
| linecast | none | none | `~/.cache/linecast` (0 B)* | none |
| linkerd | none | none | none | none |
| links | `~/.links` (776 B) | none | `~/.links` (0 B) | none |
| linode-cli | none | none | none | none |
| liquibase | none | none | none | none |
| liquidctl | none | none | none | none |
| lisette | none | none | `~/.lisette` (115 KB) | none |
| lit | none | `lib/python3.15/site-packages/lit` (331 KB) | `~/.lit_test_times.txt` (23 B) | none |
| litecli | `~/.config/io.datasette.llm` (0 B)<br>`~/.config/litecli` (5 KB) | none | `~/.config/io.datasette.llm` (0 B)<br>`~/.config/litecli` (873 B)* | none |
| little-cms2 | none | none | none | none |
| livekit-cli | `~/.livekit` (1 KB) | none | none | none |
| livekit | none | none | none | none |
| lizard-analyzer | none | none | none | none |
| lizard | none | none | none | none |
| lla | `~/.config/lla` (6 KB) | none | `~/.config/lla` (13 KB)* | none |
| llama.cpp | none | none | `~/.cache/huggingface` (25 MB) | none |
| lld | none | `etc/clang` (0 B) | none | none |
| lldb | `~/.cache/lldb` (0 B)<br>`~/.lldb` (0 B) | `etc/clang` (0 B) | `~/.cache/lldb` (0 B)* | none |
| lldpd | none | `etc/lldpd.d` (342 B)<br>`var/run/lldpd.pid` (4 B)<br>`var/run/lldpd.socket` (0 B)<br>`var/run/lldpd.socket.lock` (0 B) | none | none |
| llm | `~/.config/io.datasette.llm` (272 KB) | none | `~/.config/io.datasette.llm` (272 KB) | none |
| llmfit | `~/.local/share/llmfit` (3 B) | none | none | none |
| llvm | none | `etc/clang` (0 B) | none | none |
| llvm@15 | none | none | none | none |
| llvm@16 | none | `etc/openssl@3` (51 KB) | none | none |
| llvm@17 | none | none | none | none |
| llvm@18 | none | none | none | none |
| llvm@19 | none | none | none | none |
| llvm@20 | none | none | none | none |
| llvm@21 | none | none | none | none |
| llvm@22 | none | `etc/clang` (0 B) | none | none |
| lmdb | none | none | none | none |
| lnav | `~/.config/lnav` (387 KB) | none | `~/.lnav` (387 KB) | none |
| loc | none | none | none | none |
| localai | `~/backends` (0 B)<br>`~/cache` (4 MB)<br>`~/configuration` (0 B)<br>`~/data` (383 KB)<br>`~/models` (146 B) | none | `~/.cache/goimports` (0 B) | none |
| localsend-cli | `~/.config/localsend-cli` (3 KB) | none | none | none |
| localstack | none | none | `~/.cache/localstack` (0 B)*<br>`~/.cache/localstack-cli` (34 B)<br>`~/.cache/plux` (1 KB)* | none |
| lockrun | none | none | none | none |
| locust | none | none | none | none |
| logcli | none | none | none | none |
| logdy | none | none | none | none |
| logrotate | none | `etc/logrotate.conf` (519 B)<br>`etc/logrotate.d` (0 B)<br>`var/lib/logrotate.status` (29 B) | none | none |
| logstash | none | `etc/logstash` (38 KB) | none | none |
| loki | none | `etc/loki-local-config.yaml` (2 KB)<br>`var/loki` (32 B) | none | none |
| lolcat | none | none | none | none |
| lovable-oj | none | none | none | none |
| lowdown | none | none | none | none |
| lrzip | none | none | none | none |
| lrzsz | none | none | none | none |
| ls-lint | none | none | none | none |
| lsd | none | none | none | none |
| lsdvd | none | none | none | none |
| lsof | none | none | none | none |
| lsoff | none | none | none | none |
| lspmux | none | none | none | none |
| ltex-ls-plus | none | none | none | none |
| lua-language-server | none | none | `~/.cache/lua-language-server` (914 B)* | none |
| lua | none | none | none | none |
| lua@5.4 | none | none | none | none |
| luacheck | none | none | none | none |
| luajit-openresty | none | none | none | none |
| luajit | none | none | none | none |
| luarocks | none | `etc/luarocks` (364 B) | none | none |
| luau | none | none | none | none |
| lune | `~/.lune_history` (0 B) | none | none | none |
| luvit | none | none | none | none |
| lux | none | none | none | none |
| lv | none | none | none | none |
| lxc | none | none | `~/.config/lxc` (88 B)* | none |
| lychee | none | none | none | none |
| lynis | `~/lynis-report.dat` (0 B)<br>`~/lynis.log` (336 B) | none | none | none |
| lynx | none | none | none | none |
| lz4 | none | none | none | none |
| lzfse | none | none | none | none |
| lzip | none | none | none | none |
| lzop | none | none | none | none |
| m4 | none | none | none | none |
| m68k-elf-binutils | `~/a.out` (444 B) | none | none | none |
| m68k-elf-gcc | none | none | none | none |
| mac-cleanup-py | `~/.mac_cleanup_py` (0 B) | none | none | none |
| mac | none | none | none | none |
| macchina | none | none | none | none |
| mackup | none | none | none | none |
| mafft | none | none | none | none |
| mage | none | none | none | none |
| magic-wormhole | none | none | none | none |
| magika | none | none | none | none |
| mago | none | none | none | none |
| maigret | `~/.maigret` (10 MB) | none | none | none |
| mailpit | none | none | none | none |
| mailutils | none | none | none | none |
| make | none | none | none | none |
| makedepend | none | none | none | none |
| makensis | none | none | none | none |
| makepkg | none | `etc/makepkg.conf` (6 KB)<br>`etc/makepkg.conf.d` (1 KB)<br>`etc/makepkg.d` (0 B)<br>`etc/pacman.conf` (2 KB)<br>`var/cache/pacman` (0 B)<br>`var/lib/pacman` (2 B) | none | none |
| maki | `~/.config/maki` (0 B)<br>`~/.local/logs` (4 KB)<br>`~/.local/share/maki` (0 B)<br>`~/.local/state/maki` (0 B) | none | `~/.config/maki` (0 B)*<br>`~/.local/logs` (0 B)<br>`~/.local/share/maki` (0 B)*<br>`~/.local/state/maki` (0 B)* | none |
| malcontent | none | none | `~/.cache/malcontent` (36 MB)* | none |
| mame | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | `~/.config/pulse` |
| man2html | none | none | none | none |
| mani | none | none | none | none |
| mariadb-connector-c | none | none | none | none |
| mariadb | none | `etc/groonga` (404 B)<br>`etc/init.d` (12 KB)<br>`etc/logrotate.d` (2 KB)<br>`etc/mariadb` (218 B)<br>`etc/mecabrc` (311 B)<br>`etc/security` (0 B)<br>`var/mariadb` (143 MB) | none | none |
| mariadb@10.11 | none | `etc/groonga` (404 B)<br>`etc/init.d` (13 KB)<br>`etc/logrotate.d` (2 KB)<br>`etc/mecabrc` (311 B)<br>`etc/my.cnf` (219 B)<br>`etc/my.cnf.d` (0 B)<br>`etc/my.cnf.default` (113 B)<br>`etc/security` (0 B)<br>`var/mysql` (113 MB) | none | none |
| mariadb@10.6 | none | `etc/groonga` (404 B)<br>`etc/logrotate.d` (1 KB)<br>`etc/mecabrc` (311 B)<br>`etc/security` (0 B)<br>`var/mysql` (112 MB) | none | none |
| mariadb@11.4 | none | `etc/groonga` (404 B)<br>`etc/init.d` (13 KB)<br>`etc/logrotate.d` (2 KB)<br>`etc/mecabrc` (311 B)<br>`etc/my.cnf` (219 B)<br>`etc/my.cnf.d` (0 B)<br>`etc/my.cnf.default` (113 B)<br>`etc/security` (0 B)<br>`var/mysql` (143 MB) | none | none |
| mariadb@11.8 | none | `etc/groonga` (404 B)<br>`etc/init.d` (13 KB)<br>`etc/logrotate.d` (2 KB)<br>`etc/mecabrc` (311 B)<br>`etc/my.cnf` (219 B)<br>`etc/my.cnf.d` (0 B)<br>`etc/my.cnf.default` (113 B)<br>`etc/security` (0 B)<br>`var/mysql` (143 MB) | none | none |
| mariadb@12.3 | none | `etc/groonga` (404 B)<br>`etc/init.d` (13 KB)<br>`etc/logrotate.d` (2 KB)<br>`etc/mecabrc` (311 B)<br>`etc/my.cnf` (219 B)<br>`etc/my.cnf.d` (0 B)<br>`etc/my.cnf.default` (113 B)<br>`etc/security` (0 B)<br>`var/mysql` (143 MB) | none | none |
| mark | none | none | none | none |
| markdown-oxide | none | none | none | none |
| markdown | none | none | none | none |
| markdownlint-cli | none | none | none | none |
| markdownlint-cli2 | none | none | none | none |
| marked | none | none | none | none |
| marksman | none | none | none | none |
| marp-cli | none | none | none | none |
| martin | none | none | none | none |
| mask | none | none | none | none |
| masscan | none | none | none | none |
| massdns | none | `etc/lists` (1 MB)<br>`etc/scripts` (33 KB) | none | none |
| maven | none | none | `~/.m2` (1 KB) | none |
| mawk | none | none | none | none |
| maxima | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | `~/.maxima` (873 KB) | none |
| mbedtls | none | none | none | none |
| mbedtls@3 | none | none | none | none |
| mbpoll | none | none | none | none |
| mbt | none | none | none | none |
| mcap | none | none | none | none |
| mcat | none | none | none | none |
| mcfly | none | none | none | none |
| mcp-atlassian | none | none | none | none |
| mcp-grafana | none | none | none | none |
| mcp-inspector | none | none | none | none |
| mcp-proxy | none | none | none | none |
| mcp-publisher | none | none | none | none |
| mcp-remote | none | none | `~/.mcp-auth` (0 B) | none |
| mcp-server-kubernetes | none | none | none | none |
| mcp-toolbox | none | none | `~/.cache/snowflake` (0 B) | none |
| mcpc | `~/.mcpc` (40 B) | none | `~/.mcpc` (40 B)* | none |
| mcpm | `~/.config/mcpm` (4 B)<br>`~/.local/share/mcpm` (0 B) | none | `~/.config/mcpm` (4 B)*<br>`~/.local/share/mcpm` (0 B)* | none |
| mcpsnoop | `~/.local/state/mcpsnoop` (0 B) | none | none | none |
| md-tui | none | none | `~/.cache/mdt` (13 B)* | none |
| md2pdf | none | none | none | none |
| md4c | none | none | none | none |
| md5deep | none | none | none | none |
| md5sha1sum | none | none | none | none |
| mdbook | none | none | none | none |
| mdbtools | none | `etc/ODBCDataSources` (0 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B) | none | none |
| mdcat | none | none | none | none |
| mddog | none | none | none | none |
| mdf2iso | none | none | none | none |
| mdless | `~/.config/mdless` (359 B) | none | `~/.config/mdless` (2 KB)* | none |
| mdp | none | none | none | none |
| mdq | none | none | none | none |
| mdv | none | none | none | none |
| mecab | none | `etc/mecabrc` (311 B)<br>`lib/mecab` (0 B) | none | none |
| media-info | none | none | none | none |
| mediamtx | `~/auto.crt` (489 B)<br>`~/auto.key` (227 B) | `auto.crt` (489 B)<br>`auto.key` (227 B)<br>`etc/mediamtx` (39 KB) | none | none |
| megatools | none | none | none | none |
| meilisearch | `~/.config/Meilisearch` (72 B)<br>`~/data.ms` (144 KB)<br>`~/dumps` (0 B) | `var/dumps` (0 B)<br>`var/meilisearch` (144 KB) | `~/.config/Meilisearch` (36 B)* | none |
| melange | none | none | none | none |
| memcached | none | none | none | none |
| memex | `~/.memex` (247 KB)<br>`~/.memex.ingest.lock` (0 B) | none | `~/.index.ingest.lock` (0 B)<br>`~/.memex` (65 B) | none |
| memtester | none | none | none | none |
| memtier_benchmark | none | none | none | none |
| meow | none | none | none | none |
| mercurial | `~/.lesshst` (20 B) | `etc/mercurial` (26 B)<br>`lib/python3.15/site-packages/hgdemandimport` (11 KB)<br>`lib/python3.15/site-packages/mercurial` (7 MB) | `~/.hg` (1 KB) | none |
| mercury-cli | none | none | none | none |
| mergiraf | none | none | none | none |
| mermaid-cli | none | none | none | none |
| merman-cli | none | none | none | none |
| mesa | none | `etc/clang` (0 B) | none | none |
| mesheryctl | `~/.meshery` (238 B) | none | `~/.meshery` (238 B) | none |
| meson | none | `lib/python3.15/site-packages/mesonbuild` (3 MB) | none | none |
| meta-package-manager | none | none | `~/.cpan` (5 KB)<br>`~/.local/state/gh` (36 B) | none |
| metabase | none | `var/metabase` (0 B) | none | none |
| metals | none | none | none | none |
| metis | none | none | none | none |
| micasa | `~/.local/share/micasa` (2 MB) | none | none | none |
| micro | `~/.config/micro` (2 B) | none | none | none |
| micromamba | none | `etc/rpm` (0 B)<br>`var/lib/rpm` (240 KB) | `~/.cache/conda` (1 MB)*<br>`~/.conda` (56 B)<br>`~/.mamba` (0 B) | none |
| micronaut | none | none | none | none |
| micropython | `~/.micropython.history` (0 B) | none | none | none |
| microsocks | none | none | none | none |
| midnight-commander | `~/.config/mc` (0 B)<br>`~/.local/share/mc` (0 B) | none | none | none |
| mihomo | `~/.config/mihomo` (16 KB) | `etc/mihomo` (16 KB) | none | none |
| mill | `~/out` (2 KB) | none | none | none |
| miller | none | none | none | none |
| mimirtool | none | none | none | none |
| mimo-code | `~/.config/mimocode` (0 B)<br>`~/.local/share/mimocode` (491 KB)<br>`~/.local/state/mimocode` (0 B) | none | `~/.cache/mimocode` (2 B)*<br>`~/.config/mimocode` (159 B)*<br>`~/.local/share/mimocode` (402 KB)*<br>`~/.local/state/mimocode` (0 B)* | none |
| mingw-w64 | `~/a.out` (288 B) | none | none | none |
| minicom | none | none | none | none |
| minidlna | none | none | `~/.config/minidlna` (76 KB)* | none |
| minify | none | none | none | none |
| minijinja-cli | none | none | none | none |
| minikube | none | none | `~/.minikube` (421 B)* | none |
| minimal-racket | none | `etc/racket` (1 KB) | none | none |
| minimap2 | none | none | none | none |
| minio-mc | `~/.mc` (763 B) | none | `~/.mc` (763 B) | none |
| minio | `~/.minio` (0 B) | `etc/minio` (0 B)<br>`var/minio` (11 KB) | none | none |
| minipro | none | none | none | none |
| miniserve | none | none | none | none |
| minisign | none | none | `~/.minisign` (263 B)* | none |
| miniupnpc | none | none | none | none |
| mint | none | none | none | none |
| mise | none | none | `~/.cache/mise` (70 MB)*<br>`~/.config/go` (16 KB)*<br>`~/.config/mise` (52 B)*<br>`~/.local/share/mise` (227 MB)*<br>`~/.local/state/mise` (63 B)* | none |
| mistral-vibe | `~/.vibe` (40 B) | none | none | none |
| mit-scheme | none | none | none | none |
| mitos | `~/.config/mitos` (0 B) | none | `~/.cache/mitos` (0 B)*<br>`~/.config/mitos` (0 B)* | none |
| mkbrr | none | none | none | none |
| mkcert | none | none | none | none |
| mkdocs-material | none | none | none | none |
| mkdocs | none | none | none | none |
| mktorrent | none | none | none | none |
| mkvtoolnix | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| mmctl | none | none | none | none |
| mmdbctl | none | none | none | none |
| mmseqs2 | none | `etc/wgetrc` (5 KB) | none | none |
| mob | none | none | none | none |
| mockery | none | none | `~/.cache/goimports` (0 B)<br>`~/.mockery.yaml` (82 B)* | none |
| mockolo | none | none | none | none |
| mockserver | none | `var/log/mockserver` (0 B) | none | none |
| modal | none | none | `~/.modal.toml` (29 B) | none |
| models | `~/.local/state/gh` (36 B) | none | none | none |
| modules | `~/.profile` (923 B)<br>`~/.profile.old` (807 B) | none | none | none |
| mold | none | none | none | none |
| molecule | none | none | `~/.ansible` (3 KB)* | none |
| mongo-c-driver | none | none | none | none |
| mongocli | none | none | `~/.config/mongocli` (139 B)* | none |
| mongodb-atlas-cli | `~/.config/atlascli` (157 B)<br>`~/.local/state/gh` (36 B) | none | `~/.config/atlascli` (157 B)*<br>`~/.local/state/gh` (36 B) | none |
| mongoose | none | none | none | none |
| mongosh | `~/.mongodb` (8 KB) | none | `~/.mongodb` (35 KB)* | none |
| monit | `~/.monit.id` (32 B)<br>`~/.monit.state` (408 B) | `etc/monitrc` (13 KB)<br>`etc/security` (0 B) | none | none |
| mono | none | none | none | none |
| monolith | none | none | none | none |
| moon | none | none | `~/.gitignore` (33 B)<br>`~/.moon` (554 B)* | none |
| moor | none | none | none | none |
| moreutils | none | none | none | none |
| morphe | none | `var/morphe` (0 B) | none | `~/.java` |
| mosh | none | none | none | none |
| mosquitto | none | `var/mosquitto` (0 B) | none | none |
| most | none | none | none | none |
| moto | none | none | none | none |
| mozjpeg | none | none | none | none |
| mp3gain | none | none | none | none |
| mp4ff | none | none | none | none |
| mp4v2 | none | none | none | none |
| mpc | none | none | none | none |
| mpd | none | `etc/mpd` (13 KB)<br>`etc/security` (514 B) | none | `~/.config/pulse` |
| mpg123 | none | none | none | none |
| mpich | none | none | none | none |
| mplayer | `~/.mplayer` (44 B) | none | `~/.mplayer` (44 B)* | none |
| mpremote | none | none | none | none |
| mpv | `~/.config/mpv` (0 B) | `etc/clang` (0 B)<br>`etc/security` (514 B) | `~/.config/mpv` (0 B)* | `~/.config/pulse` |
| mq | `~/.config/mq` (0 B) | none | none | none |
| mqttui | none | none | none | none |
| mr | none | none | `~/.mrconfig` (166 B) | none |
| mrbayes | none | `etc/openmpi-mca-params.conf` (3 KB)<br>`etc/openmpi-totalview.tcl` (1 KB)<br>`etc/pmix-mca-params.conf` (3 KB)<br>`etc/prte-default-hostfile` (2 KB)<br>`etc/prte-mca-params.conf` (3 KB)<br>`etc/prte.conf` (3 KB) | none | none |
| mruby | none | none | none | none |
| msedit | none | none | none | none |
| msgvault | none | none | `~/.duckdb` (51 MB) | none |
| msitools | none | none | none | none |
| msmtp | none | none | none | none |
| msolve | none | none | none | none |
| mtools | none | none | none | none |
| mtr | none | none | none | none |
| muffet | none | none | none | none |
| mujs | none | none | none | none |
| multimarkdown | none | none | none | none |
| multitail | none | `etc/multitail.conf` (54 KB) | none | none |
| mupdf-tools | none | none | none | none |
| mupdf | none | `etc/clang` (0 B) | none | none |
| murex | `~/.murex_modules` (22 B)<br>`~/.murex_preload` (259 B)<br>`~/.murex_profile` (0 B) | none | none | none |
| mutt | none | none | none | none |
| mvnvm | `~/.mvnvm` (0 B) | none | `~/.mvnvm` (19 MB) | none |
| mx | `~/.mx` (253 MB) | none | `~/.clang-format` (2 KB)<br>`~/.devcontainer` (1 KB)<br>`~/.gitattributes` (99 B)<br>`~/.github` (61 KB)<br>`~/.gitignore` (685 B)<br>`~/.mx` (0 B)<br>`~/.mx_vcs_root` (0 B) | none |
| mycli | `~/.config/io.datasette.llm` (0 B)<br>`~/.mycli.log` (2 KB)<br>`~/.myclirc` (25 KB) | none | none | none |
| mydumper | `~/export-20261223-042751` (0 B) | `etc/mydumper.cnf` (3 KB) | none | none |
| mypy | `~/build` (251 B)<br>`~/out` (0 B) | none | `~/.mypy_cache` (2 MB) | none |
| mysql-client | none | none | none | none |
| mysql-client@8.0 | none | `etc/openssl@3` (51 KB) | none | none |
| mysql-client@8.4 | none | none | none | none |
| mysql | none | `var/mysql` (187 MB) | none | none |
| mysql@8.0 | none | `etc/my.cnf` (145 B)<br>`etc/openssl@3` (51 KB)<br>`var/mysql` (179 MB) | none | none |
| mysql@8.4 | none | `etc/my.cnf` (145 B)<br>`var/mysql` (188 MB) | none | none |
| mysql@9.7 | none | `etc/my.cnf` (145 B)<br>`var/mysql` (188 MB) | none | none |
| mysqltuner | none | none | none | none |
| n | none | none | none | none |
| n8n-mcp | none | none | `~/.n8n-mcp` (165 B)* | none |
| naabu | `~/.config/naabu` (6 KB)<br>`~/.config/uncover` (219 B) | none | `~/.config/naabu` (6 KB)*<br>`~/.config/uncover` (219 B) | none |
| naga-cli | none | none | none | none |
| nak | `~/.config/nak` (2 GB) | none | `~/.config/nak` (2 GB)* | none |
| nano | none | `etc/nanorc` (10 KB) | none | none |
| nanopb | none | none | none | none |
| nasm | none | none | none | none |
| nats-server | none | none | none | none |
| nats | `~/.local/share/nats` (0 B) | none | none | none |
| nauty | none | none | none | none |
| navi | none | none | none | none |
| navidrome | `~/cache` (0 B)<br>`~/navidrome.db` (728 KB)<br>`~/plugins` (0 B) | none | none | none |
| nbdime | none | none | none | none |
| nbsdgames | none | none | none | none |
| ncdu | none | none | none | none |
| ncftp | `~/.ncftp` (5 KB) | none | none | none |
| ncmdump | none | none | none | none |
| ncnn | none | none | none | none |
| nco | none | `share/info/dir` (8 KB) | none | none |
| ncrack | none | none | none | none |
| ncspot | `~/.config/ncspot` (177 B) | none | none | none |
| ncurses | none | none | none | none |
| nebula | none | none | none | none |
| neo4j-mcp | none | none | none | none |
| neo4j | none | `var/log/neo4j` (0 B)<br>`var/neo4j` (0 B) | none | none |
| neocmakelsp | none | none | none | none |
| neomutt | none | `etc/neomuttrc` (205 KB) | none | none |
| neon | none | none | none | none |
| neonctl | `~/.config/neon` (37 B) | none | `~/.config/neon` (37 B)* | none |
| neovide | `~/.local/share/nvim` (0 B)<br>`~/.local/state/nvim` (84 B) | `etc/clang` (0 B)<br>`share/applications` (840 B) | `~/.local/share/neovide` (127 B)*<br>`~/.local/state/nvim` (93 B)* | `~/.cache/mesa_shader_cache` |
| neovim-remote | `~/.local/share/nvim` (0 B)<br>`~/.local/state/nvim` (177 B) | none | `~/.local/state/nvim` (0 B)* | none |
| neovim | `~/.local/share/nvim` (0 B)<br>`~/.local/state/nvim` (177 B) | none | `~/.local/state/nvim` (0 B)* | none |
| nerdctl | `~/.local/share/nerdctl` (0 B) | none | `~/.local/share/nerdctl` (0 B)* | none |
| nerdfetch | none | none | none | none |
| nerdlog | none | none | none | none |
| net-snmp | none | `var/db` (0 B) | none | none |
| netbird | none | none | none | none |
| netcat | none | none | none | none |
| netcdf-fortran | none | none | none | none |
| netcdf | none | none | none | none |
| netdata | none | `etc/default` (84 B)<br>`etc/init.d` (2 KB)<br>`etc/logrotate.d` (261 B)<br>`etc/netdata` (11 KB)<br>`var/cache/netdata` (6 MB)<br>`var/lib/netdata` (6 KB)<br>`var/log/netdata` (168 KB)<br>`var/netdata` (0 B)<br>`var/run/netdata` (0 B) | none | none |
| nethack | none | `share/nethack` (0 B) | none | none |
| nethogs | none | none | none | none |
| netpbm | none | none | none | none |
| netscanner | `~/.local/share/netscanner` (124 B)<br>`~/.netscanner` (0 B) | none | `~/.local/share/netscanner` (124 B)*<br>`~/.netscanner` (0 B) | none |
| nettle | none | none | none | none |
| netwatch | `~/.config/netwatch` (0 B)<br>`~/.local/state/netwatch` (223 B) | none | `~/.cache/netwatch` (1 KB)*<br>`~/.config/netwatch` (0 B)*<br>`~/.local/state/netwatch` (163 B)* | none |
| network-doctor | `~/.config/netdoc` (72 B) | none | none | none |
| newman | none | none | none | none |
| newrelic-cli | none | none | none | none |
| newrelic-infra-agent | none | `etc/newrelic-infra` (0 B) | none | none |
| newsboat | `~/.newsboat` (56 KB) | none | `~/.newsboat` (56 KB) | none |
| newt | none | none | none | none |
| nextdns | none | none | none | none |
| nextflow | `~/.nextflow` (0 B) | none | `~/.nextflow` (814 B)*<br>`~/.nextflow.log` (7 KB) | none |
| nexttrace | none | none | none | none |
| nfpm | none | none | none | none |
| nghttp2 | none | none | none | none |
| nginx | none | `etc/nginx` (31 KB)<br>`var/log/nginx` (0 B)<br>`var/run/nginx` (0 B)<br>`var/www` (1 KB) | none | none |
| ngrep | none | none | none | none |
| ngspice | none | none | none | none |
| ni | none | none | none | none |
| nift | none | none | `~/.gitignore` (12 B)<br>`~/.nift` (1 KB) | none |
| nikto | none | `etc/nikto.conf` (4 KB)<br>`var/nikto` (1 MB) | none | none |
| nim | `~/.nimble` (39 B) | none | `~/.cache/nim` (376 KB)*<br>`~/.nimble` (10 KB)* | none |
| ninja | none | none | none | none |
| nixfmt | none | none | none | none |
| nixpacks | none | none | none | none |
| nkf | none | none | none | none |
| nload | none | none | none | none |
| nmail | `~/.config/nmail` (1 KB) | none | `~/.nmail` (322 B)* | none |
| nmap | none | `lib/python3.15/site-packages/__pycache__` (85 KB) | none | none |
| nmrpflash | none | `etc/libnl` (3 KB) | none | none |
| nng | none | none | none | none |
| nnn | `~/.config/nnn` (0 B) | none | none | none |
| node-build | none | none | none | none |
| node-red | `~/.node-red` (43 KB) | `var/node-red` (43 KB) | `~/.config.nodes.json` (17 KB)<br>`~/.config.runtime.json` (133 B)<br>`~/.config.runtime.json.backup` (40 B) | none |
| node-sass | none | none | none | none |
| node | `~/.node_repl_history` (0 B)<br>`~/.npm` (3 KB) | `etc/ca-certificates` (169 KB)<br>`etc/openssl@4` (51 KB)<br>`lib/node_modules` (12 MB)<br>`libexec` (0 B)<br>`share/man` (5 KB) | none | none |
| node@22 | none | `etc/openssl@3` (51 KB) | none | none |
| node@24 | `~/.node_repl_history` (0 B)<br>`~/.npm` (3 KB) | none | none | none |
| node_exporter | none | `etc/node_exporter.args` (0 B) | none | none |
| nodebrew | none | none | none | none |
| nodeenv | none | none | none | none |
| nodenv | none | none | `~/.nodenv` (446 B) | none |
| nogon | `~/.config/nogon` (542 B) | `var/hister` (168 KB) | none | none |
| noir | none | none | `~/.config/noir` (5 KB)* | none |
| nono | none | none | none | none |
| noodle | none | none | `~/.config/noodle` (143 B)* | none |
| notcurses | none | none | none | none |
| notion-mcp-server | none | none | none | none |
| nova-fairwinds | none | none | none | none |
| nox | none | none | none | none |
| npm-check-updates | `~/.config/configstore` (55 B) | none | `~/.config/configstore` (55 B) | none |
| npq | `~/.npm` (1 KB) | none | `~/.local/share/sigstore-js` (21 KB) | none |
| nsnake | `~/.local/share/nsnake` (0 B) | none | `~/.local/share/nsnake` (0 B)* | none |
| nspr | none | none | none | none |
| nss | none | none | none | none |
| ntfs-3g | none | none | none | none |
| ntfy | none | none | none | none |
| ntp | `~/ntpkey_RSA-MD5cert_25acf9de1776.4006996587` (570 B)<br>`~/ntpkey_RSAhost_25acf9de1776.4006996587` (753 B)<br>`~/ntpkey_cert_25acf9de1776` (42 B)<br>`~/ntpkey_host_25acf9de1776` (38 B) | `etc/openssl@3` (51 KB) | none | none |
| nub | none | none | `~/.cache/nub` (10 MB)*<br>`~/.npmrc` (36 B) | none |
| nuclei | `~/.config/nuclei` (19 KB)<br>`~/.config/uncover` (219 B)<br>`~/nuclei-templates` (0 B) | none | `~/.cache/nuclei` (0 B)*<br>`~/.config/nuclei` (17 KB)*<br>`~/.config/uncover` (219 B) | none |
| nuget | `~/.config/NuGet` (205 B)<br>`~/.local/share/NuGet` (0 B) | none | `~/.config/NuGet` (205 B)*<br>`~/.local/share/NuGet` (9 KB)* | none |
| nuitka | `~/Python-3.11.9` (92 MB)<br>`~/Python-3.11.9.tar.xz` (19 MB) | none | `~/.cache/Nuitka` (3 MB)* | none |
| numbat | `~/.local/share/numbat` (0 B) | none | none | none |
| numpy | none | `lib/python3.15/site-packages/numpy` (2 MB) | none | none |
| nushell | `~/.config/nushell` (1 KB) | none | none | none |
| nut | none | `etc/nut` (70 KB)<br>`var/state` (0 B) | none | none |
| nvtop | none | none | none | none |
| nx | `~/.npm` (14 MB)<br>`~/.nx` (14 MB) | none | `~/.nx` (180 KB) | none |
| nyancat | none | none | none | none |
| oasdiff | none | none | none | none |
| oath-toolkit | none | none | none | none |
| oauth2_proxy | none | `etc/oauth2-proxy` (4 KB) | none | none |
| oauth2c | none | none | none | none |
| oauth2l | none | none | none | none |
| obfs4proxy | none | none | none | none |
| obscura | none | none | none | none |
| ocaml-findlib | none | `etc/findlib.conf` (183 B) | none | none |
| ocaml | `~/a.out` (49 KB) | none | none | none |
| ocamlbuild | `~/_build` (106 B) | none | none | none |
| oci-cli | none | none | none | none |
| ocicl | `~/.local/share/ocicl` (0 B) | none | `~/.cache/common-lisp` (2 MB)<br>`~/.local/share/ocicl` (2 MB)* | none |
| ocm | none | none | none | none |
| ocproxy | none | none | none | none |
| ocrmypdf | none | none | none | none |
| octomap | `~/--help.wrl` (66 B) | none | none | none |
| odin | none | `etc/clang` (0 B) | none | none |
| odinfmt | none | none | none | none |
| officecli | `~/.officecli` (196 B) | none | `~/.officecli` (192 B) | none |
| offlineimap | none | `etc/offlineimap.conf` (54 KB)<br>`etc/offlineimap.conf.minimal` (323 B) | none | none |
| oh-my-agent | `~/.agents` (0 B) | none | `~/.agents` (414 B)* | none |
| oh-my-posh | none | none | `~/.cache/oh-my-posh` (14 KB)* | none |
| oha | none | none | none | none |
| okta-aws-cli | none | none | none | none |
| okta-awscli | none | none | none | none |
| okteto | `~/.okteto` (102 B) | none | `~/.okteto` (102 B) | none |
| ollama | `~/.ollama` (2 KB) | none | `~/.ollama` (2 KB) | none |
| ols | none | none | none | none |
| onefetch | none | none | `~/.git` (27 KB)* | none |
| oniguruma | none | none | none | none |
| ooniprobe | none | `etc/tor` (12 KB)<br>`var/ooniprobe` (0 B) | none | none |
| opa | none | none | none | none |
| opam | none | none | `~/.bashrc` (426 B)<br>`~/.opam` (25 MB)* | none |
| open-babel | none | none | none | none |
| open-code-review | none | none | `~/.git` (27 KB)* | none |
| open-image-denoise | none | none | none | none |
| open-mpi | none | `etc/openmpi-mca-params.conf` (3 KB)<br>`etc/openmpi-totalview.tcl` (1 KB)<br>`etc/pmix-mca-params.conf` (3 KB)<br>`etc/prte-default-hostfile` (2 KB)<br>`etc/prte-mca-params.conf` (3 KB)<br>`etc/prte.conf` (3 KB) | none | none |
| open-ocd | none | none | none | none |
| openai-whisper | none | `etc/clang` (0 B) | none | none |
| openal-soft | none | none | none | `~/.config/pulse` |
| openapi-generator | none | none | `~/.github` (906 B)<br>`~/.gitignore` (808 B)<br>`~/.gitlab-ci.yml` (715 B)<br>`~/.openapi-generator` (532 B)<br>`~/.openapi-generator-ignore` (1 KB)<br>`~/.travis.yml` (432 B) | none |
| openapi | none | none | none | none |
| openbao | `~/.vault-token` (26 B) | none | `~/.vault-token` (26 B) | none |
| opencascade | none | `etc/clang` (0 B) | none | none |
| opencc | none | none | none | none |
| openclaw-cli | `~/.openclaw` (220 B) | none | `~/.openclaw` (21 KB) | none |
| opencode | `~/.config/opencode` (64 B)<br>`~/.local/share/opencode` (1 MB)<br>`~/.local/share/opentui` (0 B)<br>`~/.local/state/opencode` (16 B) | none | `~/.cache/opencode` (0 B)*<br>`~/.config/opencode` (0 B)*<br>`~/.local/share/opencode` (412 KB)*<br>`~/.local/state/opencode` (0 B)* | none |
| openconnect | none | `etc/vpnc` (39 KB) | none | none |
| opencrabs | `~/.opencrabs` (676 KB) | none | `~/.opencrabs` (139 KB)* | none |
| opendht | none | none | none | none |
| openexr | none | none | none | none |
| openfga | none | none | none | none |
| openfortivpn | none | `etc/openfortivpn` (154 B) | none | none |
| openfst | none | none | none | none |
| openimageio | none | none | none | none |
| openjdk | none | `etc/ca-certificates` (169 KB)<br>`etc/dbus-1` (2 KB)<br>`etc/fonts` (76 KB)<br>`etc/openssl@4` (51 KB)<br>`lib/gio` (0 B)<br>`libexec` (0 B)<br>`var/cache` (22 KB)<br>`var/lib` (33 B)<br>`var/run` (0 B) | none | none |
| openjdk@11 | none | none | none | none |
| openjdk@17 | none | none | none | none |
| openjdk@21 | none | none | none | none |
| openjdk@25 | none | none | none | none |
| openjdk@8 | none | none | none | `~/.java` |
| openjpeg | none | none | none | none |
| openjph | none | none | none | none |
| openkermit | none | none | none | none |
| openldap | none | none | none | none |
| openlist | none | none | none | none |
| openlore | none | none | `~/.gitignore` (11 B)<br>`~/.openlore` (235 KB)* | none |
| openmotif | none | none | none | none |
| openmsx | `~/.openMSX` (6 KB) | `etc/clang` (0 B) | `~/.openMSX` (752 B) | `~/.config/pulse` |
| openrtsp | none | none | none | none |
| opensc | none | `etc/default` (530 B) | none | none |
| opensearch | none | `etc/opensearch` (26 KB)<br>`var/lib/opensearch` (0 B)<br>`var/log/opensearch` (29 KB)<br>`var/opensearch` (0 B) | none | none |
| openshell | none | none | `~/.config/openshell` (1 KB)*<br>`~/.local/state/openshell` (305 KB)* | none |
| openshift-cli | none | none | none | none |
| openslide | none | none | none | none |
| openspec | none | none | `~/.config/openspec` (107 B)*<br>`~/.local/share/openspec` (73 B)* | none |
| openssh | none | `etc/security` (0 B)<br>`etc/ssh` (674 KB)<br>`var/lib/openssh` (0 B)<br>`var/lib/sshd` (0 B) | none | `~/.ssh` |
| openssl@3.0 | none | `etc/openssl@3.0` (51 KB) | none | none |
| openssl@3.6 | none | `etc/openssl@3.6` (51 KB) | none | none |
| openssl@3 | none | `etc/openssl@3` (51 KB) | none | none |
| openssl@4 | none | `etc/ca-certificates` (169 KB)<br>`etc/openssl@4` (51 KB)<br>`libexec` (0 B) | none | none |
| openstackclient | none | none | `~/.cache/python-entrypoints` (206 KB) | none |
| opentimestamps-client | none | `lib/python3.15/site-packages/cffi/__pycache__` (136 KB)<br>`lib/python3.15/site-packages/pycparser/__pycache__` (256 KB) | `~/.cache/ots` (4 B)* | none |
| opentofu | `~/.terraform.d` (0 B) | none | `~/.terraform` (778 MB)<br>`~/.terraform.lock.hcl` (2 KB) | none |
| openvdb | none | none | none | none |
| openvino | `~/intel` (60 B) | none | none | none |
| openvpn | none | `etc/libnl` (3 KB)<br>`etc/openvpn` (14 KB)<br>`etc/security` (0 B)<br>`var/run/openvpn` (0 B) | none | none |
| opkssh | none | none | none | none |
| optipng | none | none | none | none |
| opus-tools | none | none | none | none |
| oras | none | none | none | none |
| orc | `~/test_const_accsadubl-avx512.S` (3 KB)<br>`~/test_const_accsadubl-avx512.bin` (616 B)<br>`~/test_const_addb-avx512.S` (4 KB)<br>`~/test_const_addb-avx512.bin` (640 B)<br>`~/test_const_addd-avx512.S` (3 KB)<br>`~/test_const_addd-avx512.bin` (623 B)<br>`~/test_const_addf-avx512.S` (3 KB)<br>`~/test_const_addf-avx512.bin` (530 B)<br>`~/test_const_addl-avx512.S` (3 KB)<br>`~/test_const_addl-avx512.bin` (474 B)<br>`~/test_const_addq-avx512.S` (3 KB)<br>`~/test_const_addq-avx512.bin` (583 B)<br>`~/test_const_addssb-avx512.S` (4 KB)<br>`~/test_const_addssb-avx512.bin` (640 B)<br>`~/test_const_addssl-avx512.S` (6 KB)<br>and 2085 more | none | none | none |
| organize-tool | `~/.local/state/organize` (0 B) | none | `~/.local/state/organize` (0 B)* | none |
| osm2pgsql | none | none | none | none |
| osmium-tool | none | none | none | none |
| osslsigncode | none | none | none | none |
| osv-scanner | none | none | none | none |
| otel-cli | none | none | none | none |
| oterm | `~/.local/share/oterm` (48 B) | none | `~/.local/share/oterm` (48 B)* | none |
| ouch | none | none | none | none |
| ov | none | none | none | none |
| overmind | none | none | none | none |
| ox | none | none | none | none |
| oxen | none | none | `~/.config/oxen` (47 B)*<br>`~/.oxen` (110 B)* | none |
| oxfmt | none | none | none | none |
| oxipng | none | none | none | none |
| oxker | `~/.config/oxker` (10 KB) | none | none | none |
| oxlint | none | none | none | none |
| p11-kit | none | `etc/ca-certificates` (169 KB)<br>`etc/pkcs11` (902 B)<br>`etc/pkcs11.conf.example` (409 B)<br>`libexec` (0 B) | none | none |
| p7zip | none | none | none | none |
| packslip | none | none | none | none |
| pacparser | none | none | none | none |
| pam-u2f | none | `etc/security` (0 B) | none | none |
| paml | `~/evolver.out` (0 B)<br>`~/lnf` (0 B)<br>`~/rates` (0 B)<br>`~/rst` (0 B)<br>`~/rst1` (0 B)<br>`~/rub` (0 B) | none | none | none |
| panache | none | none | none | none |
| pandoc-crossref | none | none | none | none |
| pandoc | none | none | none | none |
| pango | none | `etc/ca-certificates` (169 KB)<br>`etc/dbus-1` (2 KB)<br>`etc/fonts` (76 KB)<br>`etc/openssl@4` (51 KB)<br>`lib/gio` (0 B)<br>`libexec` (0 B)<br>`var/cache` (22 KB)<br>`var/lib` (33 B)<br>`var/run` (0 B) | none | none |
| par2 | none | none | none | none |
| parallel | `~/.parallel` (7 B) | none | `~/.parallel` (47 B) | none |
| pari | none | none | none | none |
| parquet-cli | none | none | none | none |
| parsedmarc | none | none | `~/.cache/parsedmarc` (0 B)* | none |
| pass | none | none | none | `~/.gnupg`<br>`~/.password-store` |
| passenger | none | `etc/ODBCDataSources` (0 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B) | none | none |
| passt | none | none | none | none |
| pastel | none | none | none | none |
| patchelf | none | none | none | none |
| patchutils | none | none | none | none |
| payload-dumper-go | none | none | none | none |
| pbzip2 | none | none | none | none |
| pcre | none | none | none | none |
| pcre2 | none | none | none | none |
| pcsc-lite | `~/pcsc-spy` (0 B) | `etc/default` (530 B) | none | none |
| pdfcpu | none | none | `~/.config/pdfcpu` (181 KB)* | none |
| pdfcrack | none | none | none | none |
| pdfcraft-cli | none | none | none | none |
| pdfly | none | none | none | none |
| pdftk-java | none | none | none | none |
| pdm | none | none | `~/.cache/pdm` (1 MB)*<br>`~/.cache/virtualenv` (4 KB)*<br>`~/.local/state/pdm` (0 B)*<br>`~/.pdm-build` (282 B)<br>`~/.pdm-python` (54 B)<br>`~/.venv` (2 MB) | none |
| peco | none | none | none | none |
| percona-server | none | `etc/my.cnf` (145 B)<br>`var/mysql` (188 MB) | none | none |
| percona-server@8.0 | none | `etc/my.cnf` (145 B)<br>`etc/openssl@3` (51 KB)<br>`var/mysql` (180 MB) | none | none |
| percona-server@8.4 | none | `var/mysql` (188 MB) | none | none |
| percona-toolkit | none | none | none | none |
| periphery | none | none | `~/.build` (3 MB)*<br>`~/.cache/clang` (168 KB)<br>`~/.cache/org.swift.foundation.URLCache` (0 B)<br>`~/.cache/org.swift.swiftpm` (12 KB)<br>`~/.config/swiftpm` (0 B)<br>`~/.gitignore` (159 B)<br>`~/.local/share/bin` (0 B)* | none |
| perl | `~/.cpan` (2 KB) | none | none | none |
| perlnavigator | none | none | none | none |
| pfetch-rs | none | none | none | none |
| pg_partman | none | none | none | none |
| pgbackrest | none | none | none | none |
| pgbadger | none | none | none | none |
| pgbouncer | none | `etc/pgbouncer.ini` (11 KB)<br>`etc/userlist.txt` (56 B)<br>`var/log/pgbouncer.log` (596 B) | none | none |
| pgcli | `~/.config/pgcli` (12 KB) | none | `~/.config/pgcli` (0 B)* | none |
| pgformatter | none | none | none | none |
| pgloader | none | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/pool.conf` (219 B) | none | none |
| pgpdump | none | none | none | none |
| pgweb | none | none | none | none |
| phoneinfoga | none | none | none | none |
| photocraft-cli | none | none | none | none |
| php-cs-fixer | none | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/php` (166 KB)<br>`etc/pool.conf` (219 B)<br>`lib/php` (0 B)<br>`share/pear@8.5` (2 MB)<br>`var/db` (0 B)<br>`var/log/php-fpm.log` (0 B) | `~/.php-cs-fixer.cache` (3 KB)<br>`~/.php-cs-fixer.dist.php` (203 B)* | none |
| php | none | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/php` (166 KB)<br>`etc/pool.conf` (219 B)<br>`lib/php` (0 B)<br>`share/pear` (2 MB)<br>`var/db` (0 B)<br>`var/log/php-fpm.log` (0 B) | none | none |
| php@8.1 | none | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/php` (172 KB)<br>`etc/pool.conf` (219 B)<br>`lib/php` (0 B)<br>`share/pear@8.1` (2 MB)<br>`var/log/php-fpm.log` (0 B) | none | none |
| php@8.2 | none | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/php` (173 KB)<br>`etc/pool.conf` (219 B)<br>`lib/php` (0 B)<br>`share/pear@8.2` (2 MB)<br>`var/log/php-fpm.log` (0 B) | none | none |
| php@8.3 | none | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/php` (172 KB)<br>`etc/pool.conf` (219 B)<br>`lib/php` (0 B)<br>`share/pear@8.3` (2 MB)<br>`var/log/php-fpm.log` (0 B) | none | none |
| php@8.4 | none | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/php` (164 KB)<br>`etc/pool.conf` (219 B)<br>`lib/php` (0 B)<br>`share/pear@8.4` (2 MB)<br>`var/db` (0 B)<br>`var/log/php-fpm.log` (0 B) | none | none |
| php@8.5 | none | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/php` (166 KB)<br>`etc/pool.conf` (219 B)<br>`lib/php` (0 B)<br>`share/pear@8.5` (2 MB)<br>`var/db` (0 B)<br>`var/log/php-fpm.log` (0 B) | none | none |
| phpantom-lsp | none | none | none | none |
| phpstan | none | none | none | none |
| phpunit | none | none | none | none |
| phrase-cli | none | none | none | none |
| pi-coding-agent | `~/.pi` (42 B) | none | `~/.pi` (8 KB) | none |
| picocom | none | none | none | none |
| picotool | none | none | none | none |
| pie | `~/.config/composer` (13 B)<br>`~/.local/share/composer` (13 B) | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/php` (166 KB)<br>`etc/pool.conf` (219 B)<br>`lib/php` (0 B)<br>`share/pear@8.5` (2 MB)<br>`var/db` (0 B)<br>`var/log/php-fpm.log` (0 B) | `~/.config/composer` (13 B)<br>`~/.config/pie` (4 MB)*<br>`~/.local/share/composer` (13 B) | none |
| pieces-cli | `~/.local/share/pieces-cli` (0 B) | none | `~/.local/share/pieces-cli` (108 B) | none |
| pigz | none | none | none | none |
| pinact | none | none | none | none |
| pinentry | none | none | none | none |
| pint | none | none | `~/.pint.hcl` (169 B)* | none |
| pip-audit | none | none | `~/.cache/pip-audit` (4 KB)* | none |
| pip-tools | none | none | `~/.cache/pip-tools` (420 KB)* | none |
| pipdeptree | none | none | none | none |
| pipenv | none | none | `~/.cache/pipenv` (22 MB)*<br>`~/.cache/virtualenv` (6 MB)*<br>`~/.local/share/virtualenvs` (35 MB) | none |
| pipes-sh | none | none | none | none |
| pipewire | none | `etc/security` (514 B) | none | none |
| pipx | `~/.local/share/man` (0 B)<br>`~/.local/share/pipx` (186 B)<br>`~/.local/state/pipx` (812 B) | none | `~/.cache/pipx` (186 B)*<br>`~/.local/share/man` (0 B)*<br>`~/.local/share/pipx` (12 MB)*<br>`~/.local/state/pipx` (13 KB)* | `~/.local/bin` |
| pitchfork | `~/.local/state/pitchfork` (0 B) | none | `~/.local/state/pitchfork` (93 KB)* | none |
| pixi | none | none | `~/.gitattributes` (128 B)<br>`~/.gitignore` (47 B) | none |
| pixivbiu | none | none | none | none |
| pixtuoid | `~/.config/pixtuoid` (29 B)<br>`~/.local/state/pixtuoid` (0 B) | none | none | none |
| pixz | none | none | none | none |
| pjproject | none | none | none | none |
| pkcs11-tools | none | none | none | none |
| pkg-config-wrapper | none | none | none | none |
| pkgconf | none | none | none | none |
| pkgx | `~/.local/share/pkgx` (2 MB) | none | `~/.cache/pkgx` (720 KB)*<br>`~/.config/go` (64 KB)*<br>`~/.local/share/pkgx` (2 MB)*<br>`~/.pkgx` (245 MB) | none |
| pkl | none | none | none | none |
| plakar | `~/.config/plakar` (88 B)<br>`~/.local/share/plakar` (0 B) | none | `~/.cache/plakar` (96 KB)*<br>`~/.config/plakar` (88 B)*<br>`~/.local/share/plakar` (0 B)* | none |
| plantuml | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | none | `~/.java` |
| platformio | `~/.platformio` (98 B) | none | `~/.platformio` (550 KB) | none |
| playwright-cli | none | none | `~/.cache/ms-playwright` (27 B) | none |
| playwright-mcp | none | none | none | none |
| plink-ng | none | none | none | none |
| pluto | none | none | none | none |
| pmd | none | none | none | none |
| pmix | none | `etc/pmix-mca-params.conf` (3 KB) | none | none |
| pmtiles | none | none | none | none |
| pngcheck | none | none | none | none |
| pngcrush | none | none | none | none |
| pngquant | none | none | none | none |
| pnpm | none | none | `~/.local/share/pnpm` (0 B)* | none |
| pnpm@10 | none | none | none | none |
| pnpm@11 | none | none | none | none |
| pocket-id | none | `var/pocket-id` (0 B) | `~/.env` (163 B)* | none |
| pocketbase | `~/pb_data` (968 KB) | none | none | none |
| poco | none | none | none | none |
| podlet | none | none | none | none |
| podman-compose | none | `etc/fuse.conf` (725 B)<br>`etc/init.d` (2 KB)<br>`etc/udev/rules.d/99-fuse3.rules` (28 B) | none | none |
| podman-tui | none | none | none | none |
| podman | none | `etc/fuse.conf` (725 B)<br>`etc/init.d` (2 KB)<br>`etc/udev/rules.d/99-fuse3.rules` (28 B) | none | none |
| podofo | none | none | none | none |
| poetry | none | none | `~/.cache/pypoetry` (38 MB)<br>`~/.cache/virtualenv` (6 MB)*<br>`~/.config/pypoetry` (32 B) | none |
| polaris | none | none | none | none |
| ponyc | none | none | none | none |
| popeye | none | none | none | none |
| poppler | none | none | none | none |
| portable-ruby | `~/.irb_history` (0 B) | none | `~/.local/state/gem` (10 B)* | none |
| portless | none | none | `~/.portless` (112 B)* | none |
| portop | none | none | none | none |
| postgres-language-server | none | none | `~/.cache/pgls` (0 B)* | none |
| postgresql@15 | none | `etc/security` (0 B)<br>`var/postgresql@15` (38 MB) | none | none |
| postgresql@16 | none | `etc/security` (0 B)<br>`var/postgresql@16` (38 MB) | none | none |
| postgresql@17 | none | `bin/clusterdb-17` (43 B)<br>`bin/createdb-17` (42 B)<br>`bin/createuser-17` (44 B)<br>`bin/dropdb-17` (40 B)<br>`bin/dropuser-17` (42 B)<br>`bin/ecpg-17` (38 B)<br>`bin/initdb-17` (40 B)<br>`bin/oid2name-17` (42 B)<br>`bin/pg_amcheck-17` (44 B)<br>`bin/pg_archivecleanup-17` (51 B)<br>`bin/pg_basebackup-17` (47 B)<br>`bin/pg_checksums-17` (46 B)<br>`bin/pg_combinebackup-17` (50 B)<br>`bin/pg_config-17` (43 B)<br>`bin/pg_controldata-17` (48 B)<br>and 27 more | none | none |
| postgresql@18 | none | `bin/clusterdb-18` (42 B)<br>`bin/createdb-18` (41 B)<br>`bin/createuser-18` (43 B)<br>`bin/dropdb-18` (39 B)<br>`bin/dropuser-18` (41 B)<br>`bin/ecpg-18` (37 B)<br>`bin/initdb-18` (39 B)<br>`bin/oid2name-18` (41 B)<br>`bin/pg_amcheck-18` (43 B)<br>`bin/pg_archivecleanup-18` (50 B)<br>`bin/pg_basebackup-18` (46 B)<br>`bin/pg_checksums-18` (45 B)<br>`bin/pg_combinebackup-18` (49 B)<br>`bin/pg_config-18` (42 B)<br>`bin/pg_controldata-18` (47 B)<br>and 27 more | none | none |
| postgresql@19 | none | `bin/clusterdb-19` (42 B)<br>`bin/createdb-19` (41 B)<br>`bin/createuser-19` (43 B)<br>`bin/dropdb-19` (39 B)<br>`bin/dropuser-19` (41 B)<br>`bin/ecpg-19` (37 B)<br>`bin/initdb-19` (39 B)<br>`bin/oid2name-19` (41 B)<br>`bin/pg_amcheck-19` (43 B)<br>`bin/pg_archivecleanup-19` (50 B)<br>`bin/pg_basebackup-19` (46 B)<br>`bin/pg_checksums-19` (45 B)<br>`bin/pg_combinebackup-19` (49 B)<br>`bin/pg_config-19` (42 B)<br>`bin/pg_controldata-19` (47 B)<br>and 27 more | none | none |
| postgrest | none | none | none | none |
| posting | `~/.config/posting` (0 B)<br>`~/.local/share/posting` (0 B) | none | `~/.local/share/posting` (584 B)* | none |
| potrace | none | none | none | none |
| poutine | none | none | `~/.poutine` (126 B)*<br>`~/.poutine.yml` (44 B)* | none |
| powershell | `~/.local/share/powershell` (0 B) | none | `~/.cache/powershell` (239 KB)*<br>`~/.dotnet` (0 B)<br>`~/.local/share/powershell` (0 B)* | none |
| ppsspp | `~/.config/ppsspp` (21 KB) | `etc/clang` (0 B) | none | `~/.config/pulse` |
| pre-commit | none | none | `~/.cache/pre-commit` (12 MB)*<br>`~/.cache/virtualenv` (10 MB)*<br>`~/.git` (28 KB)*<br>`~/.pre-commit-config.yaml` (123 B)* | none |
| prek | none | none | `~/.cache/prek` (384 B)* | none |
| premake | none | none | none | none |
| presenterm | none | none | none | none |
| prettier | none | none | none | none |
| prettierd | none | none | none | none |
| prettyping | none | none | none | none |
| primecount | none | none | none | none |
| primesieve | none | none | none | none |
| privoxy | none | `etc/privoxy` (537 KB)<br>`var/log/privoxy` (0 B) | none | none |
| probe-rs-tools | none | none | none | none |
| procs | none | none | none | none |
| proftpd | none | `etc/proftpd.conf` (2 KB) | none | none |
| progress | none | none | none | none |
| proj | none | none | none | none |
| prometheus | none | `etc/prometheus.args` (158 B)<br>`etc/prometheus.yml` (129 B)<br>`var/prometheus` (20 KB) | none | none |
| promptfoo | `~/.promptfoo` (396 KB) | none | `~/.promptfoo` (378 KB) | none |
| proto | none | none | `~/.cache/wasmtime` (2 MB)<br>`~/.proto` (187 MB) | none |
| protobuf-c | none | none | none | none |
| protobuf | none | none | none | none |
| protobuf@29 | none | none | none | none |
| protobuf@33 | none | none | none | none |
| protoc-gen-go-grpc | none | none | none | none |
| protoc-gen-go | none | none | none | none |
| protoc-gen-grpc-java | none | none | none | none |
| protoc-gen-grpc-swift | none | none | none | none |
| protoc-gen-grpc-web | none | none | none | none |
| protoc-gen-js | none | none | none | none |
| protolint | none | none | none | none |
| proton-pass-cli | none | none | `~/.local/share/proton-pass-cli` (85 KB) | none |
| prowler | none | `etc/openssl@3` (51 KB) | none | none |
| proxychains-ng | none | `etc/proxychains.conf` (6 KB) | none | none |
| psalm | none | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/php` (166 KB)<br>`etc/pool.conf` (219 B)<br>`lib/php` (0 B)<br>`share/pear` (2 MB)<br>`var/db` (0 B)<br>`var/log/php-fpm.log` (0 B) | `~/.cache/psalm` (39 MB)*<br>`~/.config/composer` (13 B)*<br>`~/.local/share/composer` (13 B)* | none |
| pscale | none | none | none | none |
| psgrep | none | none | none | none |
| pspg | none | none | none | none |
| pssh | none | none | none | none |
| pstree | none | none | none | none |
| psutils | none | `etc/paperspecs` (1 KB)<br>`lib/python3.15/site-packages/cryptography/__pycache__` (12 KB)<br>`lib/python3.15/site-packages/cryptography/hazmat/__pycache__` (243 B)<br>`lib/python3.15/site-packages/cryptography/hazmat/bindings/__pycache__` (247 B)<br>`lib/python3.15/site-packages/cryptography/hazmat/decrepit/__pycache__` (247 B)<br>`lib/python3.15/site-packages/cryptography/hazmat/decrepit/ciphers/__pycache__` (12 KB)<br>`lib/python3.15/site-packages/cryptography/hazmat/primitives/__pycache__` (15 KB)<br>`lib/python3.15/site-packages/cryptography/hazmat/primitives/ciphers/__pycache__` (25 KB) | none | none |
| ptpython | `~/.config/ptpython` (0 B)<br>`~/.local/share/ptpython` (0 B) | none | `~/.config/ptpython` (0 B)*<br>`~/.local/share/ptpython` (0 B)* | none |
| pueue | `~/.config/pueue` (740 B)<br>`~/.local/share/pueue` (1 KB) | none | `~/.config/pueue` (740 B)*<br>`~/.local/share/pueue` (10 KB)* | none |
| pulsarctl | none | none | none | none |
| pulseaudio | none | none | none | `~/.config/pulse` |
| pulumi | `~/.pulumi` (424 B) | none | none | none |
| pup | `~/.config/pup` (10 B) | none | `~/.config/pup` (10 B)* | none |
| pure-ftpd | none | `etc/pure-ftpd.conf` (11 KB)<br>`etc/security` (0 B) | none | none |
| purescript | none | none | none | none |
| putty | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | `~/.putty` (456 B) | none |
| pv-migrate | none | none | none | none |
| pv | none | none | none | none |
| pvetui | `~/.config/pvetui` (5 KB) | none | none | none |
| pwgen | none | none | none | none |
| pwntools | none | none | none | none |
| py-spy | none | none | none | none |
| pybind11 | none | `lib/python3.15/__pycache__` (853 KB)<br>`lib/python3.15/collections/__pycache__` (76 KB)<br>`lib/python3.15/compression/__pycache__` (166 B)<br>`lib/python3.15/compression/_common/__pycache__` (10 KB)<br>`lib/python3.15/compression/zstd/__pycache__` (27 KB)<br>`lib/python3.15/encodings/__pycache__` (23 KB)<br>`lib/python3.15/importlib/__pycache__` (6 KB)<br>`lib/python3.15/pathlib/__pycache__` (80 KB)<br>`lib/python3.15/re/__pycache__` (101 KB)<br>`lib/python3.15/site-packages/pybind11` (14 KB)<br>`lib/python3.15/sysconfig/__pycache__` (29 KB) | none | none |
| pycodestyle | none | none | none | none |
| pyenv-virtualenv | none | none | `~/.pyenv` (0 B) | none |
| pyenv | none | none | `~/.pyenv` (378 B) | none |
| pygments | none | none | none | none |
| pyinstaller | none | none | none | none |
| pylint | none | none | `~/.cache/pylint` (1 KB)* | none |
| pymupdf | none | `etc/clang` (0 B)<br>`lib/python3.15/site-packages/mupdf` (3 MB)<br>`lib/python3.15/site-packages/pymupdf` (2 MB) | none | none |
| pypy | none | `etc/openssl@3` (51 KB)<br>`lib/pypy` (755 KB) | none | none |
| pypy3.11 | none | `etc/openssl@3` (51 KB)<br>`lib/pypy3.11` (2 MB) | none | none |
| pypy3.12 | none | `etc/openssl@3` (51 KB)<br>`lib/pypy3.12` (1 MB) | none | none |
| pyqt-builder | none | none | none | none |
| pyqt@5 | none | `etc/clang` (0 B)<br>`lib/python3.15/site-packages/PyQt5` (166 KB) | none | none |
| pyrefly | none | none | none | none |
| pyright | none | none | none | none |
| pyscn | none | none | `~/.cache/pyscn` (134 B)*<br>`~/.pyscn` (62 KB) | none |
| pytest | `~/.pytest_cache` (532 B) | none | `~/.pytest_cache` (567 B) | none |
| python-build | none | none | none | none |
| python-freethreading | none | none | none | none |
| python-lsp-server | none | none | none | none |
| python-markdown | none | none | none | none |
| python-tabulate | none | none | none | none |
| python-yq | none | none | none | none |
| python@3.10 | none | `etc/openssl@3` (51 KB)<br>`lib/python3.10` (14 MB) | none | none |
| python@3.11 | none | `etc/openssl@3` (51 KB)<br>`lib/python3.11` (17 MB) | none | none |
| python@3.12 | none | `etc/openssl@3` (51 KB)<br>`lib/python3.12/site-packages/pip` (2 MB) | none | none |
| python@3.13 | none | `etc/openssl@3` (51 KB)<br>`lib/python3.13/site-packages/pip` (2 MB)<br>`lib/python3.13/site-packages/wheel` (20 KB) | none | none |
| python@3.14 | none | `lib/python3.14/site-packages/pip` (1 MB)<br>`lib/python3.14/site-packages/wheel` (23 KB) | none | none |
| python@3.15 | none | `etc/ca-certificates` (169 KB)<br>`etc/openssl@4` (51 KB)<br>`lib/python3.15` (2 MB)<br>`libexec` (0 B) | none | none |
| pytorch | none | none | none | none |
| pyupgrade | none | none | none | none |
| qbittorrent-cli | none | none | none | none |
| qcachegrind | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | `~/.config/kde.org` |
| qemu | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| qhull | none | none | none | none |
| qo | none | none | none | none |
| qobine-tui | `~/.local/share/qobine` (410 KB) | `etc/security` (514 B) | `~/.local/share/qobine` (410 KB)* | none |
| qobine-web | `~/.local/share/qobine` (410 KB) | `etc/security` (514 B) | `~/.local/share/qobine` (410 KB)* | none |
| qpdf | none | none | none | none |
| qrcp | none | none | none | none |
| qrencode | none | none | none | none |
| qrtool | none | none | none | none |
| qsv | none | none | none | none |
| qt@5 | `~/.designer` (0 B)<br>`~/.local/share/QtProject` (356 KB) | `etc/clang` (0 B) | none | none |
| qtbase | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| qttools | `~/.designer` (0 B)<br>`~/.local/share/QtProject` (132 KB) | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| quantlib | none | none | none | none |
| questdb | none | `var/questdb` (15 MB) | none | none |
| quick-lint-js | none | none | none | none |
| quickjs-ng | none | none | none | none |
| quickjs | none | none | none | none |
| quilt | none | none | `~/.pc` (41 B) | none |
| quint | none | none | none | none |
| qwen-code | `~/.qwen` (2 KB) | none | `~/.qwen` (153 B) | none |
| r-rig | `~/.lesshst` (20 B) | none | `~/.cache/rig` (671 B)* | none |
| r | none | none | none | none |
| rabbitmq-c | none | none | none | none |
| rabbitmq | `~/.erlang.cookie` (20 B) | `etc/ODBCDataSources` (0 B)<br>`etc/clang` (0 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/rabbitmq` (371 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB)<br>`var/lib/rabbitmq` (263 KB)<br>`var/log/rabbitmq` (74 KB) | `~/.erlang.cookie` (20 B) | none |
| radare2 | `~/.local/share/radare2` (0 B) | none | none | none |
| radicle | `~/.radicle` (0 B) | `etc/security` (0 B)<br>`etc/ssh` (674 KB)<br>`var/lib/openssh` (0 B)<br>`var/lib/sshd` (0 B) | `~/.radicle` (169 KB)* | none |
| rage | none | none | none | none |
| ragel | none | none | none | none |
| railway | none | none | `~/.railway` (184 B) | none |
| rain | none | none | none | none |
| rainfrog | `~/.local/share/rainfrog` (140 B) | none | none | none |
| rakudo-star | `~/.raku` (468 KB) | none | `~/.raku` (4 MB)* | none |
| rakudo | `~/.raku` (0 B) | none | none | none |
| ralph-orchestrator | `~/.ralph` (1 KB) | none | none | none |
| ramalama | `~/.local/share/ramalama` (0 B) | none | `~/.local/share/ramalama` (921 MB)* | none |
| rancher-cli | none | none | none | none |
| ranger | `~/.config/ranger` (0 B)<br>`~/.local/share/ranger` (0 B) | none | none | none |
| rattler-build | `~/cache` (439 MB) | none | `~/.cache/rattler` (147 MB)* | none |
| rattler-index | none | none | `~/.tmp` (0 B) | none |
| rav1e | none | none | none | none |
| rbenv-gemset | none | none | none | none |
| rbenv | none | none | none | none |
| rbspy | none | none | none | none |
| rbw | `~/.local/share/rbw` (208 B) | none | none | none |
| rclone | `~/.config/rclone` (0 B) | none | `~/.config/rclone` (0 B)* | none |
| rcm | none | none | `~/.dotfiles` (52 B)* | none |
| rdap | none | none | `~/.cache/openrdap` (75 KB)* | none |
| rdfind | none | none | none | none |
| re2c | none | none | none | none |
| rea | none | none | none | none |
| readsb | none | none | none | none |
| reaver | none | none | none | none |
| rebar3 | none | none | none | none |
| recc | none | `etc/recc.conf` (2 KB)<br>`var/recc` (0 B) | none | none |
| recode | none | none | none | none |
| recon-ng | `~/.recon-ng` (127 KB) | `lib/python3.15/site-packages/cryptography/__pycache__` (814 B) | `~/.recon-ng` (76 KB) | none |
| redis | `~/dump.rdb` (89 B) | `etc/redis-sentinel.conf` (16 KB)<br>`etc/redis.conf` (154 KB)<br>`var/db` (89 B) | none | none |
| redis@8.2 | `~/dump.rdb` (89 B) | `etc/redis-sentinel.conf` (14 KB)<br>`etc/redis.conf` (111 KB)<br>`var/db` (89 B) | none | none |
| redocly-cli | none | none | none | none |
| redress | none | none | none | none |
| regal | none | none | none | none |
| regclient | none | none | none | none |
| rekor-cli | none | none | none | none |
| release-it | none | none | `~/.release-it.json` (14 B)* | none |
| remind | none | none | none | none |
| render | `~/.render` (0 B) | none | none | none |
| renovate | none | none | none | none |
| repo | none | none | none | none |
| repomix | `~/repomix-output.xml` (2 KB) | none | none | none |
| resterm | `~/.config/resterm` (44 KB) | none | none | none |
| restic | none | none | `~/.cache/restic` (1 KB)* | none |
| resticprofile | none | none | `~/.cache/restic` (1 KB)* | none |
| resvg | none | none | none | none |
| retry | none | none | none | none |
| reuse | none | none | none | none |
| revive | none | none | `~/.config/go` (16 KB)* | none |
| rex | none | none | none | none |
| rgbds | none | none | none | none |
| rhash | none | `etc/rhashrc` (530 B) | none | none |
| rich-cli | none | none | none | none |
| riff | none | none | none | none |
| ripgrep-all | `~/.config/ripgrep-all` (8 KB) | none | none | none |
| ripgrep | none | none | none | none |
| riscv64-elf-binutils | `~/a.out` (856 B) | none | none | none |
| riscv64-elf-gcc | none | none | none | none |
| riscv64-elf-gdb | none | none | none | none |
| rizin | none | `lib/rizin` (0 B) | none | none |
| rlwrap | none | none | none | none |
| rm-improved | none | none | none | none |
| rmlint | `~/rmlint.json` (2 KB)<br>`~/rmlint.sh` (13 KB) | none | none | none |
| rmpc | none | none | none | none |
| rmux | none | none | none | none |
| roadrunner | none | none | `~/.rr.yaml` (77 B)* | none |
| roborev | `~/.roborev` (514 KB) | none | none | none |
| robot-framework | none | none | none | none |
| rocksdb | none | none | none | none |
| rocq | `~/CoqMakefile.conf` (4 KB) | `etc/findlib.conf` (183 B) | `~/.testing.aux` (408 B) | none |
| rogue | none | `var/rogue` (0 B) | none | none |
| rojo | none | none | `~/.git` (27 KB)*<br>`~/.gitignore` (129 B) | none |
| rolesanywhere-credential-helper | none | none | none | none |
| rollup | none | none | none | none |
| rom-tools | none | none | none | none |
| rootlesskit | none | none | none | none |
| roswell | `~/.roswell` (76 MB) | none | `~/.cache/common-lisp` (10 MB) | none |
| rover | none | none | `~/.config/rover` (36 B)* | none |
| roxctl | none | none | `~/.roxctl` (0 B) | none |
| rpiboot | none | none | none | none |
| rpl | none | none | none | none |
| rpm | `~/.config/rpm` (504 B) | `etc/rpm` (0 B)<br>`var/lib/rpm` (240 KB) | `~/.rpmmacros` (56 B)* | `~/.gnupg` |
| rpm2cpio | none | none | none | none |
| rqbit | none | none | none | none |
| rqlite | none | none | `~/.rqlite_history` (75 B) | none |
| rrdtool | none | none | none | none |
| rsgain | none | none | none | none |
| rsync | none | none | none | none |
| rsyslog | none | `etc/rsyslog.conf` (154 B) | none | none |
| rtk | none | none | `~/.local/share/rtk` (72 KB)* | none |
| rtl_433 | none | none | none | none |
| rtmpdump | none | none | none | none |
| rtorrent | none | none | none | none |
| rubberband | none | none | none | none |
| rubocop | none | none | `~/.cache/rubocop_cache` (302 B) | none |
| ruby-build | none | none | none | none |
| ruby-install | none | none | `~/.cache/ruby-install` (0 B)* | none |
| ruby-lsp | `~/.bundle` (25 MB)<br>`~/.ruby-lsp` (324 B) | none | `~/.ruby-lsp` (1 KB) | none |
| ruby | `~/.irb_history` (0 B) | none | `~/.cache/gem` (4 MB)*<br>`~/.local/state/gem` (10 B)* | none |
| ruby@3.2 | `~/.irb_history` (0 B) | `etc/openssl@3` (51 KB) | none | none |
| ruby@3.3 | `~/.irb_history` (0 B) | none | none | none |
| ruby@3.4 | `~/.irb_history` (0 B) | none | none | none |
| rubyfmt | none | none | none | none |
| ruff | none | none | `~/.ruff_cache` (234 B) | none |
| rulesync | none | none | `~/.rulesync` (3 KB)* | none |
| rumdl | none | none | `~/.rumdl_cache` (2 KB) | none |
| runc | none | none | none | none |
| rungvx | none | none | `~/.cache/gvx` (8 MB)* | none |
| runme | none | none | none | none |
| rust-analyzer | none | none | none | none |
| rust | none | `etc/clang` (0 B)<br>`etc/target-spec-json-schema.json` (26 KB) | none | none |
| rustic | none | none | `~/.cache/rustic` (1 KB)* | none |
| rustnet | none | none | none | none |
| rustscan | none | none | none | none |
| rustup | `~/.rustup` (157 MB) | `etc/rustup` (29 B) | `~/.cargo` (14 MB)*<br>`~/.profile` (21 B)<br>`~/.rustup` (1 GB)* | none |
| rv | none | none | `~/.cache/rv` (26 MB)*<br>`~/.local/share/rv` (95 MB)*<br>`~/.local/state/rv` (10 B)* | none |
| ryelang | none | none | none | none |
| ryl | none | none | `~/.ryl_cache` (113 B) | none |
| s-search | none | none | none | none |
| s3cmd | none | none | `~/.s3cfg` (57 B)* | none |
| s5cmd | none | none | none | none |
| sabiql | none | none | none | none |
| sad | none | none | none | none |
| safe-chain | `~/.aikido` (0 B)<br>`~/.npm` (3 KB)<br>`~/.safe-chain` (11 KB) | none | `~/.aikido` (0 B)<br>`~/.safe-chain` (3 KB)* | none |
| salmon | none | none | none | none |
| samba | none | `var/lock` (0 B)<br>`var/locks` (0 B) | none | none |
| saml2aws | none | none | none | none |
| samply | none | none | none | none |
| samtools | none | none | none | none |
| sane-backends | none | `var/db` (0 B)<br>`var/lock` (0 B) | none | none |
| sanity | none | none | none | none |
| sapling | none | `etc/openssl@3` (51 KB)<br>`lib/python3.13/encodings` (21 KB) | `~/.config/sapling` (384 B)* | none |
| sassc | none | none | none | none |
| satellite-tracker | none | none | `~/.config/tracker` (30 B)* | none |
| sbcl | none | none | none | none |
| sbom-tool | none | `etc/openssl@3` (51 KB) | none | `~/.net` |
| sbt | `~/.cache/sbt` (28 MB) | `etc/sbtopts` (930 B) | `~/.bsp` (155 B)<br>`~/.config/sbt` (0 B)* | none |
| sby | none | none | `~/.local/state/yosys` (0 B)* | none |
| sc-im | `~/.config/sc-im` (0 B) | none | none | none |
| scala-cli | `~/.scala-build` (4 KB) | none | `~/.bsp` (605 B)<br>`~/.coursier_cache` (0 B)*<br>`~/.scala-build` (526 B) | none |
| scala | none | none | `~/.bsp` (787 B)<br>`~/.scala-build` (3 KB) | none |
| scala@2.12 | `~/.scala_history` (0 B)<br>`~/.scalac` (77 B) | none | none | none |
| scalingo | `~/.cache/scalingo` (0 B)<br>`~/.config/scalingo` (0 B) | none | `~/.cache/scalingo` (0 B)*<br>`~/.config/scalingo` (160 B)* | none |
| scc | none | none | none | none |
| sccache | none | none | none | none |
| scdl | none | none | `~/.cache/yt-dlp` (76 B)*<br>`~/.config/scdl` (176 B)* | none |
| scdoc | none | none | none | none |
| schema-evolution-manager | none | none | `~/.git` (27 KB) | none |
| schemathesis | none | none | `~/.schemathesis` (216 B) | none |
| scons | none | none | `~/.sconsign.dblite` (1 KB) | none |
| scooter | none | none | none | none |
| scorecard | none | none | none | none |
| scotch | none | `etc/openmpi-mca-params.conf` (3 KB)<br>`etc/openmpi-totalview.tcl` (1 KB)<br>`etc/pmix-mca-params.conf` (3 KB)<br>`etc/prte-default-hostfile` (2 KB)<br>`etc/prte-mca-params.conf` (3 KB)<br>`etc/prte.conf` (3 KB) | none | none |
| scoutsuite | none | none | none | none |
| scrapy | none | none | none | none |
| scrcpy | none | none | none | `~/.config/pulse` |
| screen | `~/.screen` (0 B) | `etc/security` (0 B) | none | none |
| screenfetch | none | none | none | none |
| scrutineer | `~/data` (7 MB) | none | none | none |
| scw | none | none | `~/.cache/scw` (0 B)* | none |
| sd | none | none | none | none |
| sdb | none | none | none | none |
| sdcc | none | none | none | none |
| sdl12-compat | none | none | none | none |
| sdl2-compat | none | `etc/ca-certificates` (169 KB)<br>`etc/dbus-1` (2 KB)<br>`etc/openssl@4` (51 KB)<br>`etc/pulse` (10 KB)<br>`lib/gio` (0 B)<br>`libexec` (0 B)<br>`var/lib` (33 B)<br>`var/log` (0 B)<br>`var/run` (0 B) | none | none |
| sdrmm | `~/.local/share/sdrmm` (4 MB) | none | `~/.local/share/sdrmm` (184 KB)* | none |
| seaweedfs | none | `var/seaweedfs` (5 KB) | `~/.vid_stamp` (69 B) | none |
| secretspec | none | none | none | none |
| selene | none | none | none | none |
| selenium-server | `~/.cache/selenium` (0 B) | none | `~/.cache/selenium` (1 GB)* | none |
| sem-cli | `~/.sem` (154 B) | none | `~/.git` (28 KB)*<br>`~/.sem` (515 B) | none |
| semgrep | `~/.semgrep` (94 B) | none | `~/.semgrep` (346 B) | none |
| semver | none | none | none | none |
| sendme | none | none | `~/.sendme-send-8fb09404760c2e40ae2d77a7f1c40d34` (114 KB) | none |
| sentencepiece | none | none | none | none |
| seqkit | none | none | none | none |
| sequoia-sq | none | none | none | none |
| ser2net | none | `etc/security` (0 B)<br>`etc/ser2net` (15 KB) | none | none |
| serie | none | none | `~/.git` (27 KB)* | none |
| serpl | none | none | none | none |
| sesh | none | none | `~/.cache/sesh` (110 B)* | none |
| sevenzip | none | none | none | none |
| sf | `~/.sf` (0 B) | none | `~/.cache/sf` (82 B)*<br>`~/.sf` (0 B) | none |
| sftpgo | none | `etc/sftpgo` (10 KB)<br>`var/sftpgo` (693 KB) | none | none |
| sha3sum | none | none | none | none |
| shadcn | none | none | none | none |
| shaderc | none | none | none | none |
| shadowsocks-libev | `~/.shadowsocks` (0 B)<br>`~/.ss-manager.socks` (0 B) | `etc/shadowsocks-libev.json` (197 B) | none | none |
| shadowsocks-rust | none | none | none | none |
| shared-mime-info | none | `share/mime` (3 MB) | none | none |
| sheldon | none | none | none | none |
| shellcheck | none | none | none | none |
| shellspec | none | none | `~/.shellspec` (431 B)* | none |
| sherlock | none | none | none | none |
| shfmt | none | none | none | none |
| shntool | none | none | none | none |
| shodan | none | none | none | none |
| shpool | none | none | `~/.local/run` (0 B)* | none |
| shtool | none | none | none | none |
| sickchill | `~/.config/sickchill` (0 B) | `var/sickchill` (7 MB) | `~/.cache/python-entrypoints` (11 KB) | none |
| siege | `~/.siege` (21 KB) | none | `~/.siege` (22 KB)* | none |
| sigma-cli | none | none | none | none |
| signal-cli | none | none | none | none |
| sigstore | none | none | `~/.cache/sigstore-python` (8 KB)*<br>`~/.local/share/sigstore-python` (13 KB)* | none |
| silicon | `~/.config/silicon` (0 B) | none | `~/.cache/silicon` (0 B)*<br>`~/.config/silicon` (0 B)* | none |
| simdutf | none | none | none | none |
| simg2img | none | none | none | none |
| sing-box | none | `var/lib/sing-box` (0 B) | none | none |
| singular | none | none | none | none |
| sip | none | none | none | none |
| sipp | `~/.lesshst` (20 B) | none | none | none |
| sk | none | none | none | none |
| skaffold | none | none | none | none |
| skills | none | none | none | none |
| skillshare | none | none | none | none |
| skip | none | none | none | none |
| skopeo | none | `etc/containers` (1 KB) | none | none |
| sl | none | none | none | none |
| slackdump | none | none | `~/.cache/slackdump` (0 B)* | none |
| sleuthkit | none | none | none | none |
| slirp4netns | none | none | none | none |
| slither-analyzer | `~/.solc-select` (0 B) | `lib/python3.15/site-packages/cffi/__pycache__` (136 KB)<br>`lib/python3.15/site-packages/pycparser/__pycache__` (256 KB) | none | none |
| slowhttptest | none | none | none | none |
| slumber | `~/.config/slumber` (387 B)<br>`~/.local/share/slumber` (48 KB) | none | none | none |
| smartmontools | none | `etc/smartd.conf` (6 KB)<br>`etc/smartd_warning.d` (0 B)<br>`etc/smartd_warning.sh` (7 KB)<br>`var/lib/smartmontools` (0 B) | none | none |
| smbclient-ng | none | none | none | none |
| smlnj | none | none | none | none |
| snakeviz | none | none | none | none |
| snap | none | none | none | none |
| snapcast | `~/.config/snapserver` (31 B) | none | `~/.config/snapserver` (31 B)* | none |
| sngrep | none | none | none | none |
| sniffnet | `~/.config/sniffnet` (1 KB) | none | `~/.config/sniffnet` (1 KB)* | none |
| snort | none | none | none | none |
| snowflake-cli | none | none | `~/.config/snowflake` (1 KB)* | none |
| snowflake | none | none | none | none |
| snx-rs | none | none | none | none |
| snyk-agent-scan | none | none | none | none |
| snyk-cli | `~/.snyk` (223 B) | none | `~/.cache/snyk` (0 B)*<br>`~/.config/configstore` (2 B)<br>`~/.snyk` (223 B) | none |
| soapyremote | none | none | none | none |
| soapysdr | none | none | none | none |
| socat | none | none | none | none |
| sofka | `~/.local/state/sofka` (24 B) | none | none | none |
| softhsm | none | `etc/softhsm` (890 B)<br>`var/lib/softhsm` (0 B) | none | none |
| solana | none | none | none | none |
| solargraph | none | none | `~/.cache/solargraph` (6 MB)* | none |
| solidity | none | none | none | none |
| sonar-scanner | `~/.sonar` (0 B) | `etc/sonar-scanner.properties` (356 B) | none | none |
| sonic | none | `etc/sonic.cfg` (2 KB) | none | none |
| soplex | none | none | none | none |
| sops | none | none | none | `~/.gnupg` |
| souffle | none | none | none | none |
| source-highlight | `~/.source-highlight` (127 B) | none | none | none |
| sourcekitten | none | none | none | none |
| sourcery | none | none | none | none |
| sox | none | none | none | none |
| sox_ng | none | none | none | none |
| spark | none | none | none | none |
| spatialite-tools | none | none | none | none |
| specify | none | none | none | none |
| spectral-cli | none | none | `~/.spectral.yaml` (46 B)* | none |
| speedtest-cli | none | none | none | none |
| speedtest-go | none | none | none | none |
| speex | none | none | none | none |
| spek | `~/.config/spek` (0 B) | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | `~/.config/spek` (0 B)* | none |
| sphinx-doc | none | none | none | none |
| spicetify-cli | `~/.config/spicetify` (617 B)<br>`~/.local/state/spicetify` (0 B) | none | `~/.config/spicetify` (741 B)*<br>`~/.local/state/spicetify` (0 B)* | none |
| spidermonkey | none | none | none | none |
| spin | none | none | none | none |
| spirv-cross | none | none | none | none |
| spirv-tools | none | none | none | none |
| splitrail | none | none | `~/.splitrail.toml` (799 B)* | none |
| sponge | none | none | none | none |
| spoofdpi | none | none | none | none |
| spot | none | none | none | none |
| spotbugs | none | none | none | none |
| spotify_player | `~/.cache/spotify-player` (10 KB)<br>`~/.config/spotify-player` (2 KB) | none | `~/.cache/spotify-player` (0 B)*<br>`~/.config/spotify-player` (2 KB)* | none |
| spotifyd | none | none | `~/.cache/spotifyd` (0 B)* | none |
| sq | `~/.config/sq` (0 B) | none | `~/.config/sq` (224 B)* | none |
| sql-formatter | none | none | none | none |
| sqlc | none | none | none | none |
| sqlcipher | none | none | none | none |
| sqlcmd | none | none | none | none |
| sqldiff | none | none | none | none |
| sqlfluff | none | none | none | none |
| sqlite-analyzer | none | none | none | none |
| sqlite-rsync | none | none | none | none |
| sqlite-utils | none | none | none | none |
| sqlite | `~/.sqlite_history` (0 B) | none | none | none |
| sqlmap | none | none | none | none |
| sqlparse | none | none | none | none |
| sqlx-cli | none | none | none | none |
| sqruff | none | none | none | none |
| squashfs | `~/.lesshst` (20 B) | none | none | none |
| squid | none | `etc/errorpage.css` (2 KB)<br>`etc/errorpage.css.default` (2 KB)<br>`etc/mime.conf` (12 KB)<br>`etc/mime.conf.default` (12 KB)<br>`etc/openssl@3` (51 KB)<br>`etc/squid.conf` (3 KB)<br>`etc/squid.conf.default` (3 KB)<br>`etc/squid.conf.documented` (353 KB)<br>`var/cache/squid` (0 B)<br>`var/logs` (6 KB)<br>`var/run/squid` (0 B) | none | none |
| sratoolkit | none | none | `~/.ncbi` (52 B)* | none |
| srecord | none | none | none | none |
| srt | none | none | none | none |
| ssdeep | none | none | none | none |
| ssh-audit | none | none | none | none |
| ssh-copy-id | none | none | none | none |
| ssh-vault | none | none | none | none |
| sshfs | none | `etc/fuse.conf` (725 B)<br>`etc/init.d` (2 KB)<br>`etc/udev/rules.d/99-fuse3.rules` (28 B) | none | none |
| sshpass | none | none | none | none |
| sshs | none | none | none | `~/.ssh` |
| sshuttle | none | none | none | none |
| sslscan | none | `etc/openssl@3` (51 KB) | none | none |
| sstp-client | none | `var/run/sstpc` (0 B) | none | none |
| starship | `~/.cache/starship` (0 B) | none | `~/.cache/starship` (0 B)* | none |
| static-web-server | none | none | none | none |
| staticcheck | `~/.config/go` (16 KB) | none | `~/.cache/staticcheck` (257 KB)*<br>`~/.config/go` (64 KB)* | none |
| steampipe | none | none | none | none |
| stellar-cli | none | none | `~/.local/share/stellar-cli` (105 B)* | none |
| step | none | none | `~/.step` (10 KB)* | none |
| stern | none | none | none | none |
| stlink | none | none | none | none |
| stm32flash | none | none | none | none |
| stockfish | none | none | none | none |
| storj-uplink | none | none | none | none |
| stow | none | none | none | none |
| strace | none | none | none | none |
| streamlink | none | `lib/python3.15/site-packages/cffi/__pycache__` (136 KB)<br>`lib/python3.15/site-packages/pycparser/__pycache__` (256 KB) | none | none |
| streamrip | `~/.config/streamrip` (0 B) | none | `~/.config/streamrip` (19 KB)* | none |
| stress-ng | none | none | none | none |
| stress | none | none | none | none |
| stripe-cli | `~/.config/stripe` (0 B) | none | `~/.config/stripe` (73 B)*<br>`~/.stripe` (94 B)* | none |
| strongswan | none | `etc/ipsec.conf` (610 B)<br>`etc/ipsec.d` (0 B)<br>`etc/ipsec.secrets` (48 B)<br>`etc/strongswan.conf` (281 B)<br>`etc/strongswan.d` (37 KB)<br>`etc/swanctl` (17 KB) | none | none |
| structurizr | none | none | none | none |
| stu | `~/.stu` (830 B) | none | none | none |
| stunnel | none | `etc/stunnel` (8 KB)<br>`var/lib/stunnel` (0 B) | none | none |
| stylelint | none | none | `~/.stylelintrc` (48 B)* | none |
| stylua | none | none | none | none |
| subfinder | `~/.config/subfinder` (3 KB) | none | `~/.config/subfinder` (3 KB)* | none |
| subliminal | none | none | `~/.cache/python-entrypoints` (7 KB)<br>`~/.cache/subliminal` (180 KB)* | none |
| subnetcalc | none | none | none | none |
| subversion | none | `etc/ODBCDataSources` (0 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B) | none | `~/.subversion` |
| sui | none | none | none | none |
| suite-sparse | none | none | none | none |
| summarize | none | none | `~/.summarize` (20 KB) | none |
| supabase-mcp-server | none | none | none | none |
| supabase | `~/.supabase` (178 B) | none | `~/.supabase` (187 B) | none |
| superfile | `~/.config/superfile` (59 KB)<br>`~/.local/share/superfile` (10 B)<br>`~/.local/state/superfile` (350 B) | none | `~/.config/superfile` (51 KB)*<br>`~/.local/share/superfile` (6 B)* | `~/.local/share/Trash` |
| superhtml | `~/.cache/superhtml.log` (0 B) | none | none | none |
| supermodel | `~/.config/supermodel` (9 KB)<br>`~/.local/share/supermodel` (122 B) | `etc/clang` (0 B) | none | none |
| superseedr | `~/.config/jagalite.superseedr` (50 KB)<br>`~/.local/share/jagalite.superseedr` (4 KB)<br>`~/.superseedr` (1 KB) | none | none | none |
| supervisor | none | `etc/supervisord.conf` (10 KB)<br>`var/log/supervisord.log` (413 B) | none | none |
| surelog | `~/slpp_all` (568 B) | none | none | none |
| surfer | none | none | none | none |
| suricata | none | `etc/suricata` (101 KB)<br>`var/lib/suricata` (50 MB)<br>`var/log/suricata` (0 B)<br>`var/run/suricata` (0 B) | none | none |
| sv2v | none | none | none | none |
| svgo | none | none | none | none |
| svt-av1 | none | none | none | none |
| svtplay-dl | none | none | none | none |
| svu | none | none | `~/.svu.yml` (182 B)* | none |
| swagger-codegen | none | none | `~/.swagger-codegen` (6 B)<br>`~/.swagger-codegen-ignore` (1 KB) | none |
| swaks | none | none | none | none |
| swc | none | none | none | none |
| swi-prolog | `~/.config/swi-prolog` (0 B) | `etc/ODBCDataSources` (0 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B) | none | none |
| swift-format | none | none | none | none |
| swift-protobuf | none | none | none | none |
| swift-sh | none | none | none | none |
| swift | `~/.sourcekit-lsp` (115 B) | none | `~/.cache/org.swift.foundation.URLCache` (0 B)<br>`~/.cache/org.swift.swiftpm` (16 KB)<br>`~/.config/swiftpm` (0 B)*<br>`~/.local/share/bin` (0 B)* | none |
| swiftdraw | none | none | none | none |
| swiftformat | none | none | none | none |
| swiftlint | none | none | none | none |
| swiftly | `~/.local/share/swiftly` (135 MB)<br>`~/.profile` (64 B) | `bin/swiftly` (35 B) | none | `~/.gnupg` |
| swig | none | none | `~/.venv` (12 MB)* | none |
| swtpm | none | none | none | none |
| syft | none | none | none | none |
| syncthing | `~/.local/state/syncthing` (46 KB) | none | `~/.local/state/syncthing` (7 KB)* | none |
| sysbench | none | none | none | none |
| sysstat | none | `etc/sysconfig` (8 KB)<br>`var/log/sa` (0 B) | none | none |
| systemd-lsp | none | none | none | none |
| systemd | `~/.lesshst` (20 B) | none | none | none |
| syswatch | none | none | none | none |
| ta-lib | none | none | none | none |
| tabiew | none | none | none | none |
| taglib | none | none | none | none |
| tailcat | none | none | none | none |
| tailscale | `~/.local/share/tailscale` (2 KB) | none | `~/.local/share/tailscale` (3 KB)* | none |
| tailspin | none | none | none | none |
| tailwindcss | none | none | none | none |
| talhelper | none | none | none | none |
| talisman | none | none | `~/.git` (27 KB)* | none |
| talosctl | none | none | `~/.talos` (25 B)* | none |
| tanka | none | none | none | none |
| taplo | none | none | none | none |
| taproom | `~/.cache/taproom` (4 MB) | none | none | none |
| task | none | none | `~/.task` (44 KB)*<br>`~/.taskrc` (0 B)* | none |
| taskwarrior-tui | `~/.local/share/taskwarrior-tui` (0 B) | none | none | none |
| tbls | none | none | `~/.cache/snowflake` (0 B) | none |
| tcl-tk | none | none | none | none |
| tcl-tk@8 | none | `etc/openssl@3` (51 KB) | none | none |
| tcpdump | none | none | none | none |
| tcpflow | `~/report.xml` (2 KB) | none | none | none |
| tcping | none | none | none | none |
| tcpreplay | none | none | none | none |
| tcptraceroute | none | none | none | none |
| tcsh | none | none | none | none |
| tdf | none | none | none | none |
| tea | none | none | `~/.config/tea` (0 B)* | none |
| tealdeer | none | none | `~/.cache/tealdeer` (0 B)* | none |
| tectonic | none | none | `~/.cache/tectonic` (49 MB)* | none |
| tektoncd-cli | none | none | none | none |
| tele | `~/.config/tele` (3 KB)<br>`~/.local/state/tele` (117 KB) | none | `~/.config/tele` (3 KB)* | none |
| telegraf | `~/.config/rclone` (0 B) | `.config` (0 B)<br>`etc/telegraf.conf` (607 KB)<br>`etc/telegraf.d` (0 B) | `~/.cache/snowflake` (0 B)<br>`~/.config/rclone` (0 B) | none |
| telegram-downloader | `~/.tdl` (0 B) | none | `~/.tdl` (70 KB) | none |
| teleport | `~/.tsh` (0 B) | none | `~/.tsh` (0 B) | none |
| television | `~/.config/television` (7 KB)<br>`~/.local/share/television` (0 B) | none | `~/.local/share/television` (0 B)* | none |
| templ | none | none | `~/.cache/goimports` (0 B) | none |
| temporal | `~/.config/temporalio` (86 B) | none | none | none |
| tennis | none | none | none | none |
| tenv | `~/.tenv` (0 B) | none | none | none |
| termaid | none | none | none | none |
| termframe | none | none | `~/.cache/termframe` (2 MB)* | none |
| termscp | `~/.config/termscp` (1 KB) | `var/lock` (0 B)<br>`var/locks` (0 B) | `~/.cache/termscp` (1 KB)*<br>`~/.config/termscp` (1 KB)* | none |
| terraform-docs | none | none | none | none |
| terraform-local | none | `lib/python3.15/site-packages/certifi/__pycache__` (3 KB) | none | none |
| terraform-ls | none | none | none | none |
| terraform-mcp-server | none | none | none | none |
| terraformer | none | none | none | none |
| terragrunt | none | none | none | none |
| terramate | none | none | `~/.terramate.d` (394 B) | none |
| terrascan | none | none | `~/.terrascan` (26 MB) | none |
| terratag | none | none | none | none |
| tesseract | none | none | none | none |
| testdisk | `~/fidentify.log` (210 B)<br>`~/photorec.se2` (40 KB) | none | none | none |
| testkube | `~/.testkube` (280 B) | none | `~/.testkube` (280 B) | none |
| testssl | none | none | none | none |
| tex-fmt | none | none | none | none |
| texinfo | none | `share/info/dir` (8 KB) | none | none |
| texlab | none | none | none | none |
| texlive | `~/texput.log` (1 KB) | `etc/clang` (0 B) | none | none |
| texmath | none | none | none | none |
| texres | none | none | `~/.cache/tex-rs` (67 KB) | none |
| text-embeddings-inference | none | none | `~/.cache/huggingface` (87 MB)* | none |
| tf-summarize | none | none | none | none |
| tfcmt | none | none | none | none |
| tfel | `~/include` (0 B)<br>`~/src` (0 B) | none | none | none |
| tfenv | none | none | none | none |
| tfmigrate | none | none | `~/.terraform` (187 B) | none |
| tfsec | none | none | none | none |
| tfsort | none | none | none | none |
| tfswitch | `~/.terraform.versions` (0 B) | none | none | none |
| tftp-now | none | none | none | none |
| tfupdate | none | none | none | none |
| tgenv | none | none | none | none |
| tgpt | none | none | none | none |
| tgrep | none | none | `~/.tgrep` (7 KB) | none |
| thanos | none | none | none | none |
| the_silver_searcher | none | none | none | none |
| thefuck | `~/.config/thefuck` (898 B) | none | `~/.config/thefuck` (757 B)* | none |
| theharvester | `~/.local/share/theHarvester` (0 B)<br>`~/.theHarvester` (42 B) | none | `~/.local/share/theHarvester` (8 KB)*<br>`~/.theHarvester` (42 B) | none |
| thrift | none | none | none | none |
| tidemail | `~/.config/tidemail` (2 KB)<br>`~/.local/share/tidemail` (252 KB) | none | `~/.config/tidemail` (372 B)* | none |
| tidy-html5 | none | none | none | none |
| tig | `~/.tig_history` (0 B) | none | none | none |
| tiger-vnc | `~/.config/tigervnc` (0 B)<br>`~/.local/share/tigervnc` (0 B)<br>`~/.local/state/tigervnc` (0 B) | `etc/clang` (0 B)<br>`etc/security` (0 B) | none | none |
| tika | none | `var/tika` (0 B) | none | none |
| tilt | none | none | `~/.tilt-dev` (0 B) | none |
| timewarrior | none | none | `~/.timewarrior` (143 B)* | none |
| timidity | none | none | none | none |
| tinymist | none | none | none | none |
| tinyproxy | none | `etc/tinyproxy` (11 KB)<br>`var/log/tinyproxy` (0 B)<br>`var/run/tinyproxy` (0 B) | none | none |
| tio | none | none | none | none |
| tippecanoe | none | none | none | none |
| tirith | none | none | `~/.local/share/tirith` (2 KB)* | none |
| tldx | none | none | `~/.cache/tldx` (30 KB)* | none |
| tlrc | none | none | `~/.cache/tlrc` (4 MB)* | none |
| tlsx | `~/.config/tlsx` (4 KB) | none | `~/.config/tlsx` (4 KB)* | none |
| tmux | none | none | none | none |
| tmuxai | `~/.config/tmuxai` (266 B) | none | `~/.config/tmuxai` (189 B)* | `~/.bash_history` |
| tmuxinator | `~/.config/tmuxinator` (0 B) | none | `~/.config/tmuxinator` (2 KB)* | none |
| tmuxp | none | none | none | none |
| tnef | none | none | none | none |
| tnftp | none | none | none | none |
| tock | `~/.config/tock` (654 B) | none | `~/.config/tock` (706 B)* | none |
| todo-txt | none | none | `~/.todo.cfg` (4 KB)* | none |
| todoist-cli | none | none | none | none |
| tofuenv | none | none | none | none |
| toilet | none | none | none | none |
| tokei | none | none | none | none |
| tombi | none | none | none | none |
| tomcat | none | `etc/tomcat` (196 KB) | none | none |
| tomcat@10 | none | `etc/tomcat@10` (211 KB) | none | none |
| tomcat@9 | none | `etc/tomcat@9` (212 KB) | none | none |
| toot | none | none | `~/.config/toot` (51 B)* | none |
| topgrade | `~/.config/topgrade.toml` (15 KB)<br>`~/.local/share/topgrade_keep` (6 B) | none | none | none |
| tor | `~/.tor` (203 B) | `etc/tor` (12 KB) | none | none |
| torsocks | none | none | none | none |
| tox | `~/.tox` (6 MB) | none | `~/.cache/virtualenv` (6 MB)*<br>`~/.tox` (6 MB)* | none |
| toxiproxy | none | none | none | none |
| tpack | none | none | none | none |
| tracy | `~/.config/tracy` (0 B) | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| traefik | none | none | none | none |
| trafilatura | none | none | none | none |
| transcrypt | none | none | `~/.git` (85 KB)*<br>`~/.gitattributes` (52 B)* | none |
| translate-shell | none | none | none | none |
| translate-toolkit | none | none | none | none |
| transmission-cli | `~/.config/transmission-daemon` (3 KB) | `var/transmission` (6 KB) | none | none |
| trash-cli | none | none | none | `~/.local/share/Trash` |
| tre-command | none | none | none | none |
| trealla-prolog | none | none | none | none |
| tree-sitter-cli | none | none | `~/.cache/tree-sitter` (15 KB)* | none |
| tree | none | none | none | none |
| treehouse | none | none | `~/.git` (27 KB) | none |
| treemd | none | none | none | none |
| trino | `~/.trino_history` (0 B) | `var/trino` (183 B) | none | none |
| trippy | none | none | none | none |
| trivy | none | none | `~/.cache/trivy` (2 GB)* | none |
| trufflehog | none | none | none | none |
| trunk | none | none | none | none |
| trurl | none | none | none | none |
| try-rs | `~/work` (0 B) | none | none | none |
| trzsz-go | none | none | none | none |
| trzsz-ssh | `~/.config/tssh` (19 B) | none | none | none |
| trzsz | none | none | none | none |
| tsshd | none | none | none | none |
| tsui | none | none | none | none |
| tsuzuri | none | none | none | none |
| tt | none | `etc/openssl@3` (51 KB) | none | none |
| ttfautohint | none | none | none | none |
| ttl | none | none | none | none |
| tty-clock | none | none | none | none |
| ttyd | none | none | none | none |
| ttyplot | none | none | none | none |
| tuicr | none | none | `~/.git` (27 KB)*<br>`~/.local/share/tuicr` (0 B)* | none |
| tuios | `~/.config/tuios` (6 KB)<br>`~/.local/state/tuios` (4 KB) | none | `~/.config/tuios` (0 B)* | none |
| tun2proxy | none | none | none | none |
| turso | none | none | none | none |
| tuxedo | none | none | none | none |
| twine | none | none | none | none |
| two-ms | none | none | none | none |
| ty | none | none | none | none |
| typescript-language-server | none | none | none | none |
| typescript | none | none | none | none |
| typos-cli | none | none | none | none |
| typos-lsp | none | none | none | none |
| typst | none | none | none | none |
| typstyle | none | none | none | none |
| u-boot-tools | none | `etc/openssl@3` (51 KB) | none | none |
| uchardet | none | none | none | none |
| udunits | none | none | none | none |
| ugrep | `~/._UG#_Store` (5 B)<br>`~/Desktop/._UG#_Store` (5 B)<br>`~/Documents/._UG#_Store` (5 B)<br>`~/Downloads/._UG#_Store` (5 B)<br>`~/Music/._UG#_Store` (5 B)<br>`~/Pictures/._UG#_Store` (5 B)<br>`~/Videos/._UG#_Store` (5 B) | none | none | none |
| uhd | none | none | none | none |
| uhdm | none | none | none | none |
| uhubctl | none | none | none | none |
| unar | none | none | none | none |
| unbound | none | `etc/unbound` (66 KB) | none | none |
| unciv | `~/GameSettings.json` (134 B) | none | none | `~/.java`<br>`~/.local/share/applications` |
| uncrustify | none | none | none | none |
| uni | none | none | none | none |
| unison | `~/.unison` (94 B) | none | none | none |
| unisonlang | `~/.lesshst` (20 B)<br>`~/.local/share/unisonlanguage` (64 B)<br>`~/.unison` (404 KB) | none | `~/.local/share/unisonlanguage` (64 B)<br>`~/.unison` (404 KB) | none |
| universal-ctags | none | none | none | none |
| unixodbc | `~/.odbc.ini` (0 B) | `etc/ODBCDataSources` (0 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B) | none | none |
| unpaper | none | none | none | none |
| unrtf | none | none | none | none |
| unshield | none | none | none | none |
| unxip | none | none | none | none |
| unzip | none | none | none | none |
| upterm | none | none | `~/.upterm` (0 B)* | none |
| upx | none | none | none | none |
| urdfdom | none | none | none | none |
| uriparser | none | none | none | none |
| urlscan | none | none | none | none |
| urlview | none | `etc/urlview` (3 KB) | none | none |
| usage | none | none | none | none |
| usbtree | none | none | none | none |
| usbutils | none | none | none | none |
| util-linux | none | none | none | none |
| uutils-coreutils | none | none | none | none |
| uutils-diffutils | none | none | none | none |
| uutils-findutils | none | none | none | none |
| uuu | none | none | none | none |
| uv | none | none | `~/.local/share/uv` (1 B)* | none |
| uvicorn | none | none | none | none |
| uwsgi | none | `etc/security` (0 B)<br>`var/log/uwsgi.log` (1 KB) | none | none |
| v2ray | none | `etc/v2ray` (4 KB) | none | none |
| v8 | none | none | none | none |
| vacuum | none | none | none | none |
| vala | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | none | none |
| vale | none | none | `~/.config/vale` (0 B)*<br>`~/.local/share/vale` (0 B)* | none |
| valgrind | none | none | none | none |
| valkey | `~/dump.rdb` (89 B) | `etc/valkey-sentinel.conf` (14 KB)<br>`etc/valkey.conf` (141 KB)<br>`var/db` (89 B) | none | none |
| vals | none | none | none | none |
| vamp-plugin-sdk | none | none | none | none |
| vapor | none | none | none | none |
| vapoursynth | `~/.config/vapoursynth` (282 B) | none | `~/.config/vapoursynth` (282 B)* | none |
| varlock | none | none | `~/.config/varlock` (59 B)*<br>`~/.env.schema` (323 B)* | none |
| varnish | none | `etc/varnish` (1 KB)<br>`var/varnish` (0 B) | none | none |
| vault-cli | `~/.vault` (0 B) | none | none | none |
| vcluster | `~/.vcluster` (0 B) | none | `~/.vcluster` (0 B)* | none |
| vcpkg | `~/.vcpkg` (173 B) | none | `~/.cache/Microsoft` (36 B)<br>`~/.vcpkg` (173 B) | none |
| vde | none | none | none | none |
| vdirsyncer | none | none | `~/.config/vdirsyncer` (330 B)*<br>`~/.contacts` (248 B)*<br>`~/.vdirsyncer` (32 KB)* | none |
| vectorcraft-cli | none | none | none | none |
| vegeta | none | none | none | none |
| velero | none | none | `~/.config/velero` (17 B)* | none |
| verapdf | none | none | none | `~/.java` |
| verilator | none | none | none | none |
| verovio | none | none | none | none |
| versitygw | none | none | none | none |
| vespa-cli | `~/.vespa` (0 B) | none | `~/.cache/vespa` (0 B)* | none |
| vfox | none | none | `~/.vfox` (35 KB) | none |
| vgmstream | none | none | none | none |
| vhs | none | none | none | none |
| victorialogs | `~/victoria-logs-data` (0 B) | `var/victorialogs-data` (0 B) | none | none |
| victoriametrics | `~/victoria-metrics-data` (31 B) | `etc/victoriametrics` (134 B)<br>`var/victoriametrics-data` (2 MB) | none | none |
| viddy | `~/.local/share/viddy` (0 B) | none | `~/.local/share/viddy` (0 B)* | none |
| video-compare | none | none | none | none |
| vifm | `~/.config/vifm` (25 KB)<br>`~/.local/share/vifm` (0 B) | none | none | none |
| vim-classic | none | none | none | `~/.viminfo` |
| vim | none | none | none | `~/.viminfo` |
| vineflower | none | none | none | none |
| vips | none | `lib/gdk-pixbuf-2.0` (3 KB)<br>`share/mime` (3 MB) | none | none |
| virtctl | none | none | none | none |
| virtiofsd | none | none | none | none |
| virtualenv | none | none | `~/.cache/virtualenv` (6 MB)* | none |
| virtualenvwrapper | none | none | `~/.cache/python-entrypoints` (8 KB)<br>`~/.cache/virtualenv` (6 MB)*<br>`~/.virtualenvs` (6 MB) | none |
| virtualfish | none | `etc/fish` (425 B) | `~/.cache/fish` (0 B)*<br>`~/.cache/virtualenv` (6 MB)*<br>`~/.config/fish` (514 B)*<br>`~/.local/share/fish` (0 B)*<br>`~/.virtualenvs` (0 B)* | none |
| virustotal-cli | none | none | none | none |
| vis | none | none | none | none |
| visidata | `~/.local/share/visidata` (0 B) | none | none | none |
| vit | none | none | `~/.task` (44 KB)*<br>`~/.taskrc` (0 B)*<br>`~/.vit` (0 B)* | none |
| vite-plus | `~/.config/vite-plus` (26 B)<br>`~/.local/share/vite-plus` (26 B)<br>`~/.local/state/vite-plus` (26 B) | none | `~/.cache/pnpm` (37 MB)*<br>`~/.cache/vite-plus` (33 B)*<br>`~/.config/vite-plus` (17 KB)*<br>`~/.local/share/pnpm` (187 MB)*<br>`~/.local/share/vite-plus` (61 MB)*<br>`~/.local/state/vite-plus` (281 B)* | none |
| vite | `~/.vite` (0 B) | none | `~/.vite` (169 B) | none |
| vitess | none | none | none | none |
| vitetris | none | none | none | none |
| viu | none | none | none | none |
| vivid | none | none | none | none |
| vlang | none | none | none | none |
| vnstat | none | `etc/vnstat.conf` (7 KB)<br>`var/db` (68 KB)<br>`var/log/vnstat` (0 B)<br>`var/run/vnstat` (0 B) | none | none |
| vnu | none | none | none | none |
| volk | none | `lib/python3.15/site-packages/volk_modtool` (28 KB) | `~/.volk` (5 KB) | none |
| volta | `~/.volta` (306 B) | none | `~/.volta` (186 MB)* | none |
| vorbis-tools | none | none | none | none |
| vortix | `~/.config/vortix` (0 B) | `etc/libnl` (3 KB)<br>`etc/openvpn` (14 KB)<br>`etc/security` (0 B)<br>`etc/wireguard` (0 B)<br>`var/run/openvpn` (0 B) | `~/.config/vortix` (6 B)* | none |
| vpn-slice | none | none | none | none |
| vrc-get | none | none | none | none |
| vsce | none | none | none | none |
| vscode-langservers-extracted | none | none | none | none |
| vsearch | none | none | none | none |
| vtcode | `~/.config/vtcode` (543 B)<br>`~/.local/state/vtcode` (0 B) | none | none | none |
| vte3 | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (47 KB)<br>`share/icons/hicolor` (1 KB)<br>`share/mime` (3 MB) | none | none |
| vue-language-server | none | none | none | none |
| vulkan-tools | none | none | none | none |
| vultr-cli | none | none | none | none |
| vunnel | none | none | none | none |
| w3m | `~/.w3m` (0 B) | none | `~/.w3m` (0 B) | none |
| wabt | none | none | none | none |
| wails | none | none | `~/.config/go` (16 KB)* | none |
| wakatime-cli | `~/.wakatime` (447 B) | none | none | none |
| wakeonlan | none | none | none | none |
| walk | none | none | none | none |
| wally | none | none | `~/.cache/wally` (35 MB)* | none |
| wasm-bindgen | none | none | `~/.rustup` (698 MB) | none |
| wasm-pack | none | none | `~/.cache/.wasm-pack` (167 MB)<br>`~/.rustup` (599 MB) | none |
| wasm-tools | none | none | none | none |
| wasmer | `~/.wasmer` (0 B) | none | `~/.wasmer` (6 KB) | none |
| wasmtime | none | none | `~/.cache/wasmtime` (1 KB)* | none |
| watch | none | none | none | none |
| watchexec | none | none | none | none |
| watchman | `~/.local/state/watchman` (2 KB) | `lib/python3.15/site-packages/pywatchman` (114 KB) | none | none |
| watson | none | none | `~/.config/watson` (183 B)* | none |
| wavpack | none | none | none | none |
| wayland | none | none | none | none |
| wdiff | none | none | none | none |
| weasyprint | none | none | none | none |
| weave | none | none | `~/.git` (28 KB)*<br>`~/.gitattributes` (2 KB) | none |
| weaviate | `~/data` (96 KB) | none | none | none |
| web-ext | none | none | `~/.config/configstore` (55 B) | none |
| webdav | none | none | none | none |
| webp | none | none | none | none |
| webpack | none | none | none | none |
| websocat | none | none | none | none |
| weechat | `~/.config/weechat` (41 KB)<br>`~/.local/share/weechat` (666 B)<br>`~/.local/state/weechat` (3 KB) | none | `~/.cache/weechat` (0 B)*<br>`~/.config/weechat` (41 KB)*<br>`~/.local/share/weechat` (222 B)*<br>`~/.local/state/weechat` (4 KB)* | none |
| werf | none | none | `~/.git` (27 KB)*<br>`~/.werf` (77 B) | none |
| wgcf | none | none | none | none |
| wget | none | `etc/wgetrc` (5 KB) | none | none |
| whisper.cpp | none | none | none | `~/.config/pulse` |
| whistle | `~/.WhistleAppData` (0 B) | none | `~/.WhistleAppData` (4 KB)<br>`~/.startingAppData` (357 B) | none |
| whodb-cli | `~/.local/share/whodb` (0 B)<br>`~/.whodb-cli` (72 B) | none | `~/.local/share/whodb` (0 B)*<br>`~/.whodb-cli` (0 B) | none |
| whois | none | none | none | none |
| whosthere | `~/.config/whosthere` (3 KB)<br>`~/.local/state/whosthere` (4 MB) | none | `~/.config/whosthere` (3 KB)*<br>`~/.local/state/whosthere` (0 B)* | none |
| wik | none | none | `~/.cache/wik` (271 KB)* | none |
| wimlib | none | `etc/fuse.conf` (725 B)<br>`etc/init.d` (2 KB)<br>`etc/udev/rules.d/99-fuse3.rules` (28 B) | none | none |
| winetricks | none | none | none | none |
| wireguard-go | none | none | none | none |
| wireguard-tools | none | `etc/wireguard` (0 B) | none | none |
| wireshark | `~/ETH_CODE` (0 B)<br>`~/ETH_ETT` (0 B)<br>`~/ETH_ETTARR` (0 B)<br>`~/ETH_FT` (0 B)<br>`~/ETH_HANDOFF` (0 B)<br>`~/ETH_HDR` (0 B)<br>`~/ETH_HF` (0 B)<br>`~/ETH_HFARR` (0 B) | none | none | none |
| witr | none | none | none | none |
| woff2 | none | none | none | none |
| wolfssl | none | none | none | none |
| woodpecker-cli | none | none | `~/.config/woodpecker` (0 B)* | none |
| wordcraft-cli | none | none | none | none |
| workmux | `~/.local/state/workmux` (115 B) | none | `~/.local/state/workmux` (884 B)* | `~/.bash_history` |
| worktrunk | none | none | none | none |
| wp-cli | `~/.lesshst` (20 B) | `etc/ODBCDataSources` (0 B)<br>`etc/freetds.conf` (1 KB)<br>`etc/locales.conf` (370 B)<br>`etc/odbc.ini` (0 B)<br>`etc/odbcinst.ini` (0 B)<br>`etc/php` (166 KB)<br>`etc/pool.conf` (219 B)<br>`lib/php` (0 B)<br>`share/pear` (2 MB)<br>`var/db` (0 B)<br>`var/log/php-fpm.log` (0 B) | `~/.wp-cli` (42 MB) | none |
| wrangler | `~/.config/.wrangler` (20 KB) | none | `~/.config/.wrangler` (8 KB)<br>`~/.wrangler` (380 KB) | none |
| wrk | none | none | none | none |
| wrkflw | none | none | `~/.github` (110 B)* | none |
| wstunnel | none | none | none | none |
| wtfis | none | none | none | none |
| wtfutil | `~/.config/wtf` (2 KB) | none | none | none |
| wtype | none | none | none | none |
| wxwidgets | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| wxwidgets@3.2 | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (44 KB)<br>`share/icons/hicolor` (520 B)<br>`share/mime` (3 MB) | none | none |
| x-cmd | `~/.bashrc` (75 B)<br>`~/.shinit` (75 B)<br>`~/.x-cmd.root` (9 MB) | none | `~/.bashrc` (75 B)<br>`~/.shinit` (75 B)<br>`~/.x-cmd.root` (9 MB) | none |
| x11vnc | none | none | none | none |
| x264 | none | none | none | none |
| x265 | none | none | none | none |
| x3270 | `~/.x3270connect` (124 B) | none | none | none |
| x86_64-elf-binutils | `~/a.out` (416 B) | none | none | none |
| x86_64-elf-gcc | none | none | none | none |
| x86_64-elf-gdb | none | none | none | none |
| x86_64-linux-gnu-binutils | `~/a.out` (544 B) | none | none | none |
| xan | none | none | none | none |
| xapian | none | none | none | none |
| xcbeautify | none | none | none | none |
| xclip | none | none | none | none |
| xclogparser | none | none | none | none |
| xcsift | none | none | none | none |
| xdelta | none | none | none | none |
| xdg-ninja | none | none | `~/.config/glow` (468 B)* | none |
| xdotool | none | none | none | none |
| xerces-c | none | none | none | none |
| xeyes | none | none | none | none |
| xfr | none | none | none | none |
| xh | none | none | none | none |
| xk6 | none | none | `~/.config/go` (48 KB)* | none |
| xmake | `~/.xmake` (385 B) | none | none | none |
| xmlstarlet | none | none | none | none |
| xmlto | none | `etc/xml` (4 KB) | none | none |
| xmrig | none | none | none | none |
| xonsh | `~/.config/xonsh` (0 B)<br>`~/.local/share/xonsh` (22 KB) | none | `~/.config/xonsh` (0 B)*<br>`~/.local/share/xonsh` (0 B)* | none |
| xorriso | none | none | none | none |
| xplr | none | none | none | none |
| xq | none | none | none | none |
| xray | none | `etc/xray` (4 KB) | none | none |
| xrootd | none | none | none | none |
| xsel | none | none | none | none |
| xterm | none | none | none | none |
| xwin | none | none | `~/.xwin-cache` (1 GB)* | none |
| xxh | none | none | `~/.xxh` (7 B)* | none |
| xxhash | none | none | none | none |
| xz | none | none | none | none |
| yadm | `~/.config/yadm` (0 B)<br>`~/.local/share/yadm` (0 B) | none | `~/.config/yadm` (25 B)*<br>`~/.local/share/yadm` (27 KB)* | `~/.gnupg`<br>`~/.ssh` |
| yaegi | none | none | none | none |
| yajl | none | none | none | none |
| yaml-language-server | none | none | none | none |
| yamlfix | none | none | none | none |
| yamlfmt | none | none | none | none |
| yamllint | none | none | none | none |
| yamlresume | none | none | none | none |
| yara-x | none | none | none | none |
| yara | none | none | none | none |
| yarn | `~/.yarnrc` (116 B)<br>`~/node_modules` (184 B)<br>`~/yarn.lock` (86 B) | none | none | none |
| yasm | none | none | none | none |
| yaz | none | none | none | none |
| yazi | `~/.local/state/yazi` (0 B) | none | none | none |
| yewtube | `~/.config/mps-youtube` (2 KB)<br>`~/.mplayer` (44 B) | none | `~/.config/mps-youtube` (2 KB)*<br>`~/.mplayer` (44 B) | none |
| yj | none | none | none | none |
| ykman | none | `etc/default` (530 B) | none | none |
| yle-dl | none | none | none | none |
| yoke | none | none | none | none |
| yosys | `~/.local/state/yosys` (0 B) | none | `~/.local/state/yosys` (0 B)* | none |
| you-get | none | none | none | none |
| youtubedr | none | none | none | none |
| yq | none | none | none | none |
| yt-dlp | none | none | none | none |
| ytt | none | none | none | none |
| yubico-piv-tool | none | `etc/default` (530 B) | none | none |
| yubikey-agent | none | `etc/default` (530 B)<br>`var/run/yubikey-agent.sock` (0 B) | none | none |
| yutu | none | none | none | none |
| z3 | none | none | none | none |
| zabbix | none | `etc/zabbix` (19 KB) | none | none |
| zapp | none | none | none | none |
| zbar | none | `etc/dbus-1/system.d/org.linuxtv.Zbar.conf` (655 B) | none | none |
| zeek | none | `etc/networks.cfg` (436 B)<br>`etc/node.cfg` (651 B)<br>`etc/zeek` (7 KB)<br>`etc/zeekctl.cfg` (5 KB)<br>`etc/zkg` (370 B) | none | none |
| zellij | `~/.config/zellij` (16 KB) | none | `~/.cache/zellij` (0 B)* | none |
| zenith | none | none | none | none |
| zenity | none | `etc/clang` (0 B)<br>`lib/gdk-pixbuf-2.0` (3 KB)<br>`share/glib-2.0/schemas/gschemas.compiled` (3 KB)<br>`share/icons/hicolor` (664 B)<br>`share/mime` (3 MB) | none | none |
| zero | `~/.config/zero` (6 B)<br>`~/.local/state/gh` (36 B) | none | none | none |
| zeroclaw | `~/.zeroclaw` (430 KB) | `var/zeroclaw` (426 KB) | none | none |
| zeromq | none | none | none | none |
| zig | none | `etc/clang` (0 B) | none | none |
| zint | none | none | none | none |
| zip | none | none | none | none |
| zizmor | none | none | none | none |
| zk | none | none | `~/.zk` (94 KB) | none |
| zls | none | `etc/clang` (0 B) | `~/.cache/zls` (277 B)* | none |
| zmap | none | none | none | none |
| zola | none | none | none | none |
| zookeeper | none | `etc/zookeeper` (6 KB)<br>`var/log/zookeeper` (0 B)<br>`var/run/zookeeper` (478 B) | none | none |
| zopfli | none | none | none | none |
| zot | `~/.local/state/zot` (475 KB) | none | none | none |
| zoxide | none | none | `~/.local/share/zoxide` (24 B)* | none |
| zpaqfranz | none | none | none | none |
| zplug | none | none | none | none |
| zrok | none | none | none | none |
| zsh-patina | none | none | none | none |
| zsh | none | none | none | none |
| zsign | none | none | none | none |
| zstd | none | none | none | none |
| zuban | none | none | none | none |
| zxc | none | none | none | none |
| zxing-cpp | none | none | none | none |
