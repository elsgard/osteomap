# Skeletal Region Mapper: handover for Claude Code

You are picking up a small zooarchaeology tool that was prototyped in a Claude chat session.
Read this file first, then `docs/`.

> **Gate before anything is published:** the method has not been scientifically validated.
> `docs/scientific-validation.md` lists every formula, rule and anatomical assumption the PhD must verify
> and sign off. Don't announce, tag a release, mint a DOI or describe the tool as a method until that
> sign-off table is filled in. If the PhD changes the method, change the code and the test vectors to match.
> After that, `docs/technical-verification.md` must be completed by an independent technical reviewer: someone
> other than the code's author (and not you) checks that the code computes the approved formulas correctly,
> including an independent reference implementation for cross-checking.

## Approvals must be recorded (ask, don't assume)

Three kinds of content need a named human approver, recorded in `docs/approvals.md`:

1. **Scientific content**: formulas and algorithms (NISP shares, any MNI/MNE/MAU), element-to-region
   assignments, templates and drawings, test vectors, and methodological claims.
2. **Technical verification**: that the implementation matches the approved formulas
   (`docs/technical-verification.md`). The reviewer must be independent of the code's author.
3. **Text**: user-facing wording in the tool (labels, help, warnings, legends), README and docs, and any
   text describing the tool in the paper or announcements.

What you must do:

- **At the start of each session, ask Jonatan** whether anything has been approved or verified since the last entry in
  `docs/approvals.md` (scientific, technical or text). For each approval, ask for: the approver's name, their role/qualification and affiliation,
  the date, exactly what was approved (scope), which version (commit) they reviewed, and where the approval is
  documented (email, signed PDF, PR review). Then add a row. Never invent or infer an approver, and never
  record Jonatan's or your own review as scientific approval unless Jonatan states he is the qualified approver.
- **When you change approved content**, say so explicitly: name the approval it invalidates and add a
  "needs re-approval" note to the log. Approval covers the reviewed commit only.
- **Before any release step** (tag, GitHub release, Zenodo DOI, Pages announcement, paper submission),
  check that every scientific, technical and text item in scope has a current approval. If not, stop and list
  what is missing instead of proceeding.
- Keep the sign-off table in `docs/scientific-validation.md` consistent with `docs/approvals.md`;
  the approvals log is the source of truth.

## What it is

A single self-contained web page (`src/region-mapper.html`, about 430 lines, vanilla JS, no build step).
The user:

1. puts a skeleton picture on screen (a schematic perch, family Percidae, is built in),
2. outlines body regions on it as polygons,
3. lists which element names belong to each region (with `*` wildcards),
4. loads NISP data (CSV/TSV file, pasted rows, or a SQLite file plus SQL query),
5. sees each region shaded by its share of NISP, with a table and a list of unmapped element names,
6. saves the result as a PNG, copies a results CSV, and saves/loads the region "template" as JSON.

The same file runs in two modes, detected at load (`EMBED = window.self !== window.top`):

- **Standalone** (GitHub Pages, local file): real file downloads (PNG, SVG, CSV, JSON), and a service worker
  for offline use/installation as a PWA (https or localhost only). `.github/workflows/pages.yml` deploys it.
- **Embedded** (claude.ai artifact, a sandboxed iframe): downloads are blocked, so exports go to the clipboard or a dialog.

## Goals for this session (from the owner, Jonatan)

1. **Architecture**: review it and decide what it should become (keep as one file, split into modules, add a build?).
2. **Data in and out**: how data gets into the tool and how results leave it. Especially, how it should
   connect to the real research database, which is not yet known. See `docs/data-io.md`.
3. **Running it**: a PhD researcher with no computer literacy must be able to run it with no install,
   no terminal and no configuration. See `docs/running-for-non-technical-users.md`.

Start by asking Jonatan the open questions at the end of `docs/running-for-non-technical-users.md`
if he hasn't already answered them. The answers drive most of the decisions.

## Layout

```
src/region-mapper.html        the whole app (HTML + CSS + JS in one file)
src/sw.js, manifest.webmanifest, icon*   PWA bits for the Pages build
.github/workflows/pages.yml   assembles _site/ from src/ + samples/ and deploys to Pages
samples/                      test data (all invented)
  fish_nisp_aggregated.csv    taxon,context,element,nisp: one row per element and context
  fish_nisp_semicolon.csv     same, semicolon-separated, Swedish headers, BOM (Excel-in-Sweden style)
  fish_specimens.sqlite       normalised: taxon, context, specimen tables + view fauna_flat (1 row per specimen)
  fish_nisp.xlsx              same data as an Excel workbook (sheet "Fauna" + a "Notes" sheet)
  fish_perch_template.json    the built-in perch template as the app exports it
  validation_example.csv      hand-checkable example; expected results in docs/scientific-validation.md §6
tests/smoke_test.py           Playwright smoke test of the main paths
docs/architecture.md          state, data flow, code map, design decisions
docs/data-io.md               every way data enters and leaves, formats, limits
docs/running-for-non-technical-users.md   deployment options and a recommendation
docs/known-issues-and-next-steps.md       bugs, gaps, ideas, roughly prioritised
docs/scientific-validation.md             formulas and assumptions the PhD must verify before release (sign-off table)
docs/technical-verification.md            checklist for an independent technical reviewer: code vs. approved formulas
docs/approvals.md                         log of who approved scientific content, technical verification and text, for which commit
```

## Run and test

- Open `src/region-mapper.html` in a browser. Nothing else is needed, except internet the first time
  a SQLite or Excel file is opened (sql.js and SheetJS load from cdnjs on demand; the service worker caches them).
- To try the Pages build with the service worker: copy src/ as the workflow does into a folder and run
  `python3 -m http.server` there, then open http://localhost:8000.
- Tests: `pip install playwright && playwright install chromium && python tests/smoke_test.py`
  (env `CHROME=/path/to/chrome` to use a system Chrome).
- **The SQLite and Excel paths have not been tested end to end.** The prototyping sandbox could not reach
  cdnjs, so the test skips them. Downloads, drag-and-drop, the iframe fallback and offline loading through the
  service worker were tested. Run the smoke test on a machine with internet first. If it fails,
  that's the first bug to fix.

## Conventions in the current code

- All user-supplied strings go through `esc()` before entering HTML/SVG strings. Keep it that way:
  element names come from foreign databases.
- Coordinates are in the picture's own pixel space (SVG `viewBox` = image natural size).
- `update(full)` is the only way to refresh after a state change: compute, then render, then panel, then results.
- Call `push()` before mutating `st` so Undo works. `save()` after.
- Keep the app working as a single static file unless Jonatan decides otherwise. Zero-install
  is a hard requirement for the end user.
