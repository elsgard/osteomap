# Verification against peer-reviewed data (acceptance test)

**Status: NOT DONE.**

This is the last check before release. The formulas have been approved (scientific validation) and the code has
been checked against them (technical verification). Now a scientific reviewer runs the **finished tool end to end** on data
whose correct results are already known, and confirms that it gives those results. The known results must come from **peer-reviewed** publications, so the
reference is independent of everyone involved in building the tool. This catches what the
earlier reviews can miss: misunderstandings between the reviewers, column and vocabulary mapping in real
exports, region definitions that differ from published practice, and figures that look right but mislead.

## 1. Choose reference datasets

Use at least two datasets, each from a **different peer-reviewed publication** (journal article, peer-reviewed
monograph or conference proceedings). Each must contain:

- element-level counts (NISP per element, and side or MNE if MNI is tested), in the publication itself or its
  supplementary data or a linked data repository, **and**
- the publication's own body-part results (percentages per region, %MAU, MNI, or cranial:postcranial ratios),
  which become the expected values.

Prefer fish, ideally Percidae, to match the template, and at least one publication by authors not connected to
this project.

Not acceptable as reference data: unpublished data, grey literature, preprints, or results calculated by
the project team (including the reviewer's own unpublished work). Those can be extra checks but don't count
for sign-off. A doctoral thesis counts only if its examination is accepted as peer review in the field; the
reviewer decides, and records the reasoning in `SOURCE.md`.

- [ ] Optional extra: a **blind check**. Someone else picks a peer-reviewed dataset and transcribes it; the reviewer runs
      the tool without seeing the published answers.

For each dataset record: full citation with DOI, journal/publisher, the table or figure numbers used, who holds
the rights, and permission to include the data in the public repository. If permission is missing, keep the
data out of the repository and keep only the comparison results.

## 2. Store it reproducibly

```
samples/reference/<short-name>/
  SOURCE.md        citation + DOI, peer-review venue, page/table numbers, licence/permission, transcription notes
  data.csv         the input as the tool reads it (transcribed exactly; corrections noted in SOURCE.md)
  template.json    the template used, with region definitions matching the publication's body-part groups
  expected.csv     region, expected value, unit (%NISP, NISP, MNI ...), source table/figure
  result.csv       the tool's output (saved results CSV)
  comparison.md    side-by-side table, differences, explanations, conclusion
```

Claude Code: add a test that runs every folder in `samples/reference/` and compares the output with
`expected.csv` within the tolerance stated there, so the check repeats automatically on every change.

## 3. Run and compare

- [ ] Use the tool the way an end user would (the published GitHub Pages build or the release candidate), not developer shortcuts.
- [ ] Match the publication's settings: the same denominator, filters, counting unit and region groupings.
- [ ] Compare every region value. Set the tolerance in advance (e.g. exact for counts; ±0.1 percentage
      points for shares, to allow for the publication's rounding).
- [ ] Check the figure as well as the numbers: does the shaded skeleton tell the same story as the publication?

## 4. Handle differences

Every difference must be explained. Possible explanations, roughly in order of likelihood:

1. a transcription error in `data.csv`,
2. different region definitions or element vocabulary from the publication's (fix the template, not the tool),
3. different counting rules (e.g. the publication excludes fin rays or uses MNE),
4. rounding in the publication,
5. an error in the publication,
6. **a bug or a method error in the tool**, which must be fixed. The relevant approval (scientific or technical)
   is then invalidated, and those reviews must be redone for the changed part.

Write the explanation for each difference in `comparison.md`. "Close enough" is not an explanation.

## 5. Sign-off

Record in `docs/approvals.md` (section "Reference data verification"): who ran it, which datasets, the tool
version (commit) and the outcome.

| Dataset (citation + DOI) | Run by (name + title, both required) | Date | Commit | Result (match / explained differences / fail) |
|---|---|---|---|---|
| | | | | |
