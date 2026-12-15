# Run by Python at start-up inside the AppImage. The libraries are already
# loaded by now: forget their folder, so that the programs plumeau starts
# (dpkg-query, flatpak, pkexec) use the system's own libraries.
import os

os.environ.pop("LD_LIBRARY_PATH", None)
