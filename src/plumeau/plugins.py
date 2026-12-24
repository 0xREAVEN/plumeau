"""Plugins: one plugin per package manager finds its leftovers.

A plugin is a function that takes no argument and returns a list of
Residue, each with its backend field set to the plugin's name. It only
finds leftovers: removing them is the job of plumeau itself.

Plugins are found through Python entry points, in the group
"plumeau.backends". plumeau declares its own plugins (deb, flatpak, rpm) in
pyproject.toml, and any other installed package can add one the same way.
See docs/plugins.md.
"""

import subprocess
from importlib.metadata import distribution, entry_points
from pathlib import Path

from plumeau import _
from plumeau.model import Residue

GROUP = "plumeau.backends"


class PluginError(Exception):
    """A plugin could not run or returned something wrong."""


def scan(disabled: set[str]) -> list[Residue]:
    """Run every installed plugin except the disabled ones, return all residues.

    Raise PluginError if any plugin fails: a partial list must never pass
    for a complete one.
    """
    plugins = sorted(entry_points(group=GROUP), key=lambda p: p.name)
    names = [p.name for p in plugins]
    for name in names:
        # Two plugins with one name: we could not tell who found what, and
        # a third-party plugin could pass itself off as a built-in one.
        if names.count(name) > 1:
            raise PluginError(_("two plugins are named {name}").format(name=name))
    unknown = sorted(disabled - set(names))
    if unknown:
        raise PluginError(_("no plugin named {name}").format(name=unknown[0]))

    residues = []
    for plugin in plugins:
        if plugin.name in disabled:
            continue
        try:
            found = plugin.load()()
        except Exception as error:  # any failure of a plugin stops the scan
            message = f"{plugin.name}: {error}"
            # Add what the failed command said, e.g. "dpkg: database locked".
            if isinstance(error, subprocess.CalledProcessError) and isinstance(
                error.stderr, str
            ):
                message += "\n" + error.stderr.strip()
            raise PluginError(message) from error
        if not isinstance(found, list) or not all(
            isinstance(r, Residue)
            and r.backend == plugin.name
            # A relative path names another file in each folder plumeau is
            # started from: the user could not tell which one would go.
            and isinstance(r.path, Path)
            and r.path.is_absolute()
            for r in found
        ):
            raise PluginError(
                _(
                    "plugin {name} did not return its own leftovers, "
                    "with absolute paths"
                ).format(name=plugin.name)
            )
        residues += found
    return residues


def others(names: set[str]) -> set[str]:
    """Return the names of the installed plugins that are not in names."""
    return {p.name for p in entry_points(group=GROUP)} - names


def builtin(name: str) -> bool:
    """Tell whether the plugin of this name comes with plumeau itself."""
    own = distribution("plumeau").entry_points.select(group=GROUP)
    return name in own.names


def third_party() -> set[str]:
    """Return the names of the installed plugins that do not come with plumeau."""
    return {p.name for p in entry_points(group=GROUP) if not builtin(p.name)}
