# PROJECT NOTES – Digonto Suite (was Digonto Studio)

Updated 22 Dec 2026. Context and rules: [CONTEXT.md](CONTEXT.md).

## Status
- **3.3.0:** renamed to **Digonto Suite** (Studio is only the installer). Visible name, windows, Mac .app and .dmg
  are "Digonto Suite"; the repo, the slug `digonto-studio`, the Linux package and the download file names stay, so
  updates and the digonto.dev links keep working. Macs: the new version removes the old "Digonto Studio.app".
  New programs inside: Digonto Notes, Digonto Slides, Digonto Mail.
- **3.2.0 (in PR):** Digonto Video added to the programs Studio installs.
- **3.1.0 (in PR):** the old Studio program window (grid of all programs) is gone on every system. Opening Studio
  (Mac Applications, Windows `digonto-studio.exe`, Linux) always opens the installer: install, update or uninstall
  the ticked programs together. Files given to Studio go straight to the program that opens them.
- Version **3.0.1**, released 11 Dec 2026 (native build for M-chip Macs; pick programs again, all ticked by default).
- Only the installer since 3.0.0.

## Open / next
- Move Studio to the new Digonto look (glass, round buttons, Dusk colours) when it is released again.
- Keep its program list in step with the 16 app repos.
- Not shipped in DigontoOS (by decision) – no apt entry.

## Where work happens
Claude project "Digonto", chat **apps**. Project doc: `claude/digonto-apps-handoff.md`.
