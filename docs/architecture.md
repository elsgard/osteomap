# Architecture

## Shape

One static HTML file. No framework, no build, no server. All logic runs in the browser and no data
leaves the machine: files are read with `FileReader`/`File.text()` and never uploaded.

External requests:

| What | When | Needed? |
|---|---|---|
| Google Fonts (Archivo, IBM Plex Sans) | page load | No, falls back to system fonts. Note: loading Google Fonts from an EU site has GDPR implications (IP sent to Google); self-host if published. |
| `sql.js` 1.10.3 `sql-asm-memory-growth.js` from cdnjs | first time a SQLite file is opened | Yes for SQLite. The asm.js build is used on purpose: the wasm build needs to fetch a `.wasm` file, which the artifact sandbox may block. Outside the sandbox the wasm build is faster. |

## State

```js
st = {                       // the "template": everything the user builds, persisted
  img: 'data:...',           // picture as a data URL (built-in perch is a generated SVG)
  w, h,                      // picture's pixel size = SVG viewBox
  regions: [{
    name: 'Opercular series',
    elements: ['opercle', 'preopercle', 'branchiostegal*'],   // match patterns
    polys: [[[x,y], ...], ...],                               // one or more outlines
    lab: [x,y]               // optional fixed label position (built-in template uses it)
  }]
}
data  = { cols: [...], rows: [{col: 'string value'}] }   // last loaded table, all values strings
stats = { res: [{n, p, els}], un: [[element, n]], all, mapped, max }   // derived by compute()
sel, mode ('sel'|'draw'), draft (points being drawn), hist (undo stack of JSON snapshots, max 60), drag
```

## Data flow

```
file / paste / SQL ──► parseCSV() or sql.js ──► setData() ──► auto-pick columns ─┐
                                                                                  ▼
user edits regions / columns / filter ───────────────────────────────────────► update()
                                                                                  │
                         compute() ──► render() (SVG plate) ──► panel() ──► results()
                                                                                  │
                           plate(true) ──► SVG string ──► canvas ──► PNG data URL (dialog)
                           st ──► JSON (clipboard / localStorage) ; stats ──► CSV (clipboard)
```

### compute(): the core rule

1. Filter rows on the optional filter column/value.
2. Normalise each element name: trim, lower-case, collapse whitespace.
3. Count per element: sum of the NISP column (comma decimals accepted), or 1 per row if
   "(count rows)" is chosen. Use that option for one-row-per-specimen databases.
4. Each element is assigned to the **first** region (in list order) with a matching pattern.
   Patterns are anchored and case-insensitive, and `*` means "anything". No double counting,
   but order matters and there is no warning when patterns overlap.
5. Share = region NISP / denominator, where the denominator is mapped NISP (default) or all NISP.
6. Colour = linear ramp relative to the **largest** share, not an absolute 0–100 scale.

## Code map (src/region-mapper.html)

Sections are marked `/* ---------- name ---------- */`:

- **default picture**: procedural perch drawing. `top(x)`, `bot(x)` (body outline), `cyv(x)` (spine line),
  `dh/ah` (dorsal/anal fin heights). `DEF` holds the default template. The vertebral and fin region
  polygons are computed from the same functions via `band()`, so the drawing and the regions stay aligned.
- **colour ramp**, **geometry**: `area`, `centroid` (label placement), `toSvg` (pointer to picture coords).
- **statistics**: `toRe`, `compute`.
- **drawing**: `plate(exp)` builds the SVG for both screen and export; `render()` adds handles and the draft.
- **region list & editor**: `chips()`, `panel()`.
- **results**: `results()`, `update()`.
- **mode & toolbar**: drawing, finishing, undo, pointer handlers (drag corner handles in Select mode).
- **picture**: replacing the image rescales existing outlines to the new size.
- **data**: `parseCSV` (RFC 4180-ish, auto-detects `, ; tab |`, strips BOM), `setData` (column guessing
  by header regex, including Swedish "Antal"), SQLite loading, the sample data.
- **export**: clipboard copy with textarea fallback, template load, PNG render.

## Why it looks like this

The artifact host imposes a strict CSP and a sandboxed iframe: no file downloads, no `alert/prompt`,
no fetch to arbitrary hosts, scripts only from a few CDNs. Hence:

- exports go to the clipboard or appear as an image in a dialog for the user to save, instead of downloading,
- dialogs are in-page `<dialog>`,
- everything is inline in one file.

Outside the artifact (GitHub Pages, a local file), these limits go away. Real downloads
(`<a download>` / Blob URLs) should replace the clipboard flows; feature-detect, or build two variants.

## Decisions worth revisiting

- **Single file vs modules.** Readable at 430 lines, but `compute()` and the CSV parser deserve unit
  tests. Options: keep one file and add a tiny test harness that imports the functions via
  `<script type="module">`; or split into ES modules and inline them at release with a 20-line script.
- **Polygons on a raster vs. pre-segmented SVG.** Pre-segmented SVG templates (one `<path id>` per
  element or zone, as in Yvinec et al. 2007 / Orton 2010) would allow element-level shading and need no drawing.
  The polygon tool stays useful for arbitrary pictures. Supporting both is plausible: import an SVG and
  treat each `id`'d path as a region.
- **Strings everywhere.** `data.rows` values are strings; numbers are parsed in `compute()`.
- **Undo** is whole-state JSON snapshots. Simple, and fine at this size.
