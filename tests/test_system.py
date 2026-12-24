import os
import signal
import sys
import tarfile
from dataclasses import replace
from datetime import date
from pathlib import Path

import pytest
from test_plugins import PACMAN_PLUGIN, install_package

from plumeau import deb, flatpak, plugins, rpm, system
from plumeau.model import Caution, Confidence, Residue, from_json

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


def test_backup_keeps_extended_attributes(tmp_path: Path) -> None:
    # Access lists and SELinux labels are stored the same way, but not
    # every system can set them: tests/integration.sh checks access lists.
    conf = tmp_path / "vlcrc"
    conf.write_text("x")
    try:
        os.setxattr(conf, "user.plumeau", b"kept")
    except OSError:
        pytest.skip("no extended attributes on this disk")

    archive = system.backup_and_remove([conf], tmp_path / "backups")

    with tarfile.open(archive) as tar:
        [member] = tar.getmembers()
    assert member.pax_headers["SCHILY.xattr.user.plumeau"] == "kept"


def test_ctrl_c_does_not_stop_the_deletions_halfway(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Ctrl+C in the terminal reaches the root helper too. Once the backup
    # is made, stopping would leave some files deleted and the archive
    # never named: the helper finishes instead.
    first, second = tmp_path / "a", tmp_path / "b"
    first.write_text("x")
    second.write_text("y")
    unlink = Path.unlink

    def unlink_then_ctrl_c(path: Path) -> None:
        unlink(path)
        os.kill(os.getpid(), signal.SIGINT)

    monkeypatch.setattr(Path, "unlink", unlink_then_ctrl_c)

    system.backup_and_remove([first, second], tmp_path / "backups")

    assert not first.exists()
    assert not second.exists()
    # Ctrl+C works again afterwards.
    assert signal.getsignal(signal.SIGINT) is signal.default_int_handler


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
    # As root, the paths it is given are checked against a fresh scan: any
    # other path, e.g. /etc/passwd, is refused.
    conf, other = tmp_path / "vlcrc", tmp_path / "passwd"
    conf.write_text("x")
    other.write_text("x")
    monkeypatch.setattr("os.geteuid", lambda: 0)
    monkeypatch.setattr(plugins, "scan", lambda _disabled: [system_leftover(conf)])
    monkeypatch.setattr(system, "BACKUPS", tmp_path / "backups")

    assert system.main([str(other)]) == 1
    assert f"{other}: not found as a leftover" in capsys.readouterr().err
    assert other.exists()
    assert not (tmp_path / "backups").exists()

    # It stays, and does not keep the confirmed ones from being removed:
    # e.g. a package installed again since the scan of the user.
    assert system.main([str(other), str(conf)]) == 0
    archive, refusal = capsys.readouterr().out.splitlines()
    assert refusal.startswith(f"{other}: not found as a leftover")
    assert other.exists()
    assert not conf.exists()
    with tarfile.open(archive) as tar:
        assert tar.getnames() == [str(conf).lstrip("/")]


def test_without_a_path_nothing_is_done(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    # An empty archive could pass for a backup.
    monkeypatch.setattr("os.geteuid", lambda: 0)
    monkeypatch.setattr(plugins, "scan", lambda _disabled: [])
    monkeypatch.setattr(system, "BACKUPS", tmp_path / "backups")

    assert system.main([]) == 1

    assert "no path" in capsys.readouterr().err
    assert not (tmp_path / "backups").exists()


def test_root_leaves_home_items_to_the_trash(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Safety rule 6: what is not a system file goes to the trash of its
    # user. Root never deletes it, even if the scan made as root reports it.
    item = tmp_path / "settings"
    item.write_text("x")
    found = replace(system_leftover(item), needs_root=False)
    monkeypatch.setattr("os.geteuid", lambda: 0)
    monkeypatch.setattr(plugins, "scan", lambda _disabled: [found])
    monkeypatch.setattr(system, "BACKUPS", tmp_path / "backups")

    assert system.main([str(item)]) == 1

    assert item.exists()
    assert not (tmp_path / "backups").exists()


def test_check_lists_system_leftovers_and_changes_nothing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    # "--check": as root, list what root can see, e.g. in /etc/sudoers.d,
    # for the window. Read only; home items of root are left out.
    conf = tmp_path / "sudoers.d" / "tool"
    conf.parent.mkdir()
    conf.write_text("x")
    system_file = Residue(
        path=conf,
        size=1,
        origin="tool",
        description="",
        reason="",
        confidence=Confidence.CERTAIN,
        caution=Caution.NORMAL,
        backend="deb",
        modified=date(2026, 3, 12),
        needs_root=True,
    )
    roots_home = replace(system_file, path=tmp_path / "app", needs_root=False)
    monkeypatch.setattr("os.geteuid", lambda: 0)
    monkeypatch.setattr(plugins, "scan", lambda _d: [system_file, roots_home])
    monkeypatch.setattr(system, "BACKUPS", tmp_path / "backups")

    assert system.main(["--check"]) == 0

    assert from_json(capsys.readouterr().out) == [system_file]
    assert conf.exists()
    assert not (tmp_path / "backups").exists()


def test_two_backups_in_the_same_second_are_both_kept(tmp_path: Path) -> None:
    archives = set()
    for name in ("a", "b", "c"):
        (tmp_path / name).write_text("x")
        archives.add(system.backup_and_remove([tmp_path / name], tmp_path / "backups"))

    assert len(archives) == 3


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
    # The pacman plugin reports /etc/foo.conf.pacsave as a system leftover.
    # As root, it is not even loaded, so that path is refused.
    install_package(tmp_path, monkeypatch, "pacman", PACMAN_PLUGIN)
    monkeypatch.delitem(sys.modules, "plumeau_pacman", raising=False)
    monkeypatch.setattr(deb, "scan", list)
    monkeypatch.setattr(flatpak, "scan", list)
    monkeypatch.setattr(rpm, "scan", list)
    monkeypatch.setattr("os.geteuid", lambda: 0)
    monkeypatch.setattr(system, "BACKUPS", tmp_path / "backups")

    assert system.main(["/etc/foo.conf.pacsave"]) == 1

    assert "not found as a leftover" in capsys.readouterr().err
    assert "plumeau_pacman" not in sys.modules


def test_root_never_deletes_a_folder(tmp_path: Path) -> None:
    folder = tmp_path / "etc" / "vlc"
    folder.mkdir(parents=True)
    (folder / "vlcrc").write_text("x")

    with pytest.raises(OSError, match="not a file"):
        system.backup_and_remove([folder], tmp_path / "backups")

    assert (folder / "vlcrc").exists()
    assert not (tmp_path / "backups").exists()


def test_refusal_of_an_odd_name_can_be_printed(tmp_path: Path) -> None:
    # The refusals are printed after the deletions: a name that is not
    # valid UTF-8, shown as it is, would stop that print with an error.
    folder = tmp_path / os.fsdecode(b"caf\xff")
    folder.mkdir()

    with pytest.raises(OSError, match="not a file") as refusal:
        system.check_safe(folder)

    assert str(refusal.value).endswith("caf\\xff")


def test_refuses_a_file_in_a_folder_others_can_change(tmp_path: Path) -> None:
    # Anyone could replace "shared/vlc" by a link to another place between
    # the scan and the deletion: root must touch nothing there.
    shared = tmp_path / "shared"
    (shared / "vlc").mkdir(parents=True)
    conf = shared / "vlc" / "vlcrc"
    conf.write_text("x")
    shared.chmod(0o777)

    with pytest.raises(OSError, match="others can change it"):
        system.backup_and_remove([conf], tmp_path / "backups")

    assert conf.exists()
    assert not (tmp_path / "backups").exists()


def test_accepts_a_shared_folder_with_the_sticky_bit(tmp_path: Path) -> None:
    # Like /tmp: writable by all, but nobody may rename what is not theirs.
    shared = tmp_path / "shared"
    shared.mkdir()
    conf = shared / "vlcrc"
    conf.write_text("x")
    shared.chmod(0o1777)

    system.backup_and_remove([conf], tmp_path / "backups")

    assert not conf.exists()


def test_deletes_a_link_but_not_what_it_points_to(tmp_path: Path) -> None:
    script = tmp_path / "nginx"
    script.write_text("x")
    link = tmp_path / "S01nginx"
    link.symlink_to("nginx")

    archive = system.backup_and_remove([link], tmp_path / "backups")

    assert not link.is_symlink()
    assert script.exists()
    with tarfile.open(archive) as tar:
        [member] = tar.getmembers()
    assert member.issym()
    assert member.linkname == "nginx"


def test_refuses_a_path_through_a_link(tmp_path: Path) -> None:
    real = tmp_path / "real"
    real.mkdir()
    (real / "vlcrc").write_text("x")
    (tmp_path / "etc").symlink_to(real)

    with pytest.raises(OSError, match="others can change it"):
        system.backup_and_remove([tmp_path / "etc" / "vlcrc"], tmp_path / "backups")

    assert (real / "vlcrc").exists()


def test_existing_backup_folder_is_closed_again(tmp_path: Path) -> None:
    # Safety rule 7: the archives may hold secrets, even if someone made
    # the folder readable by all.
    backups = tmp_path / "backups"
    backups.mkdir(mode=0o755)
    backups.chmod(0o755)
    conf = tmp_path / "vlcrc"
    conf.write_text("secret")

    system.backup_and_remove([conf], backups)

    assert backups.stat().st_mode & 0o777 == 0o700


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


def test_a_path_given_twice_is_removed_once(tmp_path: Path) -> None:
    conf = tmp_path / "vlcrc"
    conf.write_text("x")

    archive = system.backup_and_remove([conf, conf], tmp_path / "backups")

    assert not conf.exists()
    with tarfile.open(archive) as tar:
        assert tar.getnames() == [str(conf).lstrip("/")]


def test_failed_deletion_says_where_the_backup_is(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Safety rule 7: if a file cannot be deleted after the backup (e.g. it
    # is marked immutable), the files before it are gone: the user must
    # learn where they are saved.
    first, second = tmp_path / "a", tmp_path / "b"
    first.write_text("x")
    second.write_text("y")
    unlink = Path.unlink

    def refuse_b(path: Path, missing_ok: bool = False) -> None:
        if path == second:
            raise PermissionError(1, "Operation not permitted", str(path))
        unlink(path, missing_ok)

    monkeypatch.setattr(Path, "unlink", refuse_b)

    with pytest.raises(OSError, match="backup of all of them: .*plumeau-"):
        system.backup_and_remove([first, second], tmp_path / "backups")
    assert not first.exists()


def test_failed_backup_leaves_no_archive_and_deletes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Half an archive could pass for a backup.
    # A fake tar, alone on the PATH, that stops halfway.
    tar = tmp_path / "bin" / "tar"
    tar.parent.mkdir()
    tar.write_text("#!/bin/sh\necho half; echo No space left >&2; exit 2\n")
    tar.chmod(0o755)
    monkeypatch.setenv("PATH", str(tar.parent))
    conf = tmp_path / "vlcrc"
    conf.write_text("x")

    with pytest.raises(OSError, match="No space left"):
        system.backup_and_remove([conf], tmp_path / "backups")

    assert conf.exists()
    assert list((tmp_path / "backups").iterdir()) == []


def system_leftover(path: Path) -> Residue:
    return Residue(
        path=path,
        size=1,
        origin="tool",
        description="",
        reason="",
        confidence=Confidence.CERTAIN,
        caution=Caution.NORMAL,
        backend="deb",
        modified=date(2026, 3, 12),
        needs_root=True,
    )


def test_a_file_that_is_refused_does_not_keep_the_others(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    # Seen on Debian 13: /etc/redis belongs to the account "redis", which
    # can change it. Its files stay, the other packages' are removed.
    good, bad = tmp_path / "nanorc", tmp_path / "redis" / "redis.conf"
    bad.parent.mkdir()
    good.write_text("x")
    bad.write_text("x")
    bad.parent.chmod(0o770)
    monkeypatch.setattr("os.geteuid", lambda: 0)
    monkeypatch.setattr(system, "BACKUPS", tmp_path / "backups")
    found = [system_leftover(good), system_leftover(bad)]
    monkeypatch.setattr(plugins, "scan", lambda _disabled: found)

    assert system.main([str(bad), str(good)]) == 0

    archive, refusal = capsys.readouterr().out.splitlines()
    assert Path(archive).exists()
    assert refusal.startswith(f"{bad}: its folder")
    assert bad.exists()
    assert not good.exists()

    # Alone, it is an error, and no empty archive is made.
    assert system.main([str(bad)]) == 1
    assert f"{bad}: its folder" in capsys.readouterr().err
    assert list((tmp_path / "backups").iterdir()) == [Path(archive)]


def test_ctrl_c_before_the_deletion_is_said_without_a_traceback(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def interrupted(_disabled: set[str]) -> list[Residue]:
        raise KeyboardInterrupt

    monkeypatch.setattr("os.geteuid", lambda: 0)
    monkeypatch.setattr(plugins, "scan", interrupted)

    assert system.main(["/etc/vlc/vlcrc"]) == 1
    assert capsys.readouterr().err == "Cancelled: system files kept.\n"
