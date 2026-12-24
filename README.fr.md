<div align="center">

<img src="packaging/io.github._0xREAVEN.Plumeau.svg" alt="Le logo de Plumeau : un plumeau qui dépoussière un dossier bleu" width="128">

# Plumeau

**Trouver, comprendre et supprimer les fichiers laissés par les logiciels désinstallés sous Linux.**

[English](README.md) · **Français**

[![CI](https://github.com/0xREAVEN/plumeau/actions/workflows/ci.yml/badge.svg?branch=dev)](https://github.com/0xREAVEN/plumeau/actions/workflows/ci.yml)
[![Licence : GPL-3.0-or-later](https://img.shields.io/badge/licence-GPL--3.0--or--later-blue)](LICENSE)

<img src="docs/screenshots/window.fr.png" alt="La fenêtre de Plumeau : les résidus regroupés par logiciel, avec leur chemin, leur taille et la raison de leur détection" width="720">

</div>

Désinstaller un logiciel efface rarement tout : des fichiers de
configuration restent dans `/etc`, des données d'applis restent dans votre
dossier personnel. Plumeau liste ces résidus, indique d'où vient chacun et
avec quel degré de certitude, et ne supprime que ce que vous sélectionnez.

> [!WARNING]
> Plumeau est en début de développement et n'a pas encore de version
> publiée. Essayez-le sur une machine que vous savez réparer.

**Sommaire :** [Ce qu'il trouve](#ce-quil-trouve) ·
[Sécurité](#sécurité) ·
[Installer](#installer) ·
[Utiliser](#utiliser) ·
[Remettre des fichiers en place](#remettre-des-fichiers-en-place) ·
[Ce qu'il ne fait pas](#ce-quil-ne-fait-pas) ·
[Supprimer Plumeau](#supprimer-plumeau) ·
[Greffons](#greffons) ·
[Développement](#développement)

## Ce qu'il trouve

La première version vise Debian 13 et Bazzite.

| Source | Résidus | Confiance |
|---|---|---|
| Paquets Debian (`deb`) | Fichiers de configuration des paquets désinstallés mais pas purgés, et les liens vers eux | certain |
| Applis Flatpak (`flatpak`) | Données dans `~/.var/app` des applis qui ne sont pas installées | probable |
| Paquets rpm sur Bazzite (`rpm`) | Fichiers de configuration que vous avez modifiés, de paquets retirés depuis l'image système précédente | certain |
| Paquets rpm sur Fedora (`rpm`) | Copies `.rpmsave` et `.rpmnew` dans `/etc` qui n'appartiennent à aucun paquet installé | incertain |

[Ce que rpm laisse derrière lui](docs/rpm.md) (en anglais) explique la
différence entre Fedora et Bazzite.

Le niveau de confiance décide de ce qui est coché d'avance :

- **certain** : votre système confirme que le logiciel a été désinstallé.
  Il ne peut pas savoir si vous voulez encore ses fichiers : vérifiez
  avant de supprimer. Seul ce niveau peut être coché d'avance.
- **probable** : plusieurs indices concordent, mais rien ne le confirme.
  Flatpak sait qu'une appli n'est pas installée, pas que vous l'avez
  désinstallée : elle peut manquer seulement pour l'instant, par exemple
  après une réinstallation du système qui a gardé `/home`.
- **incertain** : origine inconnue, ou un seul indice. Dans le doute,
  gardez-le.

## Sécurité

- L'analyse ne fait que lire, sans droits d'administrateur.
- Rien n'est supprimé avant que vous ayez vu un résumé et confirmé.
- Les fichiers de votre dossier personnel vont à la corbeille.
- Les fichiers système sont d'abord sauvegardés dans une archive, dans
  `/var/backups/plumeau`, que Plumeau n'efface jamais. Votre mot de passe
  administrateur n'est demandé qu'à ce moment-là, ou si vous demandez à la
  fenêtre de vérifier des dossiers que seul root peut ouvrir.
- Si un greffon échoue, l'analyse s'arrête avec une erreur au lieu
  d'afficher une liste partielle. Les fichiers qui n'ont pas pu être
  vérifiés sont nommés.
- Plumeau ne se connecte jamais à internet.

[SECURITY.md](SECURITY.md) (en anglais) décrit le modèle de menace, les
limites connues et comment signaler un problème.

## Installer

| Votre système | Conseillé |
|---|---|
| Debian 13 | [Paquet Debian](#paquet-debian) |
| Bazzite, Fedora 42 ou plus récent, Ubuntu 25.04 ou plus récent | [AppImage](#appimage) |
| Vous voulez suivre le code au fil des changements | [pipx](#pipx) |

En attendant la première version, le paquet Debian et l'AppImage se
téléchargent depuis GitHub Actions, ce qui demande d'être connecté à
GitHub.

### Paquet Debian

Ouvrez la dernière
[exécution de la CI sur `dev`](https://github.com/0xREAVEN/plumeau/actions/workflows/ci.yml?query=branch%3Adev),
téléchargez `plumeau-deb` dans ses artefacts et décompressez-le, puis :

```sh
sha256sum -c SHA256SUMS   # vérifie que le téléchargement est intact
sudo apt install ./plumeau_*.deb
```

C'est aussi la façon la plus sûre de supprimer des fichiers système. Le
programme lancé en root, `/usr/libexec/plumeau-system`, est installé là où
seul root peut le modifier. Avec pipx ou l'AppImage seuls, root lance
Plumeau depuis un endroit que votre compte peut modifier : un programme
qui aurait déjà pris le contrôle de votre compte pourrait devenir root la
prochaine fois que vous tapez votre mot de passe. Une fois le paquet
installé, les versions pipx et AppImage utilisent aussi son programme.

### AppImage

Un seul fichier qui contient tout (Python, GTK 4, libadwaita), rien à
installer. Ouvrez la dernière
[exécution AppImage](https://github.com/0xREAVEN/plumeau/actions/workflows/appimage.yml),
téléchargez son artefact et décompressez-le, puis :

```sh
sha256sum -c SHA256SUMS            # vérifie que le téléchargement est intact
chmod +x Plumeau-x86_64.AppImage
./Plumeau-x86_64.AppImage          # la fenêtre
./Plumeau-x86_64.AppImage scan     # la ligne de commande
```

Elle demande glibc 2.41 ou plus récent : elle ne démarre donc pas sur
Debian 12 ni sur Ubuntu 24.04 LTS.

<details>
<summary>Mises à jour et licences de l'AppImage</summary>

Une fois que Plumeau aura des versions publiées sur GitHub, un
gestionnaire d'AppImage comme
[Gear Lever](https://flathub.org/apps/it.mijorus.gearlever) ou
[AppImageUpdate](https://github.com/AppImageCommunity/AppImageUpdate)
trouvera la dernière et ne téléchargera que ce qui a changé.

L'AppImage contient une centaine de paquets Debian, chacun avec sa propre
licence libre. Cette commande écrit le texte des licences, les versions
exactes et l'endroit où trouver le code source dans
`squashfs-root/usr/share/doc` (commencez par `plumeau/THIRD-PARTY`) :

```sh
./Plumeau-x86_64.AppImage --appimage-extract usr/share/doc
```

</details>

### pipx

[pipx](https://pipx.pypa.io) installe Plumeau depuis la branche `dev`,
dans son propre environnement. Il faut Python 3.13 ou plus récent et Git.
GTK vient du système, pas de pip : `--system-site-packages` y donne accès.

Sur Debian 13 :

```sh
sudo apt install pipx git python3-gi gir1.2-gtk-4.0 gir1.2-adw-1
pipx ensurepath   # puis ouvrez un nouveau terminal
pipx install --system-site-packages git+https://github.com/0xREAVEN/plumeau@dev
```

Sur Bazzite, avec le Homebrew fourni. Le Python du système est celui qui
voit GTK :

```sh
brew install pipx
pipx ensurepath   # puis ouvrez un nouveau terminal
pipx install --python /usr/bin/python3 --system-site-packages git+https://github.com/0xREAVEN/plumeau@dev
```

Pour mettre à jour, relancez la même commande `pipx install` avec
`--force`.

<details>
<summary>Si <code>plumeau-gtk</code> dit que GTK ou libadwaita manque</summary>

La fenêtre demande GTK 4 et libadwaita 1.6 ou plus récent (Debian 13 a la
1.7). Vous pouvez l'essayer dans un Distrobox Debian 13, mais pas pour de
vrais résultats : Plumeau n'y voit que les paquets du conteneur, et le
greffon Flatpak ne signale rien, car un conteneur ne peut pas savoir
quelles applis le vrai système possède.

</details>

### Flatpak (prévu)

Une appli Flatpak tourne dans un bac à sable : elle ne voit ni la base de
paquets du système, ni les données des autres applis Flatpak, et ne peut
pas demander le mot de passe administrateur. Un Flatpak de Plumeau devra
lancer des commandes hors de son bac à sable, une permission large que
Flathub examine de près.

## Utiliser

Les messages sont en français ou en anglais, selon la langue de votre
session.

### La fenêtre

Ouvrez Plumeau depuis le menu des applications, ou lancez `plumeau-gtk`.
Analysez, lisez ce qu'est chaque résidu, cochez ce que vous voulez
supprimer, puis appuyez sur Supprimer. Un résumé dit ce qui va où et
demande confirmation avant toute suppression.

<div align="center">
<img src="docs/screenshots/confirm.fr.png" alt="Avant de supprimer, Plumeau dit ce qui va où et demande confirmation" width="560">
</div>

### La ligne de commande

```sh
plumeau scan              # liste lisible, regroupée par logiciel
plumeau scan --json       # JSON stable, pour les scripts
plumeau clean --dry-run   # ce que clean supprimerait, sans rien supprimer
plumeau clean             # montre ce qui va être supprimé, demande, puis supprime
```

`plumeau scan` affiche, pour chaque résidu, son chemin, sa taille, son
niveau de confiance, sa date et la raison de sa détection :

```text
apache2
  /etc/apache2/apache2.conf  (7.2 kB, certain, 2026-03-12, deb)
    Fichier de configuration du paquet apache2
    Le paquet apache2 a été désinstallé mais sa configuration a été gardée

org.gimp.GIMP
  ~/.var/app/org.gimp.GIMP  (2.4 MB, probable, 2026-03-12, flatpak)
    Données de l'appli Flatpak org.gimp.GIMP
    L'appli Flatpak org.gimp.GIMP n'est pas installée sur ce système

Résidus : 2, taille totale : 2.4 MB
```

Seul, `plumeau clean` ne prend que les résidus que la fenêtre coche
d'avance. Pour en supprimer d'autres, nommez-les :

```sh
plumeau clean ~/.var/app/org.gimp.GIMP
```

La suppression des fichiers système passe par pkexec
(`sudo apt install pkexec` s'il manque).

| Code de sortie | Signification |
|---|---|
| 0 | Réussite |
| 1 | L'analyse a échoué (aucune liste n'est affichée), ou un élément n'a pas pu être supprimé |
| 2 | Erreur d'utilisation |
| 130 | Interrompu avec Ctrl+C |

### En SSH et sur un serveur

Tout sauf la fenêtre fonctionne dans un terminal. En SSH, `plumeau clean`
demande votre mot de passe dans le terminal même, et `sudo plumeau clean`
fonctionne aussi. Sans terminal, par exemple depuis cron, personne ne peut
taper le mot de passe : utilisez `plumeau scan --json` pour des rapports.

### Libérer l'espace disque

Les fichiers à la corbeille occupent encore de la place tant que vous ne
l'avez pas vidée. Sur un système avec des instantanés (Btrfs sur Bazzite
ou Fedora, Timeshift, Snapper), ils restent aussi dans les instantanés
pris avant, jusqu'à ce que ceux-ci soient supprimés.

## Remettre des fichiers en place

**Fichiers de votre dossier personnel :** restaurez-les depuis la
corbeille.

**Fichiers système :** extrayez l'archive depuis `/`. Plumeau affiche
cette commande après une suppression :

```sh
sudo tar -xzf /var/backups/plumeau/plumeau-<date>.tar.gz -C / \
    --acls --xattrs --xattrs-include='*' --selinux
```

Les options de la seconde ligne remettent aussi les listes de contrôle
d'accès, les attributs étendus et les étiquettes SELinux.

**Si vous réinstallez un paquet Debian**, dpkg croit qu'un fichier de
configuration absent est votre choix, et ne le remet pas. Cette option le
fait (remplacez `<package>` par le nom du paquet) :

```sh
sudo apt install -o Dpkg::Options::=--force-confmiss <package>
```

Quelques liens peuvent encore manquer, comme
`/etc/nginx/sites-enabled/default`, que nginx ne crée qu'à sa première
installation. L'archive les contient aussi.

## Ce qu'il ne fait pas

Plumeau ne supprime jamais un logiciel encore installé, ni ses fichiers.
Pour les autres nettoyages, votre système a déjà le bon outil :

| Vous voulez supprimer | Utilisez |
|---|---|
| Les paquets dont plus rien n'a besoin, les anciens noyaux | `sudo apt autoremove` |
| Les environnements Flatpak qu'aucune appli n'utilise plus | `flatpak uninstall --unused` |
| Les paquets téléchargés | `sudo apt clean` |
| Les caches, l'historique du navigateur, les journaux | BleachBit, ou les réglages de votre bureau |
| Les anciens instantanés ou déploiements de Bazzite | votre outil d'instantanés, `rpm-ostree cleanup` |

## Supprimer Plumeau

Utilisez la ligne qui correspond à votre installation. Pour l'AppImage,
supprimez le fichier.

```sh
sudo apt purge plumeau
pipx uninstall plumeau
```

Plumeau ne garde ni réglages ni cache. Deux choses restent, parce que vous
pouvez encore en avoir besoin : ce qu'il a mis à la corbeille, et les
archives des fichiers système supprimés. Ces archives sont votre seul
moyen de revenir en arrière. Quand vous n'en avez plus besoin :

```sh
sudo rm -r /var/backups/plumeau
```

## Greffons

Chaque gestionnaire de paquets est pris en charge par un greffon. Tout le
monde peut en écrire un pour un autre gestionnaire et le publier
séparément : voir [Écrire un greffon](docs/plugins.md) (en anglais). Ce
que trouve un greffon tiers est signalé comme tel et n'est jamais coché
d'avance, et Plumeau ne donne jamais les droits d'administrateur à son
code : le programme qui supprime les fichiers système ne lance que les
greffons de Plumeau.

Pour ignorer un greffon : `plumeau scan --disable <greffon>`.

## Développement

Il faut Python 3.13 ou plus récent, et les outils gettext pour les tests
de traduction (`sudo apt install gettext` sur Debian).

```sh
git clone --branch dev https://github.com/0xREAVEN/plumeau.git
cd plumeau
python3 -m venv .venv
. .venv/bin/activate
pip install -e . --group dev
```

Lancez les mêmes vérifications que la CI :

```sh
ruff check
ruff format --check
mypy src tests tools
pytest
```

La CI désinstalle aussi de vrais paquets dans des conteneurs Debian et
Fedora, puis vérifie que Plumeau trouve et supprime ce qu'ils ont laissé
(`tests/integration.sh` et `tests/integration-rpm.sh`). Ces scripts
refusent de tourner hors d'un conteneur.

### Construire les paquets

Le paquet Debian, dans un conteneur ou une machine Debian 13 :

```sh
sudo apt install build-essential debhelper dh-python pybuild-plugin-pyproject python3-all python3-setuptools
dpkg-buildpackage -us -uc -b
```

L'AppImage :

```sh
docker run --rm -v "$PWD:/src" -w /src debian:13 packaging/appimage/build.sh
```

### Traductions

Les messages sont écrits en anglais dans le code, sous la forme
`_("...")`, et traduits dans `po/<langue>.po`. Après l'ajout ou la
modification d'un message :

```sh
xgettext --language=Python --keyword=_ -o /tmp/plumeau.pot src/plumeau/*.py
msgmerge --update po/fr.po /tmp/plumeau.pot   # puis traduisez dans po/fr.po
msgfmt -o src/plumeau/locale/fr/LC_MESSAGES/plumeau.mo po/fr.po
```

Les tests échouent si un message n'est pas traduit ou si le fichier `.mo`
compilé n'est pas à jour. Ce README existe aussi en anglais, la version de
référence : modifiez `README.md` et `README.fr.md` dans la même pull
request.

## Contribuer

Les rapports de bug, les fiches d'applis et le code sont les bienvenus,
en anglais : voir [CONTRIBUTING.md](CONTRIBUTING.md). Avant de coller la
sortie de Plumeau dans un ticket, relisez-la : elle liste des logiciels
que vous avez installés par le passé.

## Licence

[GPL-3.0-or-later](LICENSE)
