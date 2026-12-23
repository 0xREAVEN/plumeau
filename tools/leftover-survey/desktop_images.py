"""The live images that survey_desktop.py measures, Debian family."""

from dataclasses import dataclass


@dataclass(frozen=True)
class System:
    """One live image.

    `session`: name of the file in /usr/share/xsessions or wayland-sessions
    that the login screen starts by default. `process`: the program that proves
    the desktop really ran.
    """

    url: str
    session: str
    process: str


DEBIAN = (
    "https://cdimage.debian.org/debian-cd/current-live/amd64/iso-hybrid/"
    "debian-live-13.8.0-amd64-{}.iso"
)
MINT = "https://mirrors.edge.kernel.org/linuxmint/{}-64bit.iso"
UBUNTU = "https://releases.ubuntu.com/{}/ubuntu-{}-desktop-amd64.iso"
FLAVOUR = (
    "https://cdimage.ubuntu.com/{0}/releases/{1}/release/{0}-{2}-desktop-amd64.iso"
)
ZORIN = "https://mirrors.edge.kernel.org/zorinos-isos/18/Zorin-OS-18.2-{}-64-bit.iso"

# An image keeps the system that the installer copies in one file, or, for some
# of Ubuntu's, in two layers (bottom one first). Their third layer is for the
# live session only.
SINGLE = "filesystem.squashfs"
TWO_LAYERS = ["casper/minimal.squashfs", "casper/minimal.standard.squashfs"]


def flavour(name: str, session: str, process: str) -> System:
    return System(FLAVOUR.format(name, "26.04", "26.04.1"), session, process)


SYSTEMS = {
    "debian-13-gnome": System(DEBIAN.format("gnome"), "gnome", "gnome-shell"),
    "debian-13-kde": System(DEBIAN.format("kde"), "plasma", "plasmashell"),
    "debian-13-xfce": System(DEBIAN.format("xfce"), "xfce", "xfce4-panel"),
    "debian-13-cinnamon": System(DEBIAN.format("cinnamon"), "cinnamon", "cinnamon"),
    "debian-13-mate": System(DEBIAN.format("mate"), "mate", "mate-panel"),
    "debian-13-lxqt": System(DEBIAN.format("lxqt"), "lxqt", "lxqt-panel"),
    "debian-13-lxde": System(DEBIAN.format("lxde"), "LXDE", "lxpanel"),
    "mint-27-cinnamon": System(
        MINT.format("stable/27/linuxmint-27-cinnamon"), "cinnamon", "cinnamon"
    ),
    "mint-27-mate": System(
        MINT.format("stable/27/linuxmint-27-mate"), "mate", "mate-panel"
    ),
    "mint-27-xfce": System(
        MINT.format("stable/27/linuxmint-27-xfce"), "xfce", "xfce4-panel"
    ),
    "lmde-7-cinnamon": System(
        MINT.format("debian/lmde-7-cinnamon"), "cinnamon", "cinnamon"
    ),
    "ubuntu-26.04": System(UBUNTU.format("26.04", "26.04.1"), "ubuntu", "gnome-shell"),
    "ubuntu-24.04": System(
        UBUNTU.format("24.04", "24.04.5.1"), "ubuntu", "gnome-shell"
    ),
    "ubuntu-26.10": System(UBUNTU.format("26.10", "26.10"), "ubuntu", "gnome-shell"),
    "kubuntu-26.04": flavour("kubuntu", "plasma", "plasmashell"),
    "xubuntu-26.04": flavour("xubuntu", "xubuntu", "xfce4-panel"),
    "lubuntu-26.04": flavour("lubuntu", "Lubuntu", "lxqt-panel"),
    "ubuntu-budgie-26.04": flavour("ubuntu-budgie", "budgie-desktop", "labwc"),
    "ubuntucinnamon-26.04": flavour("ubuntucinnamon", "cinnamon", "cinnamon"),
    "ubuntu-unity-26.04": System(
        FLAVOUR.format("ubuntu-unity", "26.04", "26.04"), "unity", "compiz"
    ),
    "ubuntu-mate-24.04": System(
        FLAVOUR.format("ubuntu-mate", "24.04", "24.04.5"), "mate", "mate-panel"
    ),
    "ubuntukylin-26.04": flavour("ubuntukylin", "ukui", "ukui-panel"),
    "ubuntustudio-26.04": flavour("ubuntustudio", "plasma", "plasmashell"),
    "edubuntu-26.04": flavour("edubuntu", "ubuntu", "gnome-shell"),
    "zorin-18-core": System(ZORIN.format("Core"), "zorin", "gnome-shell"),
    "zorin-18-lite": System(ZORIN.format("Lite"), "zorin-os-lite", "xfce4-panel"),
    "popos-24.04": System(
        "https://iso.pop-os.org/24.04/amd64/generic/29/"
        "pop-os_24.04_amd64_generic_29.iso",
        "cosmic",
        "cosmic-panel",
    ),
    # The download link changes every hour: get the image by hand from this page
    # and save it as out/images/elementary-8.1.iso before `fetch`.
    "elementary-8.1": System("https://elementary.io/", "pantheon", "gala"),
}
