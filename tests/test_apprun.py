import os
import subprocess
from pathlib import Path

# The AppImage's start script, packaging/appimage/AppRun, run in a fake
# AppImage folder whose "python3" is a small shell script.

APPRUN = Path(__file__).parent.parent / "packaging" / "appimage" / "AppRun"


def fake_appdir(tmp_path: Path, python: str) -> Path:
    """Make a folder laid out like the AppImage, with a fake python3."""
    appdir = (tmp_path / "AppDir").resolve()
    (appdir / "usr" / "bin").mkdir(parents=True)
    (appdir / "usr" / "lib" / "gdk-pixbuf").mkdir(parents=True)
    (appdir / "usr" / "lib" / "gdk-pixbuf" / "loaders.cache").write_text("")
    (appdir / "AppRun").write_text(APPRUN.read_text())
    (appdir / "AppRun").chmod(0o755)
    (appdir / "usr" / "bin" / "python3").write_text(f"#!/bin/sh\n{python}\n")
    (appdir / "usr" / "bin" / "python3").chmod(0o755)
    return appdir


def run(appdir: Path, **env: str) -> subprocess.CompletedProcess[str]:
    variables = {"PATH": os.environ["PATH"], **env}
    return subprocess.run(
        [str(appdir / "AppRun"), "clean"],
        env=variables,
        capture_output=True,
        text=True,
        check=False,
    )


def test_root_is_told_to_start_our_own_appimage(tmp_path: Path) -> None:
    appdir = fake_appdir(tmp_path, 'echo "$PLUMEAU_APPIMAGE"')

    result = run(appdir, APPDIR=str(appdir), APPIMAGE="/home/a/Plumeau.AppImage")

    assert result.stdout == "/home/a/Plumeau.AppImage\n"


def test_root_is_never_told_to_start_another_appimage(tmp_path: Path) -> None:
    # Started on its own (extracted) from a terminal that is itself an
    # AppImage: APPIMAGE and APPDIR are the terminal's.
    appdir = fake_appdir(tmp_path, 'echo "[$PLUMEAU_APPIMAGE]"')

    result = run(appdir, APPDIR="/tmp/.mount_Term", APPIMAGE="/opt/Term.AppImage")

    assert result.stdout == "[]\n"


def test_ctrl_c_keeps_the_exit_code_of_plumeau(tmp_path: Path) -> None:
    # Ctrl+C at "Remove?" means no: plumeau ends normally, with code 0.
    # The fake plumeau ignores Ctrl+C, sends it to AppRun, then ends.
    appdir = fake_appdir(tmp_path, "trap '' INT; kill -INT $PPID; exit 0")

    result = run(appdir)

    assert result.returncode == 0


def test_python_never_runs_code_from_the_current_folder(tmp_path: Path) -> None:
    # "python3 -c" would look for its modules in the current folder first:
    # a file json.py there would run. -I (isolated) prevents it.
    appdir = fake_appdir(tmp_path, 'echo "$1"')

    for argument in ["clean", "scan", "--version", "--system", ""]:
        result = subprocess.run(
            [str(appdir / "AppRun"), argument],
            capture_output=True,
            text=True,
            check=True,
        )
        assert result.stdout == "-I\n", argument


def test_folder_name_with_special_characters(tmp_path: Path) -> None:
    # The mount folder starts like the name of the AppImage file.
    appdir = fake_appdir(tmp_path / "R&D|a\\b", 'cat "$GDK_PIXBUF_MODULE_FILE"')
    cache = appdir / "usr" / "lib" / "gdk-pixbuf" / "loaders.cache"
    cache.write_text("@APPDIR@/svg.so")

    assert run(appdir).stdout == f"{appdir}/svg.so"
