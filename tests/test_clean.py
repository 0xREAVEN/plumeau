import subprocess
from datetime import date
from pathlib import Path
from typing import Any

import pytest

from plumeau import clean
from plumeau.model import Caution, Confidence, Residue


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


def test_clean_sends_home_files_to_the_trash(tmp_path: Path, trash_dir: Path) -> None:
    item = tmp_path / "vlcrc"
    item.write_text("x")

    assert clean.clean([residue(item)]) == ([], None)

    assert not item.exists()


def test_clean_reports_what_could_not_be_trashed(
    tmp_path: Path, trash_dir: Path
) -> None:
    errors, backup = clean.clean([residue(tmp_path / "gone")])

    assert len(errors) == 1
    assert errors[0].startswith(f"{tmp_path / 'gone'}: ")
    assert backup is None


# Safety rule 7: system files go through pkexec, which asks for the password.


def fake_pkexec(
    monkeypatch: pytest.MonkeyPatch, code: int, out: str = "", err: str = ""
) -> list[list[str]]:
    monkeypatch.delenv("APPIMAGE", raising=False)  # tests may run in one
    commands = []

    def run(command: list[str], **_kwargs: Any) -> Any:
        commands.append(command)
        return subprocess.CompletedProcess(command, code, out, err)

    monkeypatch.setattr("subprocess.run", run)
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

    monkeypatch.setattr("subprocess.run", missing)

    errors, _backup = clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert "sudo apt install pkexec" in errors[0]


def test_inside_an_appimage_root_starts_the_appimage(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    commands = fake_pkexec(monkeypatch, 0, "/var/backups/plumeau/a.tar.gz\n")
    monkeypatch.setenv("APPIMAGE", "/home/a/Plumeau.AppImage")

    clean.clean([residue(Path("/etc/vlc/vlcrc"), needs_root=True)])

    assert commands[0] == [
        "pkexec",
        "/home/a/Plumeau.AppImage",
        "--system",
        "/etc/vlc/vlcrc",
    ]
