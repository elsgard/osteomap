# Technical verification (must be done before publishing)

**Status: NOT VERIFIED.**

The scientific review (`docs/scientific-validation.md`) decides **what** the tool should compute.
This review checks that the code **actually computes it**, correctly, for all inputs it accepts.
It is done by a technically competent reviewer (a developer, data scientist or statistician) who did
not write the code. Prototyping help from an AI assistant does not count as review.

Order: the scientific sign-off comes first. Verify the code against the **approved** formulas, not against
the current behaviour. Where code and approved spec disagree, the code is wrong.

Record the result in `docs/approvals.md` (section "Technical verification") with name, role, date and the
commit reviewed.

---

## A. Core calculation: `compute()`

- [ ] Filtering: only rows where the filter column equals the chosen value exactly; "(all)" keeps every row.
- [ ] Element normalisation (`norm`): trim, lower-case, collapse whitespace. It is applied identically to data and patterns.
- [ ] Counting: sum of NISP per element, or 1 per row in "(count rows)" mode.
- [ ] Assignment: each element to the first region whose pattern matches. No element is counted in two regions.
      The sum of region NISP equals `mapped`, and `mapped` + unmapped NISP equals `all`.
- [ ] Shares: `100 × region / denominator`; a denominator of 0 gives 0, not NaN or Infinity.
- [ ] Floating point: sums of non-integer NISP don't produce visible errors (e.g. 0.1+0.2 shown as 0.30000000000000004).
- [ ] Results don't depend on row order or element order in the data.

## B. Number parsing (known risk points, see validation §2)

- [ ] `parseFloat` after replacing the **first** comma only: `1,234` (thousands) → 1.234 and `1.234,5` → 1.234 are wrong.
- [ ] Trailing text is accepted silently (`12abc` → 12).
- [ ] **Excel:** sheets are read with `raw:false`, i.e. as *formatted* text. A cell showing `1,234` with
      a thousands format is read as 1.234. Probably read raw numeric values instead. Verify with a workbook
      that uses thousands separators and Swedish locale formats.
- [ ] SQLite: NULL becomes empty, so it counts as 0. Numeric and text types are both stringified.

## C. Pattern matching: `toRe`

- [ ] `*` becomes `.*`; every other regex metacharacter is escaped (test with `(L)`, `c1+c2`, `a.b`, `[x]`, `\\`).
- [ ] Patterns are anchored (`^…$`): `rib` must not match `ribbon` or `pleural rib`. The latter needs its own pattern, which the perch template has.
- [ ] Empty or whitespace-only patterns are ignored.
- [ ] Unicode: å, ä, ö, and accented Latin forms behave as expected. Lower-casing uses the JS default locale rules.

## D. Input parsing: `parseCSV`, `aoa2data`, `setData`

- [ ] The delimiter is detected from the header line only. A quoted header containing commas could mislead the count.
- [ ] Quoted fields, escaped quotes (`""`), embedded newlines, CRLF/LF/CR, BOM, trailing blank lines.
- [ ] Ragged rows (fewer or more cells than headers).
- [ ] **Duplicate column names**: `Object.fromEntries` keeps only the last one. Should duplicates be renamed or rejected?
- [ ] Column auto-detection regexes can pick the wrong column: the filter regex `/taxon|species|art|taxa/` matches
      "p**art**" and "**art**efact"; the NISP regex `/…|frag/` matches "fragmentation". Verify, and tighten them
      (e.g. whole-word matches).
- [ ] Very large inputs (100k rows): correct totals and acceptable speed.

## E. Display and export

- [ ] The colour of each region equals `ramp(share / max share)`; the legend maximum equals the largest share.
- [ ] Rounding: labels use whole numbers at ≥10% and one decimal below; the CSV uses two decimals. Displayed values
      are consistent with the CSV.
- [ ] **The figure matches the numbers**: the PNG and SVG exports show the same values and colours as the screen and the
      CSV, for both denominators and with a filter applied. The exports use the same `plate()` function as the screen,
      so confirm nothing differs.
- [ ] Results CSV: quoting of names with commas, semicolons, quotes and newlines; UTF-8 with BOM; opens correctly in Excel
      and LibreOffice with Swedish locale settings.
- [ ] Template export/import round-trip is lossless (regions, element lists, outlines, label positions, picture).
- [ ] Replacing the picture rescales outlines and label positions proportionally.
- [ ] Undo restores exact previous states.

## F. Independent cross-check (differential test)

The strongest check is a second implementation written **from the approved spec only**, without reading the
JavaScript:

- [ ] Write a reference implementation (Python or R) in `tests/reference/` that takes a data file, a template
      JSON, a filter and a denominator, and outputs region NISP and shares.
- [ ] Run both on every file in `samples/`, on `samples/validation_example.csv` (expected values in
      validation §6), and on a few hundred randomly generated datasets (random element names, including
      unmapped ones, decimals, blanks, mixed case and whitespace, overlapping patterns).
- [ ] Outputs agree exactly (NISP) and to 1e-9 (shares). Investigate every disagreement and decide which side is wrong.
- [ ] Add the reference comparison to the test suite so it runs on every change.

## G. Test coverage

- [ ] Unit tests for the pure functions: `norm`, `toRe`, `parseCSV`, `aoa2data`, `compute` (extract it to take
      inputs as arguments instead of reading the DOM), `centroid`/`area`, `ramp`.
- [ ] `tests/smoke_test.py` passes **including** the SQLite and Excel paths (they need internet; not yet run).
- [ ] Tests run in CI (GitHub Actions) on every push, and the Pages deploy only happens after they pass.

## H. Future features

Every new formula (MNI, MNE, %MAU, side handling, synonym tables) needs its own section here **and**
scientific approval before it ships.

---

## Sign-off

| Section | Verified by (name + title, both required) | Date | Commit reviewed | Outcome / issues found |
|---|---|---|---|---|
| A Core calculation | | | | |
| B Number parsing | | | | |
| C Pattern matching | | | | |
| D Input parsing | | | | |
| E Display and export | | | | |
| F Independent cross-check | | | | |
| G Test coverage | | | | |
