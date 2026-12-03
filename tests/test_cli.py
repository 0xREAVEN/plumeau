import json
import subprocess
from datetime import date
from pathlib import Path

import pytest

from plumeau import cli, deb, flatpak
from plumeau.model import Caution, Confidence, Residue

# Tests never run the real backends: they replace them with fakes.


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

    assert cli.main(["scan", "--disable", "deb"]) == 0

    assert capsys.readouterr().out == "No leftovers found.\n"


def test_third_party_plugin_is_named_as_such() -> None:
    text = cli.table([residue("/etc/foo.conf", "foo", backend="rpm")])

    assert "(100 B, certain, 2026-03-12, rpm, third-party plugin)" in text


def test_command_is_required(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exit_info:
        cli.main([])

    assert exit_info.value.code == 2  # argparse's code for a usage error


@pytest.mark.parametrize(
    ("size", "text"),
    [(0, "0 B"), (999, "999 B"), (48213, "48.2 kB"), (3_100_000_000, "3.1 GB")],
)
def test_human_size(size: int, text: str) -> None:
    assert cli.human_size(size) == text
