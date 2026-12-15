import sys
import tarfile
from datetime import date
from pathlib import Path

import pytest
from test_plugins import RPM_PLUGIN, install_package

from plumeau import deb, flatpak, plugins, system
from plumeau.model import Caution, Confidence, Residue

# Safety rule 7: system files are backed up before they are deleted.


def test_backup_then_delete(tmp_path: Path) -> None:
    conf = tmp_path / "etc" / "vlcrc"
    conf.parent.mkdir()
    conf.write_text("x")
    other = tmp_path / "etc" / "vlc.d" / "a"
    other.parent.mkdir()
    other.write_text("y")

    archive = system.backup_and_remove([conf, other], tmp_path / "backups")

    assert not conf.exists()
    assert not other.exists()
    assert archive.parent == tmp_path / "backups"
    with tarfile.open(archive) as tar:
        names = tar.getnames()
    assert str(conf).lstrip("/") in names
    assert str(other).lstrip("/") in names


def test_nothing_deleted_if_the_backup_fails(tmp_path: Path) -> None:
    conf = tmp_path / "vlcrc"
    conf.write_text("x")
    not_a_folder = tmp_path / "file"
    not_a_folder.write_text("")

    with pytest.raises(OSError):
        system.backup_and_remove([conf], not_a_folder / "backups")

    assert conf.exists()


def test_refuses_to_run_without_root(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr("os.geteuid", lambda: 1000)

    assert system.main(["/etc/vlc/vlcrc"]) == 1
    assert "root" in capsys.readouterr().err


def test_removes_only_what_a_new_scan_confirms(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    # As root, the paths it is given are checked against a fresh scan:
    # any other path, e.g. /etc/passwd, is refused and nothing is removed.
    conf = tmp_path / "vlcrc"
    conf.write_text("x")
    found = Residue(
        path=conf,
        size=1,
        origin="vlc",
        description="",
        reason="",
        confidence=Confidence.CERTAIN,
        caution=Caution.NORMAL,
        backend="deb",
        modified=date(2026, 3, 12),
        needs_root=True,
    )
    monkeypatch.setattr("os.geteuid", lambda: 0)
    monkeypatch.setattr(plugins, "scan", lambda _disabled: [found])
    monkeypatch.setattr(system, "BACKUPS", tmp_path / "backups")

    assert system.main([str(conf), "/etc/passwd"]) == 1
    assert "not a system leftover: /etc/passwd" in capsys.readouterr().err
    assert conf.exists()

    assert system.main([str(conf)]) == 0
    assert capsys.readouterr().out.startswith(str(tmp_path / "backups"))
    assert not conf.exists()


def test_only_root_can_read_the_backup(tmp_path: Path) -> None:
    conf = tmp_path / "vlcrc"
    conf.write_text("secret")

    archive = system.backup_and_remove([conf], tmp_path / "backups")

    assert archive.stat().st_mode & 0o777 == 0o600
    assert archive.parent.stat().st_mode & 0o777 == 0o700


def test_third_party_plugins_never_run_as_root(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    # The rpm plugin reports /etc/foo.conf.rpmsave as a system leftover.
    # As root, it is not even loaded, so that path is refused.
    install_package(tmp_path, monkeypatch, "rpm", RPM_PLUGIN)
    monkeypatch.delitem(sys.modules, "plumeau_rpm", raising=False)
    monkeypatch.setattr(deb, "scan", list)
    monkeypatch.setattr(flatpak, "scan", list)
    monkeypatch.setattr("os.geteuid", lambda: 0)
    monkeypatch.setattr(system, "BACKUPS", tmp_path / "backups")

    assert system.main(["/etc/foo.conf.rpmsave"]) == 1

    assert "not a system leftover" in capsys.readouterr().err
    assert "plumeau_rpm" not in sys.modules


def test_root_never_deletes_a_folder(tmp_path: Path) -> None:
    folder = tmp_path / "etc" / "vlc"
    folder.mkdir(parents=True)
    (folder / "vlcrc").write_text("x")

    with pytest.raises(OSError):
        system.backup_and_remove([folder], tmp_path / "backups")

    assert (folder / "vlcrc").exists()


def test_failed_scan_as_root_removes_nothing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    def fail(_disabled: set[str]) -> list[Residue]:
        raise plugins.PluginError("deb: database locked")

    monkeypatch.setattr("os.geteuid", lambda: 0)
    monkeypatch.setattr(plugins, "scan", fail)
    monkeypatch.setattr(system, "BACKUPS", tmp_path / "backups")

    assert system.main(["/etc/vlc/vlcrc"]) == 1

    assert "database locked" in capsys.readouterr().err
    assert not (tmp_path / "backups").exists()
