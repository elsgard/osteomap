# Running it for a non-technical user

Requirement: a PhD researcher with no computer literacy can run it. That means no install, no terminal,
no configuration, nothing that breaks when the browser updates, and data that stays private.

## Options

| | How they open it | Install | Offline | Data privacy | Saving files | Maintenance |
|---|---|---|---|---|---|---|
| **A. Claude artifact link** (current) | click a claude.ai link | none | no | files stay in browser | clipboard/dialog only | republish via Claude |
| **B. Static website** (GitHub Pages or a university web space) | click a bookmark | none | no, unless it is also a PWA | files stay in browser | real downloads | push to repo |
| **C. Single HTML file** (email / USB / shared drive) | double-click the file | none | yes, if sql.js and fonts are inlined | files stay in the machine | real downloads | send a new file, so version drift is likely |
| **D. Desktop app** (Tauri/Electron) | app icon | installer (IT may block) | yes | local | native dialogs | signing and updates are work |
| **E. Page + local DB helper** | start helper, then open page | Python/Java runtime | yes | local | yes | most fragile |

## Recommendation (to confirm with Jonatan)

**B as the main route, C as the offline fallback, from the same source.**

- Host on GitHub Pages under a short URL; the PhD bookmarks it. Data never leaves their browser, which is easy
  to explain to an ethics board or a museum.
- Release script inlines sql.js (wasm build as base64, or the asm build) and drops Google Fonts (self-host or
  system fonts). The same file then works from a USB stick with no internet.
- Replace the clipboard flows with real downloads ("Save picture", "Save results", "Save template").
- Ship species templates as files next to the page (`templates/perch.json`, later cod, pike, sheep...),
  pickable from a dropdown rather than via a file dialog.
- Data entry for them stays "export CSV from the database, open it here". Give them a one-page instruction
  sheet with screenshots for their specific database.

**Status:** route B is implemented. The Pages workflow, real downloads, drag-and-drop, Excel import, a PWA
manifest and a service worker (offline after first visit, including the cached sql.js/SheetJS) are all in place,
and Google Fonts have been removed. Still to do for route C: a release script that inlines sql.js and SheetJS so a
single file works offline from a USB stick.

## UX work for this audience

- First-run guide: three numbered steps already exist in the UI. Add a short "How to" panel with pictures.
- Plain-language errors (e.g. "This file looks like it isn't UTF-8. In Excel choose *CSV UTF-8* when saving").
- Swedish UI strings, if the user wants them. Keep strings in one object to make that easy.
- Bigger touch targets are already in place; drawing with a mouse is the realistic case.
- Warn before leaving the page if the template has unsaved changes, so they don't rely on localStorage.
- No settings they can break. Hide "share of all vs mapped NISP" behind an "Advanced" fold?

## Open questions for Jonatan / the PhD

1. Which database do they use (product, version), and can they make a saved query or export there?
2. What OS and browser do they have, and can they install anything at all (university-managed laptop)?
3. Do they need to work offline (museum stores, fieldwork)?
4. Which species/templates do they need beyond perch? Do they have their own skeleton plates (and the rights to use them)?
5. Is raw %NISP enough, or do they need MNE/%MAU-style correction for how many of each element a skeleton has?
6. Do results go into a thesis (then vector SVG/PDF export and fixed colour scales across figures matter)?
7. Who maintains templates and the tool after handover?
