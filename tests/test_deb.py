import os
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path

import pytest

from plumeau import deb
from plumeau.model import Caution, Confidence

# Tests never run the real dpkg-query command nor read the real /etc: a fake
# dpkg-query prints conffiles that live in a temporary folder.


def fake_dpkg_query(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    output: str | bytes,
    files: str = "",
) -> None:
    """Put a fake dpkg-query first and alone on the PATH.

    It prints output (states and conffiles), or files when asked for the
    files of every package (${db-fsys:Files}).
    """
    command = tmp_path / "bin" / "dpkg-query"
    command.parent.mkdir()
    # Bytes: for file names that are not valid UTF-8.
    data = output if isinstance(output, bytes) else output.encode()
    (tmp_path / "output").write_bytes(data)
    (tmp_path / "files").write_text(files)
    command.write_text(
        "#!/bin/sh\n"
        f'case "$*" in *db-fsys:Files*) /bin/cat {tmp_path / "files"} ;;\n'
        f"*) /bin/cat {tmp_path / 'output'} ;; esac\n"
    )
    command.chmod(0o755)
    monkeypatch.setenv("PATH", str(command.parent))
    # Does not exist, unless the test writes it.
    monkeypatch.setattr(deb, "UCF_REGISTRY", tmp_path / "registry")
    monkeypatch.setattr(deb, "ETC", tmp_path / "etc")


def make_file(path: Path, size: int) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("x" * size)
    return path


def test_conffile_of_removed_package_is_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    vlcrc = make_file(tmp_path / "etc" / "vlc" / "vlcrc", 48)
    noon = datetime(2026, 3, 12, 12).timestamp()
    os.utime(vlcrc, (noon, noon))
    # "obsolete" is a flag dpkg may add after the checksum.
    fake_dpkg_query(
        tmp_path, monkeypatch, f"vlc config-files\n {vlcrc} 5d41 obsolete\n"
    )

    [residue] = deb.scan()

    assert residue.path == vlcrc
    assert residue.size == 48
    assert residue.origin == "vlc"
    assert residue.confidence is Confidence.CERTAIN
    assert residue.caution is Caution.NORMAL
    assert residue.backend == "deb"
    assert residue.modified == date(2026, 3, 12)
    assert residue.needs_root is True


def test_conffiles_of_installed_package_are_not_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    adduser = make_file(tmp_path / "etc" / "adduser.conf", 10)
    fake_dpkg_query(tmp_path, monkeypatch, f"adduser installed\n {adduser} 4869\n\n")

    assert deb.scan() == []


def test_file_claimed_by_installed_package_is_not_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The conffile moved from old-tool (removed) to new-tool (installed):
    # deleting it would break new-tool.
    shared = make_file(tmp_path / "etc" / "tool.conf", 10)
    fake_dpkg_query(
        tmp_path,
        monkeypatch,
        f"new-tool installed\n {shared} aaaa\nold-tool config-files\n {shared} bbbb\n",
    )

    assert deb.scan() == []


def test_file_now_shipped_by_installed_package_is_not_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Seen with a real dpkg: new-tool ships tool.conf as a plain file, not
    # a conffile, yet dpkg still lists it as a conffile of old-tool.
    # Deleting it would break new-tool.
    shared = make_file(tmp_path / "etc" / "tool.conf", 10)
    other = make_file(tmp_path / "etc" / "other.conf", 10)
    fake_dpkg_query(
        tmp_path,
        monkeypatch,
        f"old-tool config-files\n {shared} bbbb\n {other} cccc\nnew-tool installed\n\n",
        # old-tool still lists its conffiles: they must not count.
        f"config-files\n {other}\ninstalled\n /etc\n {shared}\n",
    )

    assert [r.path for r in deb.scan()] == [other]


def test_file_handled_by_ucf_for_installed_package_is_not_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Seen on Debian 13 with /etc/default/grub: a conffile of
    # grub-cloud-amd64 (removed), and used by grub-pc (installed) through
    # ucf, which dpkg knows nothing about.
    grub = make_file(tmp_path / "etc" / "default" / "grub", 10)
    # Handled by ucf too, but for packages that are gone: still leftovers.
    removed = make_file(tmp_path / "etc" / "removed.conf", 10)
    purged = make_file(tmp_path / "etc" / "purged.conf", 10)
    fake_dpkg_query(
        tmp_path,
        monkeypatch,
        f"grub-cloud-amd64 config-files\n {grub} aaaa\n {removed} bbbb\n"
        f" {purged} cccc\ngrub-pc installed\n\n",
    )
    # The separator that ucf writes: a space, a tab, a space.
    (tmp_path / "registry").write_text(
        f"grub-pc \t {grub}\ngrub-cloud-amd64 \t {removed}\nlong-gone \t {purged}\n"
    )

    assert [r.path for r in deb.scan()] == [removed, purged]


def test_unexpected_ucf_registry_stops_the_scan(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    fake_dpkg_query(tmp_path, monkeypatch, "vlc installed\n\n")
    (tmp_path / "registry").write_text("weird\n")

    with pytest.raises(ValueError, match="weird"):
        deb.scan()


def test_unexpected_file_list_stops_the_scan(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    vlcrc = make_file(tmp_path / "etc" / "vlcrc", 10)
    fake_dpkg_query(
        tmp_path, monkeypatch, f"vlc config-files\n {vlcrc} 5d41\n", "weird\n"
    )

    with pytest.raises(ValueError, match="weird"):
        deb.scan()


def test_conffile_with_both_flags_is_read(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # dpkg writes "obsolete" then "remove-on-upgrade" when both apply
    # (lib/dpkg/dump.c, w_conffiles).
    vlcrc = make_file(tmp_path / "etc" / "vlcrc", 10)
    fake_dpkg_query(
        tmp_path,
        monkeypatch,
        f"vlc config-files\n {vlcrc} 5d41 obsolete remove-on-upgrade\n",
    )

    assert [r.path for r in deb.scan()] == [vlcrc]


def test_file_listed_by_two_removed_packages_is_reported_once(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    shared = make_file(tmp_path / "etc" / "libfoo.conf", 10)
    fake_dpkg_query(
        tmp_path,
        monkeypatch,
        f"libfoo config-files\n {shared} aaaa\nlibfoo config-files\n {shared} aaaa\n",
    )

    assert [r.path for r in deb.scan()] == [shared]


def test_missing_files_and_links_are_ignored(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    link = tmp_path / "etc" / "link.conf"
    link.parent.mkdir()
    link.symlink_to(make_file(tmp_path / "elsewhere", 10))
    missing = tmp_path / "etc" / "deleted.conf"
    fake_dpkg_query(
        tmp_path, monkeypatch, f"vlc config-files\n {link} aaaa\n {missing} bbbb\n"
    )

    assert deb.scan() == []


def test_links_to_files_of_removed_packages_are_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    etc = tmp_path / "etc"
    script = make_file(etc / "init.d" / "nginx", 10)
    used = make_file(etc / "init.d" / "cron", 10)
    (etc / "rc2.d").mkdir()
    link = etc / "rc2.d" / "S01nginx"
    link.symlink_to("../init.d/nginx")
    # Its file is gone already, e.g. removed by an older plumeau.
    broken = etc / "rc2.d" / "S01redis"
    broken.symlink_to("../init.d/redis")
    # Not leftovers: a link to a file that an installed package ships, a
    # link that an installed package ships, and a link to something else.
    (etc / "rc2.d" / "S01cron").symlink_to(used)
    owned = etc / "owned"
    owned.symlink_to(script)
    (etc / "other").symlink_to("/usr/bin/env")
    fake_dpkg_query(
        tmp_path,
        monkeypatch,
        f"nginx config-files\n {script} aaaa\n"
        f"redis config-files\n {etc}/init.d/redis bbbb\n"
        f"cron config-files\n {used} cccc\ntool installed\n\n",
        f"installed\n {used}\n {owned}\n",
    )

    residues = deb.scan()

    assert [(r.path, r.origin) for r in residues] == [
        (script, "nginx"),
        (link, "nginx"),
        (broken, "redis"),
    ]
    assert residues[1].description == f"Link to {script}"
    assert residues[1].needs_root


def test_folders_left_empty_are_named_unless_a_package_owns_them(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    etc = tmp_path / "etc"
    gone = [etc / "nginx" / "a", etc / "cron.d" / "b", etc / "vlc" / "c"]
    for path in gone:
        path.parent.mkdir(parents=True)
    make_file(etc / "vlc" / "kept", 1)
    conffiles = "".join(f" {path} aaaa\n" for path in gone)
    fake_dpkg_query(
        tmp_path,
        monkeypatch,
        f"nginx config-files\n{conffiles}",
        f"installed\n {etc / 'cron.d'}\n",
    )
    for path in gone:
        path.write_text("x")
    removed = deb.scan()
    for path in gone:
        path.unlink()

    assert deb.emptied_folders(removed) == [etc / "nginx"]


def test_nothing_is_reported_without_dpkg(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # On Bazzite there is no dpkg: nothing confirms a removal, so no guess.
    monkeypatch.setenv("PATH", str(tmp_path))

    assert deb.packages() is None
    assert deb.scan() == []


def test_failing_dpkg_query_stops_the_scan(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    command = tmp_path / "bin" / "dpkg-query"
    command.parent.mkdir()
    command.write_text("#!/bin/sh\nexit 1\n")
    command.chmod(0o755)
    monkeypatch.setenv("PATH", str(command.parent))

    with pytest.raises(subprocess.CalledProcessError):
        deb.scan()


def test_scan_changes_nothing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    # Safety rule 1: the scan is read only.
    vlcrc = make_file(tmp_path / "etc" / "vlc" / "vlcrc", 48)
    fake_dpkg_query(tmp_path, monkeypatch, f"vlc config-files\n {vlcrc} 5d41\n")

    def snapshot() -> dict[Path, tuple[int, int]]:
        return {
            path: (path.lstat().st_size, path.lstat().st_mtime_ns)
            for path in tmp_path.rglob("*")
        }

    before = snapshot()
    deb.scan()
    assert snapshot() == before


def test_conffile_path_with_spaces_is_read_whole(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Cut at the first space, the path would name another file, "my",
    # which belongs to nobody we know of.
    make_file(tmp_path / "etc" / "my", 5)
    spaced = make_file(tmp_path / "etc" / "my app.conf", 7)
    fake_dpkg_query(tmp_path, monkeypatch, f"app config-files\n {spaced} 5d41\n")

    [residue] = deb.scan()

    assert residue.path == spaced


def test_conffile_path_that_is_not_utf8_names_the_real_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # A file name is bytes, not always valid UTF-8 (here the byte 0xff).
    # Failing on it would hide every other leftover; changing it would
    # name another file.
    folder = os.fsencode(tmp_path / "etc")
    os.makedirs(folder)
    odd = folder + b"/caf\xff.conf"
    with open(odd, "wb") as file:
        file.write(b"x")
    fake_dpkg_query(tmp_path, monkeypatch, b"app config-files\n " + odd + b" 5d41\n")

    [residue] = deb.scan()

    assert os.fsencode(residue.path) == odd


@pytest.mark.parametrize(
    "output",
    [
        "vlc config-files extra\n",  # a third column
        "vlc removed\n",  # a state dpkg does not have
        " /etc/vlc/vlcrc 5d41\n",  # a conffile before any package
        "vlc config-files\n vlcrc 5d41\n",  # a conffile that is not a full path
    ],
)
def test_unexpected_dpkg_output_stops_the_scan(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, output: str
) -> None:
    # A future dpkg may print something else: stop rather than misread it
    # (safety rule 4, and a partial result never passes for a complete one).
    fake_dpkg_query(tmp_path, monkeypatch, output)

    with pytest.raises(ValueError, match="unexpected output of dpkg-query"):
        deb.scan()


def refuse_to_look_into(monkeypatch: pytest.MonkeyPatch, folder: Path) -> None:
    """Act as if folder could not be opened, as /etc/sudoers.d without root.

    The tests may run as root, who can open anything: fake the refusal.
    """
    lstat = Path.lstat

    def refuse(path: Path) -> os.stat_result:
        if path.parent == folder:
            raise PermissionError(13, "Permission denied", str(path))
        return lstat(path)

    monkeypatch.setattr(Path, "lstat", refuse)


def test_files_we_may_not_look_at_are_listed_apart(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Without root, plumeau cannot tell whether a conffile in a closed
    # folder is still there: it is not reported, but listed as unchecked,
    # so that the list does not pass for complete.
    closed = tmp_path / "sudoers.d"
    hidden = make_file(closed / "tool", 10)
    shared = make_file(closed / "shared", 10)
    vlcrc = make_file(tmp_path / "vlcrc", 10)
    fake_dpkg_query(
        tmp_path,
        monkeypatch,
        f"tool config-files\n {hidden} aaaa\n {shared} bbbb\n {vlcrc} cccc\n",
        # shared is now a file of an installed package: never listed.
        f"installed\n {shared}\n",
    )
    refuse_to_look_into(monkeypatch, closed)

    assert [r.path for r in deb.scan()] == [vlcrc]
    assert deb.unchecked() == [hidden]


def test_unchecked_files_come_with_the_command_that_checks_them(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The command is the one of this plumeau, given with its full path:
    # pipx puts it in ~/.local/bin, where sudo does not look. Here the
    # window, plumeau-gtk, runs: the command is the plumeau beside it.
    command = tmp_path / "bin" / "plumeau"
    command.parent.mkdir()
    command.write_text("")
    monkeypatch.setattr(sys, "argv", [str(tmp_path / "bin" / "plumeau-gtk")])
    monkeypatch.setenv("PATH", "/nonexistent")
    monkeypatch.delenv("PLUMEAU_APPIMAGE", raising=False)
    path = Path("/etc/sudoers.d/tool")

    assert deb.unchecked_hint([]) == []
    first = (
        "Configuration files of removed packages that could not be checked "
        f"without administrator rights: 1. To check them: sudo {command} scan"
    )
    assert deb.unchecked_hint([path]) == [first, "  /etc/sudoers.d/tool"]
    # In the AppImage: the AppImage file itself.
    monkeypatch.setenv("PLUMEAU_APPIMAGE", "/home/a/My Apps/Plumeau.AppImage")
    assert (
        "sudo '/home/a/My Apps/Plumeau.AppImage' scan" in deb.unchecked_hint([path])[0]
    )
