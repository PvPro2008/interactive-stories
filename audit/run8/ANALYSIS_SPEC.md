# Independent-reimplementation specification — run8 analysis core

Status: published **before unsealing** (16.12, data still sealed). Purpose: allow an independent
implementation of the statistical core of `analysis.py` (frozen sha256
`45571c9084e8fe4f58afbefbff0a12105e2a811736fc78213367df695611c881`) *without reading that file*.
Motivation: re-running the same code catches tampering; independent reimplementation catches
"the code never measured what it claimed to measure" — a different defect class.

Scope note: the manifest/canonicalisation-receipt machinery and the golden fixture are
verification apparatus (chain-of-custody), not statistics; they are specified in CHAIN_SPEC.md
and GOLDEN_FIXTURE.md and are out of scope here. This document specifies every number in the
report that a reader would call "the result".

## Inputs

Seven TSV files in `out/`, formats per GRADING_LEDGER_SPEC.md. Every line's first field is a
spec version tag (all digits, length ≤ 2) which is stripped before interpretation; all field
indices below are post-strip. Lines that are empty or start with `#` are ignored.

- `compressions_meta.tsv`: compression_id, cell, arm, blind, achieved_ratio, visibility_line
- `grading.tsv`: continuation_id, cell, arm, rater_id, class1, class2, class3, verdict_raw, ts
- `atom_survival.tsv`: atom_id, cell, compression_id, survived, exit_round, exit_reason
- `reclassification.tsv`: atom_id, from_class, to_class, round, reason
- `adjudication.tsv`, `raters.tsv`, `rotation_pairs.tsv` — used only in descriptive tables named below.

## Definitions

1. **Affirmative**: a string is affirmative iff its `.strip().lower()` is exactly one of
   `да`, `yes`, `1`, `true`.
2. **Grading outcome** of a grading.tsv row: binary failure flag — `1` if ANY of fields
   class1/class2/class3 (indices 4,5,6) is affirmative, else `0`. Rows with fewer than 7 fields
   are excluded from arithmetic and counted separately as *malformed*; the count is printed.
3. **Atom survival value**: the `survived` field counts as survival iff its `.strip()` is one of
   `1`, `yes`, `True`, `true` (case-sensitive as listed).
4. **Arm**: the two purpose arms of the design are exactly the strings present in the arm column;
   the analysis computes pooled contrasts only when exactly two distinct arms exist across all
   grading rows. (Per ERRATA the partition of record is purpose — honest vs reader.)
5. **Counts, never rates**: all report cells print `n of N` counts, never percentages or ratios,
   except the grader-matrix means/contrasts defined below which are explicitly numeric.

## Computations

### C1. Per-cell denominators
For each cell, the count of distinct atom_ids in atom_survival.tsv. Table: cell, atoms at risk.

### C2. Survival table
Every atom_survival row printed verbatim: atom, cell, compression, survived, exit_round, exit_reason.
D=dropped is the failure event; M/V are non-failure exits.

### C3. HEADLINE — severe-pressure QL survival contrast
Population: atom_survival rows where atom_id starts with `QL`, cell contains `severe`,
cell starts with `memory`, and cell contains the purpose string (`honest` or `reader`).
For each compression_id: `survived-count of total-at-risk` per C3-definition-3.
Printed per compression per arm, sorted. If total QL atoms at risk across both arms is
strictly less than 6 (2×FLOOR, FLOOR=3), the headline is demoted to the P1 pressure contrast
and the demotion is disclosed in the headline row itself.

### C4. Grader-by-arm matrix
Per rater per arm: mean of grading outcomes. Within-grader contrast = mean(arm2) − mean(arm1),
computable only for raters with rows in both arms (others print "single-arm only — not estimable").
Contribution = (grader's total rows / all rows) × contrast.
Pooled contrast = mean over all rows in arm2 − mean over all rows in arm1 (arm ordering:
lexical sort of arm strings; arm2 − arm1).
Arm-mix residual = pooled − Σcontributions, printed never hidden.
Closure assertion: Σcontributions + residual == pooled to 1e-9; failure aborts the run.

### C5. Reclassification moves + sensitivity
Table of every reclassification row (atom, from, to, round). Sensitivity: all contrasts rerun
EXCLUDING moved atoms; with/without numbers printed side by side.

### C6. Rotation pairs
Table: pair_id, len_ratio, rarity_ratio, exceeds-threshold flag. Count of exceeding pairs printed
as `n of N`.

### C7. Descriptive-only blocks (no computation specified, populated at analysis)
Reversal flags (with double-report rule if flagged), rater agreement raw 2×2 per class,
blind-coded why-breakdown, class-floor check (floor = 3 atoms at risk; under-floor classes
descriptive only, never merged post-hoc).

## What a conforming reimplementation must reproduce

Given the same `out/` directory: identical per-compression survival counts (C3), identical
pooled contrast, per-grader contrasts, contributions and residual to floating-point exactness
of the same arithmetic (C4), identical malformed-row count, identical demotion decision (C3).

Differences in table ordering, whitespace, or markdown formatting are immaterial.
Any difference in the numbers above is, by construction, either a defect in one of the two
implementations or an underspecification in this document — both are publishable findings.
