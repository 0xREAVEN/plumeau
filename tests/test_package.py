from importlib.metadata import version

import plumeau


def test_package_version_comes_from_pyproject() -> None:
    assert plumeau.__version__ == version("plumeau")
