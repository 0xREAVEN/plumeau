import os
import subprocess
from datetime import date, datetime
from pathlib import Path

import pytest

from plumeau import flatpak
from plumeau.model import Caution, Confidence
from plumeau.selection import preselected

# Tests never run the real flatpak command nor read the real home folder:
# they use a temporary folder as home and a fake list of installed apps.


@pytest.fixture(autouse=True)
def fake_home(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Make the temporary folder the home folder of every test here."""
    monkeypatch.setenv("HOME", str(tmp_path))
    # The tests themselves may run in a container, as in the CI.
    monkeypatch.setattr(flatpak, "CONTAINER_MARKS", [])
    # They would point to the real Flatpak folder of whoever runs the tests.
    monkeypatch.delenv("XDG_DATA_HOME", raising=False)
    monkeypatch.delenv("FLATPAK_USER_DIR", raising=False)


def fake_installed(monkeypatch: pytest.MonkeyPatch, apps: set[str] | None) -> None:
    monkeypatch.setattr(flatpak, "installed_apps", lambda: apps)


def make_app_data(home: Path, app_id: str) -> Path:
    folder = home / ".var" / "app" / app_id
    for name in ["cache", "config", "data"]:  # as Flatpak does at each start
        (folder / name).mkdir(parents=True)
    (folder / "config" / "settings.ini").write_text("a" * 100)
    (folder / "notes.txt").write_text("b" * 20)
    return folder


def fake_flatpak_command(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, script: str
) -> None:
    """Put a fake flatpak executable first and alone on the PATH."""
    command = tmp_path / "bin" / "flatpak"
    command.parent.mkdir()
    command.write_text("#!/bin/sh\n" + script)
    command.chmod(0o755)
    monkeypatch.setenv("PATH", str(command.parent))


def test_data_of_uninstalled_app_is_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    folder = make_app_data(tmp_path, "org.videolan.VLC")
    noon = datetime(2026, 3, 12, 12).timestamp()
    for path in [folder, folder / "config", *folder.rglob("*")]:
        os.utime(path, (noon, noon))
    fake_installed(monkeypatch, set())

    [residue] = flatpak.scan()

    assert residue.path == folder
    assert residue.size == 120  # files in subfolders count too
    assert residue.origin == "org.videolan.VLC"
    # Flatpak cannot tell "uninstalled" from "not installed yet", e.g. after
    # installing the system again with the same /home: never pre-selected.
    assert residue.confidence is Confidence.LIKELY
    assert not preselected(residue)
    assert residue.caution is Caution.NORMAL
    assert residue.backend == "flatpak"
    assert residue.modified == date(2026, 3, 12)
    assert residue.needs_root is False


@pytest.mark.parametrize("error", [PermissionError(13, "no"), OSError(5, "bad disk")])
def test_unreadable_subfolder_is_mentioned_and_a_disk_error_stops(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, error: OSError
) -> None:
    # A subfolder we may not open (e.g. chmod 000) hides its size: the
    # summary would show too small a size (safety rule 5), so say it. A
    # disk error, on the other hand, stops the scan.
    # The tests may run as root, who can open anything: fake the refusal.
    folder = make_app_data(tmp_path, "org.videolan.VLC")
    locked = folder / "config"
    scandir = os.scandir

    def refuse(path: Path) -> object:
        if Path(path) == locked:
            raise error
        return scandir(path)

    monkeypatch.setattr(os, "scandir", refuse)
    fake_installed(monkeypatch, set())

    if isinstance(error, PermissionError):
        [residue] = flatpak.scan()
        assert "it takes more space than shown" in residue.reason
    else:
        with pytest.raises(OSError, match="bad disk"):
            flatpak.scan()


def test_data_of_installed_app_is_not_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    make_app_data(tmp_path, "org.videolan.VLC")
    make_app_data(tmp_path, "org.gnome.Maps")
    fake_installed(monkeypatch, {"org.videolan.VLC"})

    assert [r.origin for r in flatpak.scan()] == ["org.gnome.Maps"]


def test_nothing_is_reported_without_flatpak(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Safety rule 4: without Flatpak we cannot confirm, so we do not guess.
    make_app_data(tmp_path, "org.videolan.VLC")
    fake_installed(monkeypatch, None)

    assert flatpak.scan() == []


def test_home_without_flatpak_data_gives_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    fake_installed(monkeypatch, set())

    assert flatpak.scan() == []


def test_home_of_another_user_gives_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # "sudo plumeau scan" may keep HOME: root's flatpak list does not know
    # the apps the user installed for themselves (safety rule 4).
    make_app_data(tmp_path, "org.videolan.VLC")
    fake_installed(monkeypatch, set())
    someone_else = os.getuid() + 1
    monkeypatch.setattr("os.getuid", lambda: someone_else)

    assert flatpak.scan() == []


def test_stray_files_and_links_are_ignored(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    app_data = tmp_path / ".var" / "app"
    app_data.mkdir(parents=True)
    (app_data / "stray.txt").write_text("x")
    # A link to real app data kept elsewhere, e.g. on a bigger disk. It is
    # never followed: a link may point anywhere.
    elsewhere = make_app_data(tmp_path / "disk", "org.example.Link")
    (app_data / "org.example.Link").symlink_to(elsewhere)
    fake_installed(monkeypatch, set())

    assert flatpak.scan() == []


def test_scan_changes_nothing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # Safety rule 1: the scan is read only.
    make_app_data(tmp_path, "org.videolan.VLC")
    fake_installed(monkeypatch, set())

    def snapshot() -> dict[Path, tuple[int, int]]:
        return {
            path: (path.lstat().st_size, path.lstat().st_mtime_ns)
            for path in tmp_path.rglob("*")
        }

    before = snapshot()
    flatpak.scan()
    assert snapshot() == before


def test_installed_apps_reads_the_flatpak_list(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    fake_flatpak_command(
        tmp_path, monkeypatch, "printf 'org.videolan.VLC\\norg.gnome.Maps\\n'"
    )
    monkeypatch.setattr(flatpak, "former_ids", set)

    assert flatpak.installed_apps() == {"org.videolan.VLC", "org.gnome.Maps"}


def test_installed_apps_is_none_without_flatpak(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("PATH", str(tmp_path))

    assert flatpak.installed_apps() is None


def test_failing_flatpak_stops_the_scan(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # An error must not look like "no app installed", which would report
    # the data of every app as a leftover.
    make_app_data(tmp_path, "org.videolan.VLC")
    fake_flatpak_command(tmp_path, monkeypatch, "exit 1")

    with pytest.raises(subprocess.CalledProcessError):
        flatpak.scan()


def test_folder_not_named_like_an_app_is_not_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Flatpak only creates folders named after an app ID. Anything else
    # was put there by the user or another program: not ours to judge.
    for name in ["my backup", "notes", "org.videolan", ".hidden.folder.x"]:
        make_app_data(tmp_path, name)
    fake_installed(monkeypatch, set())

    assert flatpak.scan() == []


def test_inside_a_container_nothing_is_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # In a Distrobox, the home is the real one but flatpak only lists the
    # apps of the container: all the real apps would look uninstalled.
    make_app_data(tmp_path, "org.videolan.VLC")
    fake_flatpak_command(tmp_path, monkeypatch, "exit 0\n")
    mark = tmp_path / "containerenv"
    mark.write_text("")
    monkeypatch.setattr(flatpak, "CONTAINER_MARKS", [mark])

    assert flatpak.scan() == []


def test_unexpected_flatpak_output_stops_the_scan(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A header or a message from a future Flatpak is not an app ID: taken
    # as one, the real apps would look uninstalled.
    fake_flatpak_command(
        tmp_path, monkeypatch, "printf 'Application ID\\norg.videolan.VLC\\n'"
    )

    with pytest.raises(ValueError, match="unexpected output of flatpak list"):
        flatpak.installed_apps()


@pytest.mark.parametrize("installation", ["system", ".local/share/flatpak"])
def test_data_of_a_renamed_app_is_not_reported(
    installation: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # After "flatpak update" renamed the app, its data waits under the old
    # name until the app is started. The app is still installed, for the
    # whole system or for the user only.
    make_app_data(tmp_path, "app.devsuite.Manuals")
    make_app_data(tmp_path, "org.videolan.VLC")
    fake_flatpak_command(
        tmp_path,
        monkeypatch,
        f"""case "$1" in
list) echo org.gnome.Manuals ;;
--installations) echo "{tmp_path}/system" ;;
esac""",
    )
    app = tmp_path / installation / "app" / "org.gnome.Manuals"
    deploy = app / "x86_64" / "stable" / "active" / "deploy"
    deploy.parent.mkdir(parents=True)
    # The same layout as a real file: texts that end with a zero byte.
    deploy.write_bytes(
        b"flathub\0\x01\xffprevious-ids\0\0\0\0app.devsuite.Manuals\0\x15\0as"
    )

    assert [r.origin for r in flatpak.scan()] == ["org.videolan.VLC"]


def test_failing_installations_command_stops_the_scan(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Without the former names, data still in use would look left over.
    make_app_data(tmp_path, "org.videolan.VLC")
    fake_flatpak_command(tmp_path, monkeypatch, '[ "$1" = list ]')

    with pytest.raises(subprocess.CalledProcessError):
        flatpak.scan()


def test_folder_of_an_app_that_never_ran_is_not_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Safety rule 4. Seen on new systems where no Flatpak app was ever
    # installed: KDE Plasma prepares folders for the browsers it knows, and
    # Bazzite ships one for virt-manager.
    app_data = tmp_path / ".var" / "app"
    hosts = "native-messaging-hosts/org.kde.plasma.browser_integration.json"
    for file in [
        "org.mozilla.firefox/plasma-browser-integration-host",
        f"org.mozilla.firefox/.mozilla/{hosts}",
        "com.google.Chrome/plasma-browser-integration-host",
        "com.google.Chrome/config/google-chrome/NativeMessagingHosts/host.json",
        "org.virt_manager.virt-manager/config/glib-2.0/settings/keyfile",
    ]:
        (app_data / file).parent.mkdir(parents=True, exist_ok=True)
        (app_data / file).write_text("x")
    make_app_data(tmp_path, "org.videolan.VLC")
    fake_installed(monkeypatch, set())

    assert [r.origin for r in flatpak.scan()] == ["org.videolan.VLC"]
