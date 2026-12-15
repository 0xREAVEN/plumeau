import sys

import pytest

import plumeau
from plumeau import gui


def test_without_gtk_says_what_to_install(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    # None in sys.modules makes "import gi" fail, as on a machine without it.
    monkeypatch.setitem(sys.modules, "gi", None)
    # Forget the window module if another test loaded it, so that it is
    # imported again, and fails.
    monkeypatch.delitem(sys.modules, "plumeau.window", raising=False)
    monkeypatch.delattr(plumeau, "window", raising=False)

    assert gui.main() == 1

    error = capsys.readouterr().err
    assert "plumeau-gtk needs GTK 4" in error
    assert "sudo apt install python3-gi" in error
