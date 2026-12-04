# Skeletal Region Mapper: handover for Claude Code

You are picking up a small zooarchaeology tool that was prototyped in a Claude chat session.
Read this file first, then `docs/`.

> **Gate before anything is published.** Nothing is announced, tagged, released, given a DOI or described as a
> method until all of these steps are done and recorded in `docs/approvals.md`, in this order:
>
> 1. **Formulas written down from the code** (done: "as built" sections of `docs/scientific-validation.md`).
>    Optionally, a tech person confirms the description matches the code before the scientific reviewer looks at it.
> 2. **Scientific validation** by a scientific reviewer: are these the right formulas, rules and anatomy?
>    `docs/scientific-validation.md`. Corrections go into the spec first.
> 3. **Code updated** to match the approved spec, with test vectors updated to match.
> 4. **Technical verification** by an independent reviewer (not the code's author, not you): does the code
>    compute the approved formulas correctly? `docs/technical-verification.md`.
> 5. **Verification against peer-reviewed data** by a scientific reviewer: the finished tool, run end to end on assemblages
>    published in peer-reviewed sources, reproduces the published results. `docs/reference-data-verification.md`.
> 6. **Text approval** of the README, docs, UI text and paper text, then release.
>
> A failure at step 5 sends the change back to step 2 or 4, and invalidates the approvals for the changed part.

## Approvals must be recorded (ask, don't assume)

Four kinds of content need a named human approver, recorded in `docs/approvals.md`:

1. **Scientific content**: formulas and algorithms (NISP shares, any MNI/MNE/MAU), element-to-region
   assignments, templates and drawings, test vectors, and methodological claims.
2. **Technical verification**: that the implementation matches the approved formulas
   (`docs/technical-verification.md`). The reviewer must be independent of the code's author.
3. **Reference data verification**: the end-to-end check against peer-reviewed data
   (`docs/reference-data-verification.md`), including which datasets and their source/permission.
4. **Text**: user-facing wording in the tool (labels, help, warnings, legends), README and docs, and any
   text describing the tool in the paper or announcements.

What you must do:

- **At the start of each session, ask Jonatan** whether anything has been approved or verified since the last entry in
  `docs/approvals.md` (scientific, technical, reference data or text). For each approval, ask for: the approver's name and title (e.g. "PhD student in archaeology",
  "Senior lecturer", "Research engineer"), affiliation if any,
  the date, exactly what was approved (scope), which version (commit) they reviewed, and where the approval is
  documented (email, signed PDF, PR review). Then add a row. There is **no required degree or role**, but **the approver
  must state their own name and title**. Both are mandatory. If either is missing, or it comes only from
  someone else's description, the approval is not recorded and does not count: ask Jonatan to get it from
  the approver (in the evidence, e.g. their email or signature). The log exists so readers can see who approved what and judge it
  for themselves. Never invent or infer an approver or a title, and never record your own (Claude's) review as an approval.
- **When you change approved content**, say so explicitly: name the approval it invalidates and add a
  "needs re-approval" note to the log. Approval covers the reviewed commit only.
- **Before any release step** (tag, GitHub release, Zenodo DOI, Pages announcement, paper submission),
  check that every scientific, technical, reference-data and text item in scope has a current approval. If not, stop and list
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
docs/scientific-validation.md             formulas and assumptions a scientific reviewer must verify before release (sign-off table)
docs/technical-verification.md            checklist for an independent technical reviewer: code vs. approved formulas
docs/reference-data-verification.md      end-to-end check against peer-reviewed published assemblages
docs/approvals.md                         log of all approvals (scientific, technical, reference data, text), per commit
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
