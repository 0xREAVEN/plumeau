import gettext
import io
import json
import os
import subprocess
import sys
from dataclasses import replace
from datetime import date
from pathlib import Path

import pytest

import plumeau
from plumeau import cli, deb, flatpak, rpm, selection
from plumeau.model import Caution, Confidence, Residue, to_json

# Tests never run the real backends: they replace them with fakes.


@pytest.fixture(autouse=True)
def nothing_unchecked(monkeypatch: pytest.MonkeyPatch) -> None:
    """Never ask the real dpkg or rpm which files could not be checked."""
    monkeypatch.setattr(deb, "unchecked", list)
    monkeypatch.setattr(rpm, "unchecked", list)


def residue(
    path: str, origin: str | None, size: int = 100, backend: str = "deb"
) -> Residue:
    return Residue(
        path=Path(path),
        size=size,
        origin=origin,
        description=f"Description of {path}",
        reason=f"Reason for {path}",
        confidence=Confidence.CERTAIN,
        caution=Caution.NORMAL,
        backend=backend,
        modified=date(2026, 3, 12),
        needs_root=True,
    )


def fake_backends(
    monkeypatch: pytest.MonkeyPatch,
    deb_found: list[Residue],
    flatpak_found: list[Residue],
) -> None:
    monkeypatch.setattr(deb, "scan", lambda: deb_found)
    monkeypatch.setattr(flatpak, "scan", lambda: flatpak_found)
    monkeypatch.setattr(rpm, "scan", list)


def test_scan_shows_every_detail_grouped_by_origin(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake_backends(
        monkeypatch,
        [residue("/etc/vlc/vlcrc", "vlc", 48213), residue("/etc/b", None)],
        [
            residue(
                "/home/a/.var/app/org.gnome.Maps",
                "org.gnome.Maps",
                2_500_000,
                "flatpak",
            )
        ],
    )

    assert cli.main(["scan"]) == 0

    assert capsys.readouterr().out == (
        "org.gnome.Maps\n"
        "  /home/a/.var/app/org.gnome.Maps  (2.5 MB, certain, 2026-03-12, flatpak)\n"
        "    Description of /home/a/.var/app/org.gnome.Maps\n"
        "    Reason for /home/a/.var/app/org.gnome.Maps\n"
        "\n"
        "vlc\n"
        "  /etc/vlc/vlcrc  (48.2 kB, certain, 2026-03-12, deb)\n"
        "    Description of /etc/vlc/vlcrc\n"
        "    Reason for /etc/vlc/vlcrc\n"
        "\n"
        # Safety rule 4: an unknown origin is said, never guessed.
        "Unknown origin\n"
        "  /etc/b  (100 B, certain, 2026-03-12, deb)\n"
        "    Description of /etc/b\n"
        "    Reason for /etc/b\n"
        "\n"
        "Leftovers: 3, total size: 2.5 MB\n"
    )


def test_scan_json_prints_the_stable_format(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake_backends(monkeypatch, [residue("/etc/vlc/vlcrc", "vlc")], [])

    assert cli.main(["scan", "--json"]) == 0

    document = json.loads(capsys.readouterr().out)
    assert document["format_version"] == 1
    assert [r["path"] for r in document["residues"]] == ["/etc/vlc/vlcrc"]


def test_scan_without_leftovers_says_so(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake_backends(monkeypatch, [], [])

    assert cli.main(["scan"]) == 0

    assert capsys.readouterr().out == "No leftovers found.\n"


def test_failing_backend_gives_an_error_and_no_result(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def fail() -> list[Residue]:
        raise subprocess.CalledProcessError(2, ["dpkg-query"], stderr="db locked")

    monkeypatch.setattr(deb, "scan", fail)

    assert cli.main(["scan"]) == 1

    output = capsys.readouterr()
    assert output.out == ""  # never a partial result
    assert "scan failed" in output.err
    assert "db locked" in output.err


def test_disabled_plugin_is_not_run(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def fail() -> list[Residue]:
        raise AssertionError("deb must not run")

    monkeypatch.setattr(deb, "scan", fail)
    monkeypatch.setattr(flatpak, "scan", list)
    monkeypatch.setattr(rpm, "scan", list)

    assert cli.main(["scan", "--disable", "deb"]) == 0

    assert capsys.readouterr().out == "No leftovers found.\n"


def test_third_party_plugin_is_named_as_such() -> None:
    text = cli.table([residue("/etc/foo.conf", "foo", backend="pacman")])

    assert "(100 B, certain, 2026-03-12, pacman, third-party plugin)" in text


def test_command_is_required(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exit_info:
        cli.main([])

    assert exit_info.value.code == 2  # argparse's code for a usage error


# plumeau clean. The removal itself is tested in test_clean.py: here it is
# replaced by a fake that records what it was asked to remove.


def fake_clean(
    monkeypatch: pytest.MonkeyPatch, errors: list[str] | None = None
) -> list[list[Residue]]:
    calls = []

    def run(selected: list[Residue]) -> tuple[list[str], Path | None]:
        calls.append(selected)
        return errors or [], Path("/var/backups/plumeau/a.tar.gz")

    monkeypatch.setattr(cli, "clean", run)
    return calls


def two_leftovers(monkeypatch: pytest.MonkeyPatch) -> None:
    sure = residue("/etc/vlc/vlcrc", "vlc", 48213)
    unsure = Residue(**{**vars(residue("/etc/b", None)), "confidence": "likely"})
    fake_backends(monkeypatch, [sure, unsure], [])


def test_clean_shows_a_summary_then_removes_after_yes(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    two_leftovers(monkeypatch)
    calls = fake_clean(monkeypatch)
    monkeypatch.setattr("builtins.input", lambda _prompt: "y")

    assert cli.main(["clean"]) == 0

    # Safety rule 3: only the sure item is taken without being named.
    assert [r.path for r in calls[0]] == [Path("/etc/vlc/vlcrc")]
    out = capsys.readouterr().out
    # Safety rule 5: what, how much and where, before acting.
    assert (
        "/etc/vlc/vlcrc  (48.2 kB) -> backed up, then deleted (administrator password)"
        in out
    )
    assert "Selected: 1 of 2, 48.2 kB" in out
    assert "Backup of the system files: /var/backups/plumeau/a.tar.gz" in out
    assert "sudo tar -xzf /var/backups/plumeau/a.tar.gz -C /" in out
    assert "Dpkg::Options::=--force-confmiss vlc" in out


def test_clean_removes_nothing_without_yes(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    two_leftovers(monkeypatch)
    calls = fake_clean(monkeypatch)
    monkeypatch.setattr("builtins.input", lambda _prompt: "")

    assert cli.main(["clean"]) == 0

    assert calls == []
    assert "Nothing removed." in capsys.readouterr().out


def test_clean_dry_run_removes_nothing(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    two_leftovers(monkeypatch)
    calls = fake_clean(monkeypatch)

    assert cli.main(["clean", "--dry-run"]) == 0

    assert calls == []
    assert "/etc/vlc/vlcrc" in capsys.readouterr().out


def test_clean_named_paths_include_unsure_items(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    two_leftovers(monkeypatch)
    calls = fake_clean(monkeypatch)

    assert cli.main(["clean", "--yes", "/etc/b"]) == 0

    assert [r.path for r in calls[0]] == [Path("/etc/b")]


def test_clean_refuses_a_path_that_is_not_a_leftover(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    two_leftovers(monkeypatch)
    calls = fake_clean(monkeypatch)

    assert cli.main(["clean", "--yes", "/etc/passwd"]) == 1

    assert calls == []
    assert "not a leftover: /etc/passwd" in capsys.readouterr().err


def test_clean_reports_failures(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    two_leftovers(monkeypatch)
    fake_clean(monkeypatch, errors=["/etc/vlc/vlcrc: Permission denied"])

    assert cli.main(["clean", "--yes"]) == 1

    assert "not removed: /etc/vlc/vlcrc: Permission denied" in capsys.readouterr().err


def test_clean_with_nothing_sure_removes_nothing(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake_backends(monkeypatch, [], [])
    calls = fake_clean(monkeypatch)

    assert cli.main(["clean", "--yes"]) == 0

    assert calls == []
    assert capsys.readouterr().out == "Nothing to remove.\n"


def test_clean_says_when_leftovers_must_be_named(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # "Nothing to remove" would sound as if the scan had found nothing.
    unsure = Residue(**{**vars(residue("/etc/b", None)), "confidence": "likely"})
    fake_backends(monkeypatch, [unsure], [])
    calls = fake_clean(monkeypatch)

    assert cli.main(["clean", "--yes"]) == 0

    assert calls == []
    assert "plumeau clean <path>" in capsys.readouterr().out


def test_clean_without_an_answer_removes_nothing(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # E.g. "plumeau clean" in a script, with no keyboard to answer.
    two_leftovers(monkeypatch)
    calls = fake_clean(monkeypatch)
    monkeypatch.setattr("sys.stdin", io.StringIO(""))

    assert cli.main(["clean"]) == 0

    assert calls == []
    assert "Nothing removed." in capsys.readouterr().out


def test_clean_takes_a_path_given_twice_once(monkeypatch: pytest.MonkeyPatch) -> None:
    two_leftovers(monkeypatch)
    calls = fake_clean(monkeypatch)

    assert cli.main(["clean", "--yes", "/etc/b", "/etc/b"]) == 0

    assert [r.path for r in calls[0]] == [Path("/etc/b")]


def test_version_is_printed(capsys: pytest.CaptureFixture[str]) -> None:
    # The first thing a bug report needs.
    with pytest.raises(SystemExit) as exit_info:
        cli.main(["--version"])

    assert exit_info.value.code == 0
    assert capsys.readouterr().out.startswith("plumeau ")


def test_ctrl_c_during_the_scan_prints_no_result(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # A big home folder can take long to measure: Ctrl+C must stop quietly,
    # without a half-printed list nor a Python error.
    def interrupted() -> list[Residue]:
        raise KeyboardInterrupt

    monkeypatch.setattr(deb, "scan", interrupted)

    assert cli.main(["scan"]) == 130

    captured = capsys.readouterr()
    assert captured.out == ""
    assert "scan cancelled" in captured.err


def test_odd_file_names_cannot_fake_a_line_of_the_list(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # Safety rule 2: a name holding a line break would otherwise show a
    # second, invented path.
    odd = residue("/etc/a\n  /etc/passwd", "a")
    odd = Residue(**{**vars(odd), "description": "d", "reason": "r"})
    fake_backends(monkeypatch, [odd], [])

    assert cli.main(["scan"]) == 0

    lines = capsys.readouterr().out.splitlines()
    assert lines[1].startswith("  /etc/a\\n  /etc/passwd  (100 B, ")
    assert "  /etc/passwd" not in [line.split("  (")[0] for line in lines]


def test_home_paths_are_shown_with_a_tilde_and_accepted_so(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # A list pasted in a bug report should not give away the user name,
    # and a path copied from the list must work with "plumeau clean".
    monkeypatch.setenv("HOME", str(tmp_path))
    data = residue(
        f"{tmp_path}/.var/app/org.gnome.Maps", "org.gnome.Maps", backend="flatpak"
    )
    data = Residue(**{**vars(data), "description": "d", "reason": "r"})
    fake_backends(monkeypatch, [], [data])
    calls = fake_clean(monkeypatch)

    assert cli.main(["scan"]) == 0
    out = capsys.readouterr().out
    assert "~/.var/app/org.gnome.Maps" in out
    assert str(tmp_path) not in out

    assert cli.main(["clean", "--yes", "~/.var/app/org.gnome.Maps"]) == 0
    assert calls == [[data]]


def test_clean_takes_a_leftover_named_two_ways_once(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # "/home/ada/x" and "~/x" are the same leftover: removing it twice
    # would fail the second time.
    monkeypatch.setenv("HOME", str(tmp_path))
    data = residue(
        f"{tmp_path}/.var/app/org.gnome.Maps", "org.gnome.Maps", backend="flatpak"
    )
    fake_backends(monkeypatch, [], [data])
    calls = fake_clean(monkeypatch)

    full, short = f"{tmp_path}/.var/app/org.gnome.Maps", "~/.var/app/org.gnome.Maps"
    assert cli.main(["clean", "--yes", full, short]) == 0

    assert calls == [[data]]


def test_clean_takes_a_folder_typed_with_a_trailing_slash(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # The Tab key adds a "/" after a folder name, and "//" is easy to type.
    monkeypatch.setenv("HOME", str(tmp_path))
    data = residue(
        f"{tmp_path}/.var/app/org.gnome.Maps", "org.gnome.Maps", backend="flatpak"
    )
    fake_backends(monkeypatch, [], [data])
    calls = fake_clean(monkeypatch)

    typed = [f"{tmp_path}/.var//app/org.gnome.Maps/", "~/.var/app/org.gnome.Maps/"]
    assert cli.main(["clean", "--yes", *typed]) == 0

    assert calls == [[data]]


def test_clean_takes_the_file_really_named_as_typed(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # One name holds the byte 0xff, shown as the four characters "\xff";
    # another is really named with those four characters. Typing that
    # name must select that file, never the other.
    odd = residue("/etc/a" + os.fsdecode(b"\xff") + "b", "x", size=1)
    literal = residue("/etc/a\\xffb", "y", size=2)
    fake_backends(monkeypatch, [odd, literal], [])
    calls = fake_clean(monkeypatch)

    assert cli.main(["clean", "--yes", "/etc/a\\xffb"]) == 0

    assert calls == [[literal]]


def test_scan_into_a_closed_pipe_ends_quietly(tmp_path: Path) -> None:
    # "plumeau scan | head -1": head stops reading early. No traceback.
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    lines = "".join(f"p{n} config-files\n {tmp_path}/f{n} 5d41\n" for n in range(2000))
    for n in range(2000):
        (tmp_path / f"f{n}").write_text("x")
    (tmp_path / "out").write_text(lines)
    (bin_dir / "dpkg-query").write_text(
        f'#!/bin/sh\ncase "$*" in *db-fsys*) ;; *) /bin/cat {tmp_path}/out ;; esac\n'
    )
    (bin_dir / "dpkg-query").chmod(0o755)
    env = {**os.environ, "PATH": f"{bin_dir}:/usr/bin:/bin", "HOME": str(tmp_path)}
    script = "import sys; from plumeau.cli import main; sys.exit(main())"
    command = f"{sys.executable} -c '{script}' scan | head -1"

    result = subprocess.run(
        ["sh", "-c", command], env=env, capture_output=True, text=True, check=False
    )

    assert result.stdout == "p0\n"
    assert result.stderr == ""


def test_files_that_could_not_be_checked_are_mentioned_after_the_list(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # A partial list must not pass for a complete one: say what could
    # not be checked without root, on stderr so that the JSON stays valid.
    fake_backends(monkeypatch, [residue("/etc/vlc/vlcrc", "vlc")], [])
    monkeypatch.setattr(deb, "unchecked", lambda: [Path("/etc/sudoers.d/tool")])

    assert cli.main(["scan", "--json"]) == 0

    out, err = capsys.readouterr()
    assert json.loads(out)["residues"][0]["path"] == "/etc/vlc/vlcrc"
    assert "could not be checked without administrator rights: 1" in err
    assert "  /etc/sudoers.d/tool" in err

    # Not asked when the deb plugin is disabled.
    monkeypatch.setattr(deb, "unchecked", lambda: [Path("/etc/x")])
    assert cli.main(["scan", "--disable", "deb"]) == 0
    assert "could not be checked" not in capsys.readouterr().err


def test_texts_of_a_plugin_quoting_an_odd_name_are_shown_escaped(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # The description and the reason may quote a file name that holds a
    # line break or a byte that is not valid UTF-8.
    odd = os.fsdecode(b"/etc/a\xff\nb")
    fake_backends(monkeypatch, [residue(odd, None)], [])

    assert cli.main(["scan"]) == 0

    out = capsys.readouterr().out
    assert "    Description of /etc/a\\xff\\nb\n" in out
    assert "    Reason for /etc/a\\xff\\nb\n" in out


def test_unchecked_files_of_rpm_are_mentioned_unless_disabled(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake_backends(monkeypatch, [], [])
    monkeypatch.setattr(rpm, "unchecked", lambda: [Path("/etc/sudoers.d/tool")])

    assert cli.main(["scan"]) == 0
    assert "  /etc/sudoers.d/tool\n" in capsys.readouterr().err

    assert cli.main(["scan", "--disable", "rpm"]) == 0
    assert capsys.readouterr().err == ""


@pytest.mark.parametrize("answer", ["y", "Yes", "o", "oui"])
def test_whole_words_are_accepted_too(
    monkeypatch: pytest.MonkeyPatch, answer: str
) -> None:
    monkeypatch.setattr("builtins.input", lambda _prompt: answer)

    assert cli.confirmed()


def test_ctrl_c_during_the_removal_ends_without_a_traceback(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def interrupted(_selected: list[Residue]) -> None:
        raise KeyboardInterrupt

    two_leftovers(monkeypatch)
    monkeypatch.setattr(cli, "clean", interrupted)

    assert cli.main(["clean", "--yes"]) == 130
    assert capsys.readouterr().err == "plumeau: cancelled\n"


def test_scan_into_a_full_disk_says_so() -> None:
    # /dev/full refuses every write, like a disk with no space left. The
    # scan itself runs with no plugin: only the writing matters here.
    script = "import sys; from plumeau.cli import main; sys.exit(main())"
    disabled = ["--disable", "deb", "--disable", "flatpak", "--disable", "rpm"]
    with open("/dev/full", "w") as full:
        result = subprocess.run(
            [sys.executable, "-c", script, "scan", *disabled],
            stdout=full,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )

    assert result.returncode == 1
    assert result.stderr == "plumeau: [Errno 28] No space left on device\n"


def test_confidence_is_translated_in_the_list_but_not_in_the_json(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    locale = Path(plumeau.__file__).parent / "locale"
    french = gettext.translation("plumeau", locale, languages=["fr"])
    monkeypatch.setattr(selection, "_", french.gettext)
    unsure = replace(residue("/etc/b", None), confidence=Confidence.LIKELY)

    assert ", probable, " in cli.table([unsure])
    # Scripts read the JSON: its values must not depend on the language.
    assert '"confidence": "likely"' in to_json([unsure])
