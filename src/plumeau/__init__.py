"""Plumeau: find and explain files left behind by uninstalled Linux software."""

import gettext
from importlib.metadata import version
from pathlib import Path

__version__: str = version("plumeau")

# Translation of the messages shown to the user. gettext picks the language
# from the environment (LANGUAGE, LC_ALL, LC_MESSAGES, LANG) and falls back to
# English, the language of the source code, when no translation exists.
# Write each message as _("...") so that xgettext can find it.
_ = gettext.translation(
    "plumeau", Path(__file__).parent / "locale", fallback=True
).gettext
