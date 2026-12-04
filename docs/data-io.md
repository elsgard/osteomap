# Data in and out

## In

| Path | How | Notes |
|---|---|---|
| CSV/TSV file | file picker | Delimiter auto-detected from the header line (`,` `;` tab `|`). UTF-8; BOM stripped. Quoted fields with `""` escapes and newlines are handled. **Not handled:** other encodings (old Windows-1252 exports with å/ä/ö will show mojibake), or a header that isn't on line 1. |
| Pasted rows | textarea | Copying cells from Excel/LibreOffice gives tab-separated text, so it works. |
| Excel (.xlsx/.xls/.ods) | file picker | SheetJS 0.18.5 from cdnjs, loaded lazily. First sheet by default, sheet picker if there are several. First non-empty row = headers. **Untested end to end.** |
| Drag and drop | anywhere on the page | Routed by extension to the loaders above; images go to the picture, `.json` to the template. |
| SQLite | file picker + SQL box | sql.js (asm build) from cdnjs, loaded lazily. Lists tables and views, and preselects one whose name looks like fauna/bone/zoo/nisp/spec. Any SELECT works, so joins and GROUP BY can be done here. Whole file is loaded into memory. **Untested end to end** (see CLAUDE.md). |
| Picture | file picker | Any image the browser can show (PNG, JPG, SVG, WebP). Stored as a data URL inside the template. Existing outlines are scaled to the new size. |
| Template | JSON file picker | Replaces the current template (undoable). |
| Built-in | buttons | Perch template (default) and invented sample data. |

### Expected table shapes

Either one row per element (summed NISP column) or one row per specimen (choose "(count rows)").
Columns are guessed from headers:

- element: `/element|bone|skel|anat|elem/i`
- NISP: `/nisp|count|antal|^n$|quant|frag/i`, otherwise count rows
- filter: `/taxon|species|art|taxa/i`, preset to the taxon with the most rows

The filter takes one column and one value. Multi-filter (taxon AND phase) is not supported, but it can be
done in SQL for SQLite sources.

### Element vocabulary

Matching is by name, so the vocabulary is the real integration problem. Databases differ: "opercle" vs
"operculum" vs "Operculare"; Swedish names; codes like "OPE". The built-in template lists common
English variants. Options:

- per-database synonym table (CSV `source_name,region` or `source_name,canonical_name`) loaded alongside the template,
- the "Not mapped → Add" flow (exists) plus saving the template, which works today but is manual,
- matching on element codes when the DB has them.

## Out

| What | Standalone (Pages / local file) | Embedded (claude.ai artifact) |
|---|---|---|
| Shaded picture | downloads PNG (≤2400 px wide, legend included) and SVG (vector, best for publication) | PNG shown in a dialog to save manually |
| Results | downloads `region-map-<filter>-<date>.csv`: `region,nisp,percent,elements_matched`, plus unmapped rows (UTF-8 with BOM so Excel reads å/ä/ö) | copied to clipboard |
| Template | downloads `region-template-<date>.json`; always autosaved to `localStorage['osteomap.fish1']` | copied to clipboard |

`localStorage` is per browser and per origin. Clearing browser data loses it, and on `file://` URLs
browsers treat origin differently (Chrome shares one origin for all local files, Firefox scopes per file).
Templates with large photos can exceed the ~5 MB quota. The code then falls back to saving without the image.

## Connecting to the real database (to decide)

A browser page cannot talk to PostgreSQL, MySQL, SQL Server, MS Access or FileMaker directly. In order of
how little the end user has to do:

1. **Export to CSV** from the database with a saved query/report that produces `taxon, context, element, nisp`.
   No code; one instruction sheet for the PhD. Probably the right default.
2. **SQLite/GeoPackage files** open directly (already supported). Access can export to SQLite with tools,
   but not natively.
3. **A database that has a web API** (e.g. a lab's REST endpoint, or Open Context / tDAR for published data): fetch from the page.
   This needs CORS on the server and doesn't work inside the artifact sandbox.
4. **A small local helper** (Python or Java) that queries the DB and serves JSON to the page. This gives the most power,
   but it means an install, which conflicts with the zero-install requirement.
