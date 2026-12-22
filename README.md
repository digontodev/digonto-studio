# Digonto Suite

The installer for all Digonto programs.

Digonto Suite contains **every Digonto program** in one download. It installs them all together, updates or repairs them, and removes them all together again. It has no window of its own besides the installer: every program gets its own icon.

Part of the **Digonto** programs - [digonto.dev](https://digonto.dev). Works completely offline: no account, no internet, no tracking.

## Download

Get the newest version from the **[Releases page](https://github.com/digontodev/digonto-suite/releases/latest)**:

| System | File |
|---|---|
| Windows 10 / 11 (64-bit) | `digonto-suite-windows.exe` |
| macOS 13 or newer, M chip | `digonto-suite-macos-mchip.dmg` |
| macOS 13 or newer, Intel | `digonto-suite-macos-intel.dmg` |
| Ubuntu 24.04+ / Debian 13+ (64-bit) | `digonto-suite-linux.deb` |
| Ubuntu / Debian on ARM | `digonto-suite-linux-arm64.deb` |
| Windows on ARM | `digonto-suite-windows-arm64.exe` (without SSH, PDF, Tools, Vector, DTF RIP, Sublimation for now) |

- **Windows:** run the setup file. Windows may show "Windows protected your PC": click *More info* > *Run anyway* (the program is not signed yet).
- **macOS:** open the .dmg and drag the program into Applications, then open it. The first time, macOS says it cannot verify the program (it is not signed with an Apple developer account yet): open **System Settings > Privacy & Security**, scroll down and click **Open Anyway**, then open the program again. This is needed only once.
- **Removing everything:** open Digonto Suite again (Windows: *Settings > Apps > Digonto (all programs)*) and choose *Uninstall all*; Ubuntu / Debian: `sudo apt remove digonto-studio`.
- **Ubuntu / Debian:** `sudo apt install ./digonto-suite-linux.deb`

## Build it yourself

The installers are made by GitHub Actions (`.github/workflows/release.yml`) on Linux, macOS and Windows.
To build on your own computer: install the libraries in `requirements.txt` and PyInstaller, then run
`python packaging/build.py --root .. --apps all --package digonto-studio`.

To run from source: `pip install --require-hashes -r requirements.txt` then `python digonto_studio.py`.

## Licence

GNU Affero General Public License v3.0 or later - see [LICENSE](LICENSE). Copyright (C) Digonto.

## Contributing

Bug reports, ideas and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md); every commit needs a DCO sign-off (`git commit -s`).
