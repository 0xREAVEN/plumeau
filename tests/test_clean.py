import os
from datetime import date
from pathlib import Path
from typing import Any, Self

import pytest

from plumeau import clean, plugins
from plumeau.model import Caution, Confidence, Residue, to_json


def residue(path: Path, needs_root: bool = False) -> Residue:
    return Residue(
        path=path,
        size=100,
        origin="vlc",
        description="Configuration of vlc",
        reason="vlc was removed",
        confidence=Confidence.CERTAIN,
        caution=Caution.NORMAL,
        backend="deb",
        modified=date(2026, 3, 12),
        needs_root=needs_root,
    )


@pytest.fixture
def trash_dir(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    return tmp_path / "data" / "Trash"


@pytest.fixture(autouse=True)
def scan_again(monkeypatch: pytest.MonkeyPatch) -> list[Residue]:
    """The leftovers that the new scan made by clean() finds.

    A test that removes home files adds them here.
    """
    found: list[Residue] = []
    monkeypatch.setattr(plugins, "scan", lambda _disabled: found)
    return found


# Safety rule 6: files of the home go to the trash, never deleted for good.


def test_trash_moves_the_folder_and_remembers_where_it_was(
    tmp_path: Path, trash_dir: Path
) -> None:
    folder = tmp_path / "app data"
    folder.mkdir()
    (folder / "settings").write_text("x")

    clean.trash(folder)

    assert not folder.exists()
    assert (trash_dir / "files" / "app data" / "settings").read_text() == "x"
    info = (trash_dir / "info" / "app data.trashinfo").read_text()
    # The space is written %20, as the specification asks.
    assert f"Path={tmp_path}/app%20data\n" in info
    assert info.startswith("[Trash Info]\n")
    assert "DeletionDate=" in info
    # A note for the file manager, not a program: never executable.
    mode = (trash_dir / "info" / "app data.trashinfo").stat().st_mode
    assert mode & 0o777 == 0o600


def test_trash_never_overwrites_an_item_already_in_the_trash(
    tmp_path: Path, trash_dir: Path
) -> None:
    for content in ["first", "second"]:
        (tmp_path / "vlcrc").write_text(content)
        clean.trash(tmp_path / "vlcrc")

    assert (trash_dir / "files" / "vlcrc").read_text() == "first"
    assert (trash_dir / "files" / "vlcrc.2").read_text() == "second"
    assert (trash_dir / "info" / "vlcrc.2.trashinfo").exists()


def test_trash_failure_leaves_the_item_and_no_info(
    tmp_path: Path, trash_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    item = tmp_path / "vlcrc"
    item.write_text("x")

    def cross_device(*_args: Any) -> None:
        raise OSError(18, "Invalid cross-device link")

    monkeypatch.setattr("os.rename", cross_device)

    with pytest.raises(OSError):
        clean.trash(item)

    assert item.exists()
    assert list((trash_dir / "info").iterdir()) == []


def test_clean_sends_home_files_to_the_trash(
    tmp_path: Path, trash_dir: Path, scan_again: list[Residue]
) -> None:
    item = tmp_path / "vlcrc"
    item.write_text("x")
    scan_again.append(residue(item))

    assert clean.clean([residue(item)]) == ([], None)

    assert not item.exists()


def test_clean_reports_what_could_not_be_trashed(
    tmp_path: Path, trash_dir: Path
) -> None:
    errors, backup = clean.clean([residue(tmp_path / "gone")])

    assert len(errors) == 1
    assert errors[0].startswith(f"{tmp_path / 'gone'}: ")
    assert backup is None


def test_item_on_another_disk_stays_and_says_why(
    tmp_path: Path,
    trash_dir: Path,
    scan_again: list[Residue],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    item = tmp_path / "vlcrc"
    item.write_text("x")
    scan_again.append(residue(item))

    def cross_device(*_args: Any) -> None:
        raise OSError(18, "Invalid cross-device link")

    monkeypatch.setattr("os.rename", cross_device)

    errors, _backup = clean.clean([residue(item)])

    assert errors == [f"{item}: it is on another disk than the trash, left in place"]
    assert item.exists()


def test_notes_say_how_to_restore_and_reinstall() -> None:
    backup = Path("/var/backups/plumeau/a.tar.gz")
    selected = [
        residue(Path("/etc/vlc/vlcrc"), needs_root=True),
        residue(Path("/etc/vlc/other"), needs_root=True),
    ]

    assert clean.notes(selected, backup) == [
        f"Backup of the system files: {backup}",
        (
            f"To put them back: sudo tar -xzf {backup} -C / "
            "--acls --xattrs --xattrs-include='*' --selinux"
        ),
        (
            "To install vlc again and get back the configuration files, use: "
            "sudo apt install -o Dpkg::Options::=--force-confmiss vlc"
        ),
    ]


def test_notes_without_deb_files_give_no_apt_command() -> None:
    other = Residue(
        **{**vars(residue(Path("/etc/x"), needs_root=True)), "backend": "other"}
    )

    assert len(clean.notes([other], Path("/b.tar.gz"))) == 2


def test_notes_say_the_trash_does_not_free_space_yet() -> None:
    # Safety rule 5: what the user is told must be true. A trashed folder
    # still takes its space until the trash is emptied.
    trashed = residue(Path("/home/a/.var/app/org.videolan.VLC"))

    assert clean.notes([trashed], None) == [
        "Items moved to the trash still take disk space until you empty it."
    ]
    assert clean.notes([residue(Path("/etc/x"), needs_root=True)], None) == []


# Safety rule 7: system files go through pkexec, which asks for the password.


def fake_pkexec(
    monkeypatch: pytest.MonkeyPatch, code: int, out: str = "", err: str = ""
) -> list[list[str]]:
    monkeypatch.delenv("PLUMEAU_APPIMAGE", raising=False)  # tests may run in one
    # As on a machine without the Debian package, whatever this one has.
    monkeypatch.setattr(clean, "HELPER", Path("/nonexistent/plumeau-system"))
    commands: list[list[str]] = []

    class Process:
        """Stands for the running pkexec: what subprocess.Popen returns."""

        returncode = code

        def __init__(self, command: list[str], **_kwargs: Any) -> None:
            commands.append(command)

        def __enter__(self) -> Self:
            return self

        def __exit__(self, *_args: object) -> None:
            pass

        def communicate(self) -> tuple[str, str]:
            return out, err

    monkeypatch.setattr("subprocess.Popen", Process)
    return commands


def test_clean_hands_system_files_to_pkexec(monkeypatch: pytest.MonkeyPatch) -> None:
    commands = fake_pkexec(monkeypatch, 0, "/var/backups/plumeau/a.tar.gz\n")

    errors, backup = clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert errors == []
    assert backup == Path("/var/backups/plumeau/a.tar.gz")
    assert commands[0][0] == "pkexec"
    assert commands[0][2:] == ["-I", "-m", "plumeau.system", "/etc/vlc/vlcrc"]


def test_refused_password_keeps_system_files(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_pkexec(monkeypatch, 126)

    errors, backup = clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert errors == ["Administrator password not given: system files kept."]
    assert backup is None


def test_failure_as_root_is_reported(monkeypatch: pytest.MonkeyPatch) -> None:
    fake_pkexec(monkeypatch, 1, err="not a system leftover: /etc/vlc/vlcrc\n")

    errors, _backup = clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert errors == ["not a system leftover: /etc/vlc/vlcrc"]


def test_missing_pkexec_says_what_to_install(monkeypatch: pytest.MonkeyPatch) -> None:
    def missing(*_args: Any, **_kwargs: Any) -> None:
        raise FileNotFoundError("pkexec")

    monkeypatch.setattr("subprocess.Popen", missing)

    errors, _backup = clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert "sudo apt install pkexec" in errors[0]


def test_inside_an_appimage_root_starts_the_appimage(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    commands = fake_pkexec(monkeypatch, 0, "/var/backups/plumeau/a.tar.gz\n")
    monkeypatch.setenv("PLUMEAU_APPIMAGE", "/home/a/Plumeau.AppImage")

    clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert commands[0] == [
        "pkexec",
        "/home/a/Plumeau.AppImage",
        "--system",
        "/etc/vlc/vlcrc",
    ]


def test_another_appimage_is_never_started_as_root(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # APPIMAGE is inherited, e.g. from a terminal that is itself an
    # AppImage: root must not start that file.
    commands = fake_pkexec(monkeypatch, 0, "/var/backups/plumeau/a.tar.gz\n")
    monkeypatch.setenv("APPIMAGE", "/home/a/Terminal.AppImage")

    clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert "/home/a/Terminal.AppImage" not in commands[0]


def test_trash_is_private_and_skips_names_taken_by_broken_links(
    tmp_path: Path, trash_dir: Path
) -> None:
    (trash_dir / "files").mkdir(parents=True)
    (trash_dir / "files" / "vlcrc").symlink_to(tmp_path / "missing")
    (trash_dir / "info").mkdir()
    # An info file without its item, as another program may leave for an
    # instant: the name is taken too.
    (trash_dir / "info" / "vlcrc.2.trashinfo").write_text("")
    (tmp_path / "vlcrc").write_text("x")

    clean.trash(tmp_path / "vlcrc")

    assert (trash_dir / "files" / "vlcrc").is_symlink()
    assert (trash_dir / "files" / "vlcrc.3").read_text() == "x"


def test_new_trash_can_only_be_read_by_the_user(
    tmp_path: Path, trash_dir: Path
) -> None:
    (tmp_path / "vlcrc").write_text("x")

    clean.trash(tmp_path / "vlcrc")

    assert trash_dir.stat().st_mode & 0o777 == 0o700


def test_pkexec_own_failure_is_reported_as_it_is(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # 127: pkexec could not ask, e.g. no polkit on this machine, or the
    # password was wrong. Say what pkexec said, not "password not given".
    fake_pkexec(monkeypatch, 127, err="Error getting authority\n")

    errors, backup = clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert errors == ["Error getting authority"]
    assert backup is None


def test_with_the_debian_package_root_runs_its_helper(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Even inside an AppImage: the helper can only be changed by root.
    commands = fake_pkexec(monkeypatch, 0, "/var/backups/plumeau/a.tar.gz\n")
    monkeypatch.setenv("PLUMEAU_APPIMAGE", "/home/a/Plumeau.AppImage")
    helper = tmp_path / "plumeau-system"
    helper.write_text("")
    monkeypatch.setattr(clean, "HELPER", helper)

    clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert commands[0] == ["pkexec", str(helper), "/etc/vlc/vlcrc"]


def test_trash_takes_a_name_that_is_not_utf8(tmp_path: Path, trash_dir: Path) -> None:
    # A file name is bytes, and may hold some that are not valid UTF-8
    # (here 0xff). The trash must take it, and remember its real bytes.
    item = tmp_path / os.fsdecode(b"caf\xff")
    item.write_text("x")

    clean.trash(item)

    assert not item.exists()
    info = (trash_dir / "info" / f"{item.name}.trashinfo").read_text()
    assert f"Path={tmp_path}/caf%FF\n" in info


def test_ctrl_c_while_root_removes_still_reports_the_backup(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Ctrl+C reaches pkexec and plumeau at once. The root helper finishes
    # its work: plumeau must wait for it and give the path of the backup,
    # not stop with a traceback.
    script = tmp_path / "pkexec"
    script.write_text(
        "#!/bin/sh\n"
        "kill -INT $PPID\n"  # the Ctrl+C, sent to plumeau
        "/bin/sleep 0.2\n"  # the helper goes on, then ends
        "echo /var/backups/plumeau/a.tar.gz\n"
    )
    script.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path))
    monkeypatch.setattr(clean, "HELPER", Path("/nonexistent/plumeau-system"))
    monkeypatch.delenv("PLUMEAU_APPIMAGE", raising=False)

    errors, backup = clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert errors == []
    assert backup == Path("/var/backups/plumeau/a.tar.gz")


def test_check_as_root_asks_pkexec_to_read_only(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    found = residue(Path("/etc/sudoers.d/vlc"), needs_root=True)
    commands = fake_pkexec(monkeypatch, 0, to_json([found]))

    residues, problem = clean.check_as_root()

    assert commands[0][-1] == "--check"
    assert problem == ""
    assert residues == [found]


def test_check_as_root_without_the_password_goes_on_without(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    fake_pkexec(monkeypatch, 126)

    residues, problem = clean.check_as_root()

    assert residues == []
    assert problem == "Administrator password not given: those files were not checked."


def test_app_installed_again_since_the_scan_keeps_its_data(
    tmp_path: Path, trash_dir: Path, scan_again: list[Residue]
) -> None:
    # The window stayed open since its scan, and the user installed the
    # app again meanwhile: its folder is in use, no longer a leftover.
    old, back = tmp_path / "old", tmp_path / "back"
    old.mkdir()
    back.mkdir()
    scan_again.append(residue(old))

    errors, _backup = clean.clean([residue(old), residue(back)])

    assert errors == [f"{back}: no longer a leftover, left in place"]
    assert back.exists()
    assert not old.exists()


def test_only_the_plugins_that_found_the_items_scan_again(
    tmp_path: Path, trash_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The user may have disabled another plugin because it fails.
    asked: list[set[str]] = []

    def scan(disabled: set[str]) -> list[Residue]:
        asked.append(disabled)
        return []

    monkeypatch.setattr(plugins, "scan", scan)

    clean.clean([residue(tmp_path / "x")])

    assert asked == [{"flatpak", "rpm"}]


def test_home_files_stay_when_the_new_scan_fails(
    tmp_path: Path, trash_dir: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    def fail(_disabled: set[str]) -> list[Residue]:
        raise plugins.PluginError("flatpak: broken")

    monkeypatch.setattr(plugins, "scan", fail)
    item = tmp_path / "x"
    item.write_text("x")

    assert clean.clean([residue(item)]) == (["flatpak: broken"], None)
    assert item.exists()


def test_files_refused_by_root_are_reported_with_the_backup(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    fake_pkexec(monkeypatch, 0, "/var/backups/plumeau/a.tar.gz\n/etc/redis/x: no\n")

    errors, backup = clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert errors == ["/etc/redis/x: no"]
    assert backup == Path("/var/backups/plumeau/a.tar.gz")


def test_nothing_is_said_about_the_trash_when_nothing_went_there(
    tmp_path: Path,
) -> None:
    still_there = tmp_path / "vlcrc"
    still_there.write_text("x")

    assert clean.notes([residue(still_there)], None) == []


@pytest.mark.parametrize("value", ["", "relative/folder"])
def test_trash_ignores_a_data_folder_that_is_not_absolute(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, value: str
) -> None:
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("XDG_DATA_HOME", value)
    monkeypatch.chdir(tmp_path)
    (tmp_path / "vlcrc").write_text("x")

    clean.trash(tmp_path / "vlcrc")

    trash = tmp_path / ".local" / "share" / "Trash"
    assert (trash / "files" / "vlcrc").exists()
