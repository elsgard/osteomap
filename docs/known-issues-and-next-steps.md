# Known issues and next steps

Roughly prioritised. "Bug" means wrong behaviour; the rest are gaps.

## Verify first

- **Scientific validation** of the method, the template and the drawing: `docs/scientific-validation.md`. This blocks release, followed by
  technical verification of the code (`docs/technical-verification.md`) and the PhD's check against
  peer-reviewed data (`docs/reference-data-verification.md`).
  Several items below (normalisation, relative colour scale, lenient number parsing) may change as a result.

- **SQLite and Excel import are untested end to end** (the prototyping sandbox couldn't reach cdnjs). Run
  `tests/smoke_test.py` with internet. The sample `fish_specimens.sqlite` should auto-select the view
  `fauna_flat`, pick "(count rows)" and give 939 NISP for perch.

## Bugs / sharp edges

- Elements matching several regions silently go to the first one in list order. Show a warning listing the overlaps.
- Overlapping polygons: clicks hit the topmost one, and shading blends where they overlap. Fine for a schematic but confusing.
- CSV in non-UTF-8 encodings (Windows-1252 from older Excel/Access) shows mojibake. Detect and offer a re-decode with `TextDecoder('windows-1252')`.
- Replacing the picture stretches outlines non-uniformly if the aspect ratio differs.
- A template with a large photo may not fit in localStorage (it then silently drops the image from the autosave).
- Colour scale is relative to the largest share, so figures from different assemblages aren't comparable.
  Add an "absolute 0–100%" or "fixed max" option.
- Editing a vertex: corners can be dragged but not added or removed.

## Features likely wanted

- **MNI mode (proposed, not built).** A NISP/MNI switch with a side-column picker. Each template element gets
  "paired?" and "count per individual". Element MNI = max(L, R) for paired elements, the count for single elements,
  and ceil(count / per-individual) for serial elements such as vertebrae. Region MNI = max of its elements; assemblage
  MNI = max over regions. Regions are shaded by region MNI / max region MNI (a %MAU-like profile). It needs MNE-level data
  (fragments of one element must not be counted twice), and optionally size classes. The formulas must be added
  to `docs/scientific-validation.md` and approved before release.

- **Normalisation:** an optional "expected count per individual" per region (e.g. 21 abdominal vertebrae in perch)
  to give MAU-style values instead of raw NISP shares. Raw NISP over-weights vertebrae in fish.
- Side (L/R) split, or MNE/MNI per region when the data has side/portion.
- Synonym table per database (see data-io.md).
- Species template library and a picker; import of pre-segmented SVG templates (one id'd path per element).
- Compare two assemblages side by side, or small multiples by phase (the filter already selects one value).
- Unit tests for `parseCSV`, `toRe` and `compute` (pure functions, easy to extract).

## Housekeeping

- Single-file offline build: inline sql.js and SheetJS (the PWA already covers offline after a first online visit).
- Bump `CACHE` in `sw.js` on each release, or users may see a stale page until the next reload.
- Add CITATION.cff, a licence (MIT/GPL?) and a Zenodo DOI before the paper.
- The built-in perch drawing is an original schematic: perch-like proportions, about 41 vertebrae, spiny
  and soft dorsal fins. It is not a published osteological plate. Replace it with a licensed plate if one is used in publications.
- All sample data is invented.
