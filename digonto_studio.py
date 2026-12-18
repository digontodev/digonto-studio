#!/usr/bin/env python3
"""Digonto Studio - only the installer for all Digonto programs (Windows, macOS, Linux).

There is no Studio program window any more: opening Studio always opens the installer, where the ticked
programs are installed, updated or removed together. Every program has its own icon and is started from there.
Files given to Studio (old file links) are handed to the program that opens them.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
APP_NAME = "Digonto Studio"
VERSION = "3.2.0"


def main():
    sys.path.insert(0, os.path.join(HERE, "packaging"))
    import launcher                                   # the same starter the installed packages use
    files = [a for a in sys.argv[1:] if not a.startswith("-") and os.path.isfile(a)]
    if files and os.path.isdir(launcher.APPS):
        return launcher.open_files(files)
    sys.path.insert(0, os.path.join(HERE, "packaging", "installer"))
    import digonto_installer
    try:
        import backend
        be = backend.Backend()
    except Exception:                                 # noqa: BLE001 - a developer copy has no package to install
        be = None
    return digonto_installer.main(be, welcome="--welcome" in sys.argv)


if __name__ == "__main__":
    sys.exit(main() or 0)
