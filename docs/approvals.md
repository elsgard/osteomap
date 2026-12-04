# Approvals log

A record of **who approved what, and for which version**. Scientific content, the technical
verification of the code, the end-to-end check against peer-reviewed data, and the text that explains the tool all need a named approver before release.
No particular degree or role is required, but **every approver must state their own name and title**.
Both fields are mandatory, and the evidence must show the approver giving them (e.g. in their own email or
signature). An approval without both is not valid and is not recorded. Record the title exactly as stated,
so readers can judge for themselves. Only add entries here when
the person has actually approved. Never fill them in on anyone's behalf.

Rules:

- **Name and Title are required in every row** and must come from the approver themselves.
- One row per approval. Never edit or delete old rows; if something is withdrawn or superseded, add a new row saying so.
- **Version** is the git commit hash (short form) the approver reviewed. Approval covers that version only.
  If the approved content changes afterwards, it needs a new approval.
- **Scope** names exactly what was approved, e.g. "scientific-validation.md §1–3", "perch template regions + drawing",
  "UI text", "README", "paper methods section", "test vectors §6".
- **Evidence**: where the approval was given (email of 2027-01-12, signed PDF, PR review link, meeting notes).

## Scientific content

Covers formulas and algorithms, element-to-region assignments, templates and drawings, test vectors, and
methodological claims.

| Date | Approver (name) | Title | Affiliation (if any) | Scope | Version | Evidence | Notes |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Technical verification

Covers the implementation matching the approved formulas (`docs/technical-verification.md`). The reviewer
must not be the code's author.

| Date | Verifier (name) | Title | Scope (sections A–G) | Version | Evidence | Issues found / follow-up |
|---|---|---|---|---|---|---|
| | | | | | | |

## Reference data verification

The end-to-end check of the finished tool against results published in peer-reviewed sources
(`docs/reference-data-verification.md`).

| Date | Run by (name) | Title | Datasets (folder under samples/reference/) + DOI | Source permission recorded? | Version | Result | Evidence |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Text

Covers user-facing text in the tool (labels, help, warnings, captions), the README, documentation, the
paper's description of the tool, and any announcement.

| Date | Approver (name) | Title | Scope | Version | Evidence | Notes |
|---|---|---|---|---|---|---|
| | | | | | | |
