import json
import os
import subprocess
from datetime import date, datetime
from pathlib import Path

import pytest

from plumeau import rpm
from plumeau.model import Caution, Confidence

# Tests never run the real rpm nor read the real /etc: fake rpm and
# rpm-ostree commands print what a system would, about files that live in
# a temporary folder. The two cases were measured first (docs/rpm.md).


@pytest.fixture
def etc(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Use a temporary /etc, /usr/etc and /ostree/deploy, on a plain Fedora."""
    monkeypatch.setattr(rpm, "ETC", tmp_path / "etc")
    monkeypatch.setattr(rpm, "USR_ETC", tmp_path / "usr" / "etc")
    monkeypatch.setattr(rpm, "DEPLOY", tmp_path / "ostree" / "deploy")
    monkeypatch.setattr(rpm, "OSTREE_BOOTED", tmp_path / "ostree-booted")
    (tmp_path / "etc").mkdir()
    (tmp_path / "bin").mkdir()
    monkeypatch.setenv("PATH", str(tmp_path / "bin"))
    return tmp_path / "etc"


def fake_command(tmp_path: Path, name: str, script: str) -> None:
    command = tmp_path / "bin" / name
    command.write_text(f"#!/bin/sh\n{script}\n")
    command.chmod(0o755)


def fake_rpm(tmp_path: Path, current: str, older: str = "") -> None:
    """A fake rpm: the database of the running system, or with --root, of
    the older image."""
    (tmp_path / "current").write_text(current)
    (tmp_path / "older").write_text(older)
    fake_command(
        tmp_path,
        "rpm",
        f'if [ "$1" = --root ]; then /bin/cat {tmp_path / "older"}; '
        f"else /bin/cat {tmp_path / 'current'}; fi",
    )


def bazzite(tmp_path: Path, images: list[dict[str, object]] | None = None) -> Path:
    """Turn the fake system into an image-based one, return the older image."""
    (tmp_path / "ostree-booted").touch()
    if images is None:
        images = [
            {"booted": True, "osname": "bazzite", "checksum": "bbb", "serial": 0},
            {"booted": False, "osname": "bazzite", "checksum": "aaa", "serial": 0},
        ]
    (tmp_path / "status.json").write_text(json.dumps({"deployments": images}))
    fake_command(tmp_path, "rpm-ostree", f"/bin/cat {tmp_path / 'status.json'}")
    return tmp_path / "ostree" / "deploy" / "bazzite" / "deploy" / "aaa.0"


def make_file(path: Path, size: int) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("x" * size)
    return path


# What any real system has: at least one installed package.
BASH = "bash\t\t/usr/bin/bash\n"


def test_rpmsave_of_removed_package_is_reported_with_unknown_origin(
    tmp_path: Path, etc: Path
) -> None:
    # Measured on Fedora 43: "dnf remove vsftpd" after a change to
    # vsftpd.conf leaves /etc/vsftpd/vsftpd.conf.rpmsave.
    saved = make_file(etc / "vsftpd" / "vsftpd.conf.rpmsave", 48)
    noon = datetime(2026, 3, 12, 12).timestamp()
    os.utime(saved, (noon, noon))
    fake_rpm(tmp_path, BASH)

    [residue] = rpm.scan()

    assert residue.path == saved
    assert residue.size == 48
    # rpm no longer knows the package: say so, never guess (safety rule 4),
    # so the item is not pre-selected (safety rule 3).
    assert residue.origin is None
    assert residue.confidence is Confidence.UNCERTAIN
    assert residue.caution is Caution.NORMAL
    assert residue.backend == "rpm"
    assert residue.modified == date(2026, 3, 12)
    assert residue.needs_root is True
    assert str(etc / "vsftpd" / "vsftpd.conf") in residue.reason


def test_rpmnew_of_removed_package_is_reported(tmp_path: Path, etc: Path) -> None:
    new = make_file(etc / "demo" / "keep.conf.rpmnew", 3)
    fake_rpm(tmp_path, BASH)

    [residue] = rpm.scan()

    assert residue.path == new
    assert "new version" in residue.description


def test_copies_of_files_of_installed_packages_are_not_reported(
    tmp_path: Path, etc: Path
) -> None:
    # After an update, chrony.conf.rpmnew waits for the user to merge it:
    # chrony is still installed, so it is not a leftover.
    conf = make_file(etc / "chrony.conf", 10)
    make_file(etc / "chrony.conf.rpmnew", 10)
    make_file(etc / "chrony.conf.rpmsave", 10)
    fake_rpm(tmp_path, BASH + f"chrony\tcn\t{conf}\n")

    assert rpm.scan() == []


def test_copy_that_an_installed_package_owns_is_not_reported(
    tmp_path: Path, etc: Path
) -> None:
    # Never report a file that an installed package owns, whatever its name.
    odd = make_file(etc / "odd.conf.rpmsave", 10)
    fake_rpm(tmp_path, BASH + f"odd\tcn\t{odd}\n")

    assert rpm.scan() == []


def test_other_files_in_etc_are_not_reported(tmp_path: Path, etc: Path) -> None:
    # Measured: a file the user added (nginx/conf.d/mysite.conf) also
    # stays, but nothing tells which package it belonged to.
    make_file(etc / "nginx" / "conf.d" / "mysite.conf", 10)
    make_file(etc / "chrony.conf.rpmorig", 10)
    fake_rpm(tmp_path, BASH)

    assert rpm.scan() == []


def test_links_are_ignored(tmp_path: Path, etc: Path) -> None:
    target = make_file(tmp_path / "elsewhere", 10)
    (etc / "link.conf.rpmsave").symlink_to(target)
    fake_rpm(tmp_path, BASH)

    assert rpm.scan() == []


def test_nothing_is_reported_without_rpm(tmp_path: Path, etc: Path) -> None:
    # On Debian there is no rpm: nothing confirms a removal, so no guess.
    make_file(etc / "foo.conf.rpmsave", 10)

    assert rpm.scan() == []


def test_nothing_is_reported_with_an_empty_rpm_database(
    tmp_path: Path, etc: Path
) -> None:
    # rpm can be installed on Debian, with no package in its database.
    make_file(etc / "foo.conf.rpmsave", 10)
    fake_rpm(tmp_path, "")

    assert rpm.scan() == []


def test_failing_rpm_stops_the_scan(tmp_path: Path, etc: Path) -> None:
    fake_command(tmp_path, "rpm", "exit 1")

    with pytest.raises(subprocess.CalledProcessError):
        rpm.scan()


def test_changed_file_of_removed_layered_package_is_reported(
    tmp_path: Path, etc: Path
) -> None:
    # Measured on Fedora CoreOS: after "rpm-ostree uninstall vsftpd" and a
    # reboot, the changed vsftpd.conf stays in /etc under its own name,
    # and the older image still says that vsftpd owned it.
    conf = make_file(etc / "vsftpd" / "vsftpd.conf", 48)
    older = bazzite(tmp_path)
    fake_rpm(
        tmp_path,
        BASH,
        BASH
        + f"vsftpd\t\t{etc / 'vsftpd'}\n"
        + f"vsftpd\tcn\t{conf}\n"
        + f"vsftpd\tcn\t{etc / 'pam.d' / 'vsftpd'}\n"  # unchanged: gone
        + "vsftpd\t\t/usr/sbin/vsftpd\n",
    )

    [residue] = rpm.scan()

    assert residue.path == conf
    assert residue.origin == "vsftpd"
    assert residue.confidence is Confidence.CERTAIN
    assert residue.needs_root is True
    assert older.name == "aaa.0"


def test_file_of_a_package_still_installed_is_not_reported(
    tmp_path: Path, etc: Path
) -> None:
    # The package is still there, even if it no longer ships that file.
    conf = make_file(etc / "foo.conf", 10)
    bazzite(tmp_path)
    fake_rpm(tmp_path, BASH + "foo\t\t/usr/bin/foo\n", f"foo\tcn\t{conf}\n")

    assert rpm.scan() == []


def test_file_owned_by_another_installed_package_is_not_reported(
    tmp_path: Path, etc: Path
) -> None:
    # The file moved from old-tool (removed) to new-tool (installed).
    conf = make_file(etc / "tool.conf", 10)
    bazzite(tmp_path)
    fake_rpm(tmp_path, BASH + f"new-tool\tcn\t{conf}\n", f"old-tool\tcn\t{conf}\n")

    assert rpm.scan() == []


def test_file_that_the_current_image_ships_is_not_reported(
    tmp_path: Path, etc: Path
) -> None:
    # Bazzite adds files to /etc without rpm: if the running image has its
    # own default version in /usr/etc, the file belongs to the image.
    conf = make_file(etc / "tool.conf", 10)
    make_file(tmp_path / "usr" / "etc" / "tool.conf", 10)
    bazzite(tmp_path)
    fake_rpm(tmp_path, BASH, f"old-tool\tcn\t{conf}\n")

    assert rpm.scan() == []


def test_staged_image_is_not_read(tmp_path: Path, etc: Path) -> None:
    # "rpm-ostree install foo" before the reboot: foo is in the staged
    # image, not installed yet. Its file is not a leftover.
    conf = make_file(etc / "foo.conf", 10)
    bazzite(
        tmp_path,
        [
            {"booted": False, "osname": "bazzite", "checksum": "aaa", "serial": 0},
            {"booted": True, "osname": "bazzite", "checksum": "bbb", "serial": 0},
        ],
    )
    fake_rpm(tmp_path, BASH, f"foo\tcn\t{conf}\n")

    assert rpm.scan() == []


def test_files_that_are_not_configuration_are_not_reported(
    tmp_path: Path, etc: Path
) -> None:
    script = make_file(etc / "vsftpd" / "migrate.sh", 10)
    bazzite(tmp_path)
    fake_rpm(tmp_path, BASH, f"vsftpd\t\t{script}\n")

    assert rpm.scan() == []


def test_failing_rpm_ostree_stops_the_scan(tmp_path: Path, etc: Path) -> None:
    bazzite(tmp_path)
    fake_command(tmp_path, "rpm-ostree", "exit 1")
    fake_rpm(tmp_path, BASH)

    with pytest.raises(subprocess.CalledProcessError):
        rpm.scan()


def test_path_with_spaces_and_tabs_is_read_whole(tmp_path: Path, etc: Path) -> None:
    conf = make_file(etc / "my app\tx.conf", 7)
    bazzite(tmp_path)
    fake_rpm(tmp_path, BASH, f"app\tcn\t{conf}\n")

    [residue] = rpm.scan()

    assert residue.path == conf


def test_scan_changes_nothing(tmp_path: Path, etc: Path) -> None:
    # Safety rule 1: the scan is read only.
    make_file(etc / "foo.conf.rpmsave", 10)
    conf = make_file(etc / "vsftpd.conf", 10)
    bazzite(tmp_path)
    fake_rpm(tmp_path, BASH, f"vsftpd\tcn\t{conf}\n")

    def snapshot() -> dict[Path, tuple[int, int]]:
        return {
            path: (path.lstat().st_size, path.lstat().st_mtime_ns)
            for path in tmp_path.rglob("*")
        }

    before = snapshot()
    assert len(rpm.scan()) == 2
    assert snapshot() == before


def test_odd_file_names_do_not_stop_the_scan(tmp_path: Path, etc: Path) -> None:
    # Bytes that are not valid UTF-8, and U+2028 (a rare line separator),
    # in the files of an installed package and of a leftover.
    odd = make_file(etc / os.fsdecode(b"caf\xff.conf.rpmsave"), 3)
    fake_rpm(tmp_path, BASH)
    with (tmp_path / "current").open("ab") as stream:
        stream.write(b"bash\t\t/usr/share/\xff\n")
        stream.write("bash\t\t/usr/share/a\u2028b\n".encode())

    [residue] = rpm.scan()

    assert residue.path == odd


def test_rpmsave_next_to_a_file_of_a_removed_package_is_reported(
    tmp_path: Path, etc: Path
) -> None:
    # Both are leftovers: the package of foo.conf is no longer installed.
    conf = make_file(etc / "foo.conf", 10)
    saved = make_file(etc / "foo.conf.rpmsave", 10)
    bazzite(tmp_path)
    fake_rpm(tmp_path, BASH, f"foo\tcn\t{conf}\n")

    assert [r.path for r in rpm.scan()] == [conf, saved]


def test_file_in_a_folder_only_root_can_open_is_unchecked(
    tmp_path: Path, etc: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Like /etc/sudoers.d. The tests may run as root, which can open any
    # folder: make lstat() refuse instead.
    hidden = make_file(etc / "sudoers.d" / "tool", 10)
    gone = etc / "gone.conf"
    lines = f"tool\tcn\t{hidden}\ntool\tcn\t{gone}\n"
    fake_rpm(tmp_path, BASH, lines)
    lstat = Path.lstat

    def refuse(path: Path) -> os.stat_result:
        if path == hidden:
            raise PermissionError(13, "Permission denied", str(path))
        return lstat(path)

    monkeypatch.setattr(Path, "lstat", refuse)

    assert rpm.unchecked() == []  # on Fedora, no image tells
    bazzite(tmp_path)
    assert rpm.unchecked() == [hidden]
    assert rpm.scan() == []


def test_nothing_is_unchecked_without_rpm(tmp_path: Path, etc: Path) -> None:
    assert rpm.unchecked() == []
