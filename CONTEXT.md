# CONTEXT – Digonto Studio

> Read this first. Status and open work: [PROJECT_NOTES.md](PROJECT_NOTES.md).

## What it is
**Digonto Studio** – the installer for all Digonto programs on Windows, macOS and Ubuntu/Debian: one download that
installs, updates, repairs or removes every Digonto program together (each program gets its own icon).
Since 3.0.0 it is only the installer (no editor of its own, no Logo). Its banner is the official Digonto logo.
Free and open source (AGPL-3.0-or-later), offline.

**Not part of DigontoOS** – DigontoOS gets the apps one by one through apt (digonto-os-update).

## Structure
- `digonto_studio.py` (entry point) – starts the installer (no Studio program window since 3.1.0)
- `digonto_ui.py` – shared Digonto look (not yet updated to the newest glass look)
- `packaging/build.py` – builds the bundle from all app repos; `packaging/installer/` – installer back-end
  (`backend.py`) and UI; `packaging/ai/` – build helpers for the optional AI engines; `launcher.py`
- `assets/` – Digonto logo/banner (also used by DigontoOS), icons
- `digonto-app.json` – manifest (version), `requirements.txt` (pinned with hashes)
- `.github/workflows/release.yml` – builds Windows setup, macOS Intel + M chip .dmg, Linux .deb; `dco.yml`

## Release
Raise `version` in `digonto-app.json`, then Actions → Release (publish) or a `vX.Y.Z` tag.
Assets: `Digonto-Studio-<version>-Windows-Setup.exe`, `digonto-studio-macos-mchip.dmg`,
`digonto-studio-macos-intel.dmg`, `digonto-studio_<version>_amd64.deb`.

## Rules
Same as all Digonto apps: offline, light, few pinned dependencies, simple English, Windows + macOS + Linux,
Digonto Dusk look, commits signed off (DCO).
