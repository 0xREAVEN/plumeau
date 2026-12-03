import gettext
import subprocess
from pathlib import Path

import plumeau

# The translation is written in po/fr.po and compiled into a .mo file, the
# format that gettext reads. These tests use the gettext tools (msgfmt,
# xgettext, msgcmp, msgunfmt): "apt install gettext".

ROOT = Path(__file__).parent.parent
PO = ROOT / "po" / "fr.po"
LOCALE = Path(plumeau.__file__).parent / "locale"
MO = LOCALE / "fr" / "LC_MESSAGES" / "plumeau.mo"


def run(*command: str | Path) -> str:
    return subprocess.run(command, capture_output=True, text=True, check=True).stdout


def test_every_message_is_translated(tmp_path: Path) -> None:
    template = tmp_path / "plumeau.pot"
    sources = sorted((ROOT / "src" / "plumeau").glob("*.py"))
    run("xgettext", "--language=Python", "--keyword=_", "-o", template, *sources)
    # msgcmp fails if a message of the source code is missing from fr.po
    # or has an empty translation.
    run("msgcmp", PO, template)


def test_compiled_translation_matches_po_file(tmp_path: Path) -> None:
    fresh = tmp_path / "plumeau.mo"
    run("msgfmt", "--check-format", "-o", fresh, PO)
    # msgunfmt turns a .mo back into text, which we can compare.
    assert run("msgunfmt", MO) == run("msgunfmt", fresh)


def test_french_translation_is_found() -> None:
    french = gettext.translation("plumeau", LOCALE, languages=["fr"])

    assert french.gettext("No leftovers found.") == "Aucun résidu trouvé."
