# Scientific validation (must be done before publishing)

**Status: NOT VALIDATED.** Everything below was written by a software developer and an AI assistant.
Before the tool, a paper or the GitHub link goes public, a scientific reviewer must go through
this list, correct what is wrong, and sign it off at the bottom. No particular degree is required; the reviewer's name and title are
recorded in `docs/approvals.md`. Nothing in the tool should be described
as a method until then.

How to use this file: each item states **what the tool does now** (the "as built" behaviour, taken from the
code) and **what needs checking**. Fix the method first, then change the code to match. Don't change the
documentation to match the code.

---

## 1. What is being measured

**As built:** the share of NISP per body region.

```
For the rows that pass the filter:
  NISP(element)  = sum of the NISP column over rows with that (normalised) element name
                   or, with "(count rows)", the number of such rows
  NISP(region)   = sum of NISP(element) for every element assigned to the region (section 3)
  mapped         = sum of NISP(region) over all regions
  all            = sum of NISP(element) over all elements, assigned or not
  share(region)  = 100 × NISP(region) / D,   where D = mapped (default) or all (user's choice)
```

Code: `compute()` in `src/region-mapper.html`.

**To check:**

- [ ] Is a raw NISP share the right quantity for what the tool claims to show (body-part
      representation, processing, transport)? NISP is affected by fragmentation, identifiability,
      recovery (sieve mesh size matters a lot for fish) and the number of each element in one skeleton.
- [ ] Fish have very different element counts per individual: about 40 vertebrae against one parasphenoid
      or one pair of dentaries. Raw NISP shares will always be dominated by vertebrae. Is a normalised
      measure needed? Options: MNE, MAU / %MAU (divide by the expected count per individual), or ratios such
      as cranial:vertebral. If so, define the formula and where the expected counts per region and per taxon come from.
- [ ] Paired elements (left/right): should side be recorded and used (MNE, MNI)?
- [ ] Denominator: "share of mapped NISP" leaves out unidentified and unmapped specimens; "share of all"
      includes them. Which should be the default, and how should it be reported in figure captions?
- [ ] Should anything about uncertainty be shown, e.g. counts beside percentages (the table already does)
      or a minimum sample size below which no figure is drawn?

## 2. Input interpretation

**As built:**

- Element names are normalised: leading/trailing spaces removed, lower-cased, inner whitespace collapsed.
  Punctuation is kept, so `vertebra, caudal` ≠ `caudal vertebra`.
- Rows with an empty element are **skipped entirely**. They count neither in "mapped" nor in "all".
- NISP is read with `parseFloat` after replacing the **first** comma with a dot. Consequences:
  `12` → 12; `1,5` → 1.5; `12abc` → 12 (silently); `1 234` → 1; **`1,234` → 1.234 (a thousands separator is misread)**;
  empty or text → 0; negative numbers are accepted.
- The filter is an exact, case-sensitive string match on one column.
- "(count rows)" counts each row as 1, for one-row-per-specimen data.

**To check:**

- [ ] Should rows with an empty element count towards "all" (as unidentified)?
- [ ] Should non-integer, negative or unparseable NISP values be rejected with a visible error instead
      of being read leniently? (Recommendation: yes. Show a list of rejected rows.)
- [ ] Is one-row-per-specimen with "(count rows)" equivalent to NISP in the users' recording systems?
      Refits, conjoined fragments and specimens with count > 1 per row all matter here.

## 3. Assigning elements to regions

**As built:**

- Each region has a list of name patterns. A pattern matches the whole normalised name; `*` matches any
  text (including none). No other wildcard: `?` is literal.
- Each element goes to the **first** region in list order with a matching pattern. It is never counted
  twice, but list order decides overlaps, and there is no warning when patterns overlap.
- Unmatched elements are listed as "Not mapped" and are excluded from "mapped".

**To check:**

- [ ] First-match-wins is acceptable, or should overlaps be an error?
- [ ] The built-in fish regions and their element lists (next section) are anatomically correct.

## 4. The built-in perch template

**As built:** 9 regions. These were chosen by a non-specialist and must be reviewed bone by bone.

| Region | Elements listed |
|---|---|
| Neurocranium | neurocranium, cranium, parasphenoid, vomer, basioccipital, exoccipital, supraoccipital, frontal, parietal, pterotic, sphenotic, prootic, epiotic, otolith, lacrimal, infraorbital*, nasal |
| Jaws & suspensorium | premaxilla, maxilla, supramaxilla, dentary, articular, anguloarticular, retroarticular, quadrate, palatine, ectopterygoid, entopterygoid, metapterygoid, hyomandibular, symplectic |
| Opercular series | opercle/operculum, preopercle/preoperculum, subopercle/suboperculum, interopercle/interoperculum |
| Hyoid & gill arches | ceratohyal, epihyal, hypohyal, basihyal, urohyal, branchiostegal*, pharyngeal*, ceratobranchial, epibranchial, basibranchial, hypobranchial, gill arch |
| Pectoral girdle | cleithrum, supracleithrum, posttemporal, postcleithrum, scapula, coracoid, pectoral radial |
| Pelvic girdle | basipterygium, pelvic bone |
| Abdominal vertebrae & ribs | first vertebra, atlas, abdominal vertebra, precaudal vertebra, rib, pleural rib, epipleural |
| Caudal vertebrae | caudal vertebra, penultimate vertebra, ultimate vertebra, urostyle, hypural, epural, parhypural |
| Fins | pterygiophore, fin ray, fin spine, dorsal spine, anal spine, lepidotrichia, spine |

**To check:**

- [ ] Region boundaries follow an accepted scheme for fish body-part analysis (e.g. head vs. trunk vs. tail,
      or the cranial groupings used in processing studies), and the scheme is cited.
- [ ] Borderline placements: otoliths (cranium?), lacrimal/infraorbitals, hyomandibular, posttemporal
      (cranial or girdle?), urohyal, ribs and epipleurals, urostyle in perciforms, "spine" (too generic?).
- [ ] Element names match the users' recording protocols and the terms used in the literature. Add the
      synonyms and the Swedish names that will appear in real databases.
- [ ] The **drawing** is an original schematic with perch-like proportions: 21 abdominal + 20 caudal vertebrae,
      a spiny and a soft dorsal fin, and a forked caudal fin. Verify the vertebral counts and fin formulae for
      *Perca fluviatilis* (and any other Percidae the paper covers), or replace it with a licensed osteological
      drawing. It is a figure in a publication, so it has to be right.
- [ ] Region outlines on the drawing cover the right bones (e.g. the pectoral girdle outline also covers part
      of the opercle area in the schematic).

## 5. Visual encoding

**As built:**

- Fill colour is a linear interpolation from light `#efe7f6` (0) to dark `#4b1d6e`, scaled to the
  **largest share in the current view**, not to 0–100%. The legend shows 0% to that maximum.
- Regions with zero NISP are not filled and get a dashed outline.
- Labels: percentages are rounded to whole numbers at ≥10% and to one decimal below 10%. Table NISP shows
  integers, or one decimal if non-integer.

**To check:**

- [ ] A relative scale makes two figures look alike even when their shares differ (a region at 29% in one assemblage
      and 60% in another are both "darkest"). Should the default be a fixed 0–100% scale, or a scale the user fixes
      across a set of figures?
- [ ] Is a sequential single-hue ramp appropriate? Check legibility in greyscale print and for colour-blind readers.
- [ ] Rounding rules for publication.

## 6. Hand-checkable example (regression test)

`samples/validation_example.csv` is small enough to compute by hand. With the built-in perch template,
filter `taxon = perch`, NISP column `nisp`:

| Row | Treatment |
|---|---|
| `dentary,10` and ` Dentary ,2` | normalised to the same element, so dentary = 12 |
| `premaxilla,5` | Jaws |
| `opercle,5` | Opercular series |
| `abdominal vertebra,20`, `caudal vertebra,30` | their regions |
| `scale,10` | not mapped |
| empty element, `7` | skipped (counts nowhere) |
| `cleithrum`, empty NISP | NISP 0 |
| `pike,dentary,99` | filtered out |

Expected: mapped = 72, all = 82.

| Region | NISP | % of mapped | % of all |
|---|---|---|---|
| Jaws & suspensorium | 17 | 23.61 | 20.73 |
| Opercular series | 5 | 6.94 | 6.10 |
| Abdominal vertebrae & ribs | 20 | 27.78 | 24.39 |
| Caudal vertebrae | 30 | 41.67 | 36.59 |
| Pectoral girdle | 0 | 0 | 0 |
| everything else | 0 | 0 | 0 |

`tests/smoke_test.py` checks the "% of mapped" column. **To check:**

- [ ] The reviewer agrees these are the *right* answers, not just what the code does. If the treatment of the
      blank-element row or the blank NISP should change (section 2), update this table and the test together.
- [ ] The end-to-end check against peer-reviewed published assemblages is a separate step, done after technical
      verification: see `docs/reference-data-verification.md`.

## 7. Literature to anchor the method (starting points, verify each reference)

- Lyman, R.L. (2008) *Quantitative Paleozoology*. Cambridge University Press. (NISP, MNE, MAU and their problems)
- Grayson, D.K. (1984) *Quantitative Zooarchaeology*. Academic Press.
- Binford, L.R. (1978) *Nunamiut Ethnoarchaeology*. Academic Press. (origin of MAU)
- Wheeler, A. & Jones, A.K.G. (1989) *Fishes*. Cambridge Manuals in Archaeology. (fish anatomy and quantification)
- Orton, D.C. (2010) A new tool for zooarchaeological analysis: ArcGIS skeletal templates for some common
  mammalian species. *Internet Archaeology* 28. doi:10.11141/ia.28.4 (closest prior tool; must be cited)
- Yvinec, J.-H. et al. (2007): skeletal templates for archaeozoology, cited by Orton (2010). Check the exact reference.
- Fish body-part representation and processing studies (cranial vs. postcranial ratios, e.g. for dried fish
  trade): the reviewer should pick the standard references for the region and period.

## 8. Things the paper must state

- [ ] Exactly which formula produced each figure (raw %NISP vs. normalised), and the denominator.
- [ ] The template used (file name, version or DOI), since region definitions change the numbers.
- [ ] Recovery method and identification protocol of the input data.
- [ ] That colour scales are relative or fixed, and over what.

---

## Sign-off

Record each sign-off in `docs/approvals.md` too (name, role, affiliation, commit reviewed, evidence).
That log is the source of truth; this table is a summary.

| Section | Checked by (name + title, both required) | Date | Commit reviewed | Outcome / changes required |
|---|---|---|---|---|
| 1 Measure | | | | |
| 2 Input | | | | |
| 3 Assignment | | | | |
| 4 Perch template & drawing | | | | |
| 5 Visual encoding | | | | |
| 6 Example values | | | | |
| 7 Literature | | | | |
| 8 Reporting | | | | |
