import subprocess
from dataclasses import replace
from datetime import date
from pathlib import Path

import pytest

from plumeau import deb, flatpak, plugins, rpm
from plumeau.model import Caution, Confidence, Residue

# Tests never run the real backends: they disable them or replace them
# with fakes.

# A third-party plugin, as someone could publish it in a package of their own.
PACMAN_PLUGIN = """
from datetime import date
from pathlib import Path

from plumeau.model import Caution, Confidence, Residue


def scan():
    return [
        Residue(
            path=Path("/etc/foo.conf.pacsave"),
            size=10,
            origin="foo",
            description="Configuration file of the package foo",
            reason="Package foo was removed but its configuration was kept",
            confidence=Confidence.CERTAIN,
            caution=Caution.NORMAL,
            backend="pacman",
            modified=date(2026, 3, 12),
            needs_root=True,
        )
    ]
"""


def install_package(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, plugin: str, code: str
) -> None:
    """Install a package "plumeau-<plugin>" that provides the plugin <plugin>.

    pip would write these same files: the code, and a .dist-info folder
    whose entry_points.txt declares the plugin.
    """
    module = f"plumeau_{plugin}"
    (tmp_path / f"{module}.py").write_text(code)
    info = tmp_path / f"{module}-1.0.dist-info"
    info.mkdir()
    (info / "METADATA").write_text(
        f"Metadata-Version: 2.1\nName: plumeau-{plugin}\nVersion: 1.0\n"
    )
    (info / "entry_points.txt").write_text(
        f"[plumeau.backends]\n{plugin} = {module}:scan\n"
    )
    monkeypatch.syspath_prepend(tmp_path)


def residue(backend: str) -> Residue:
    return Residue(
        path=Path("/etc/foo.conf"),
        size=10,
        origin="foo",
        description="Description",
        reason="Reason",
        confidence=Confidence.CERTAIN,
        caution=Caution.NORMAL,
        backend=backend,
        modified=date(2026, 3, 12),
        needs_root=True,
    )


def test_third_party_plugin_is_found_and_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    install_package(tmp_path, monkeypatch, "pacman", PACMAN_PLUGIN)

    [found] = plugins.scan(disabled={"deb", "flatpak", "rpm"})

    assert found.path == Path("/etc/foo.conf.pacsave")
    assert found.backend == "pacman"
    assert plugins.builtin("pacman") is False


def test_deb_flatpak_and_rpm_are_builtin_plugins(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(deb, "scan", lambda: [residue("deb")])
    monkeypatch.setattr(flatpak, "scan", lambda: [residue("flatpak")])
    monkeypatch.setattr(rpm, "scan", lambda: [residue("rpm")])

    found = plugins.scan(disabled=set())

    assert [r.backend for r in found] == ["deb", "flatpak", "rpm"]
    assert plugins.builtin("deb") is True
    assert plugins.builtin("flatpak") is True
    assert plugins.builtin("rpm") is True


def test_plugin_cannot_take_the_name_of_another(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Otherwise a third-party plugin could pass itself off as a built-in one.
    install_package(tmp_path, monkeypatch, "deb", PACMAN_PLUGIN)

    with pytest.raises(plugins.PluginError, match="two plugins are named deb"):
        plugins.scan(disabled={"deb", "flatpak", "rpm"})


def test_disabling_an_unknown_plugin_is_an_error() -> None:
    # A typo must not leave the plugin the user wanted to disable running.
    with pytest.raises(plugins.PluginError, match="no plugin named debb"):
        plugins.scan(disabled={"debb", "deb", "flatpak", "rpm"})


def test_failing_plugin_stops_the_scan(monkeypatch: pytest.MonkeyPatch) -> None:
    def fail() -> list[Residue]:
        raise ValueError("bug in the plugin")

    monkeypatch.setattr(deb, "scan", fail)

    with pytest.raises(plugins.PluginError, match="deb: bug in the plugin"):
        plugins.scan(disabled={"flatpak"})


@pytest.mark.parametrize(
    "result",
    [
        None,  # not a list
        ["/etc/foo.conf"],  # not a Residue
        [residue("flatpak")],  # says another plugin found it
        # A relative path: another file in each folder plumeau starts from.
        [replace(residue("deb"), path=Path("etc/foo.conf"))],
        # The path as text, not as a Path.
        [Residue(**{**vars(residue("deb")), "path": "/etc/foo.conf"})],
    ],
)
def test_plugin_must_return_its_own_residues(
    monkeypatch: pytest.MonkeyPatch, result: object
) -> None:
    monkeypatch.setattr(deb, "scan", lambda: result)

    with pytest.raises(plugins.PluginError, match="deb did not return its own"):
        plugins.scan(disabled={"flatpak"})


def test_error_of_a_failed_command_holds_what_it_said(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def fail() -> list[Residue]:
        raise subprocess.CalledProcessError(2, ["dpkg-query"], stderr="db locked\n")

    monkeypatch.setattr(deb, "scan", fail)

    with pytest.raises(plugins.PluginError, match="deb: .*\ndb locked$"):
        plugins.scan(disabled={"flatpak"})


def test_failed_command_that_kept_no_output_is_still_reported(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # A plugin may run a command without capturing its output.
    def fail() -> list[Residue]:
        raise subprocess.CalledProcessError(2, ["rpm"])

    monkeypatch.setattr(deb, "scan", fail)

    with pytest.raises(plugins.PluginError, match="deb: Command"):
        plugins.scan(disabled={"flatpak"})
