"""The archives of the leftover survey can be checked after a download."""

import hashlib
from pathlib import Path

DATA = Path(__file__).parent.parent / "tools" / "leftover-survey" / "data"


def test_every_archive_has_its_checksum() -> None:
    # SHA256SUMS holds one line per file, as sha256sum writes them:
    # the checksum, two spaces, the file name.
    listed = {}
    for line in (DATA / "SHA256SUMS").read_text().splitlines():
        checksum, name = line.split("  ")
        listed[name] = checksum
    # An archive added without its line could no longer be checked.
    assert {path.name for path in DATA.glob("*.tar.*")} <= set(listed)
    for name, checksum in listed.items():
        assert hashlib.sha256((DATA / name).read_bytes()).hexdigest() == checksum, name
