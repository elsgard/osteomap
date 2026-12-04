# Verification against proven data (acceptance test by the PhD)

**Status: NOT DONE.**

This is the last check before release. The formulas have been approved (scientific validation) and the code has
been checked against them (technical verification). Now the PhD runs the **finished tool end to end** on data
whose correct results are already known, and confirms that it gives those results. This catches what the
earlier reviews can miss: misunderstandings between the reviewers, column and vocabulary mapping in real
exports, region definitions that differ from published practice, and figures that look right but mislead.

## 1. Choose reference datasets

Use at least two, and ideally of different kinds:

- [ ] **A published assemblage** with element-level counts (NISP per element, and side or MNE if MNI is
      tested) *and* published body-part results (percentages per region, %MAU, MNI, or cranial:postcranial
      ratios). Fish, preferably Percidae, to match the template.
- [ ] **The PhD's own previously analysed data**, where the body-part figures were calculated by hand or in a
      spreadsheet and are already trusted (e.g. from a thesis chapter).
- [ ] Optional: a **blind check**. Someone else prepares a dataset and its expected results; the PhD runs the tool without
      seeing the answers.

For each dataset record: full citation or origin, who holds the rights, and permission to include the data
in the public repository. If permission is missing, keep the data out of the repository and keep only the
comparison results.

## 2. Store it reproducibly

```
samples/reference/<short-name>/
  SOURCE.md        citation, page/table numbers, licence/permission, notes on how the data were transcribed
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

| Dataset | Run by (name, role) | Date | Commit | Result (match / explained differences / fail) |
|---|---|---|---|---|
| | | | | |
