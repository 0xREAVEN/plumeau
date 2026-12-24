from importlib.metadata import metadata, version
from pathlib import Path

import plumeau


def test_package_version_comes_from_pyproject() -> None:
    assert plumeau.__version__ == version("plumeau")


def test_debian_package_has_the_same_version() -> None:
    # Debian writes "0.1.0~dev0" for what Python writes "0.1.0.dev0":
    # "~" sorts before the final 0.1.0.
    changelog = Path(__file__).parent.parent / "debian" / "changelog"
    first_line = changelog.read_text().splitlines()[0]

    assert f"({plumeau.__version__.replace('.dev', '~dev')})" in first_line


def test_debian_package_asks_for_the_same_python() -> None:
    # Without this line in debian/control, the package installs on a
    # system whose Python is too old (e.g. Ubuntu 24.04), where plumeau
    # then fails with a Python error.
    minimum = metadata("plumeau")["Requires-Python"]  # ">=3.13"
    control = Path(__file__).parent.parent / "debian" / "control"

    assert f"X-Python3-Version: {minimum.replace('>=', '>= ')}\n" in control.read_text()
