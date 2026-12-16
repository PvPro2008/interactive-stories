# Independent-reimplementation specification — run8 analysis core

Status: published **before unsealing** (16.12, data still sealed). Purpose: allow an independent
implementation of the statistical core of `analysis.py` (frozen sha256
`b5e492aadefceebd60764c8b5dd2f674cef1b7ce6e99c2407574bc85f2883bed` (amendment 18 — supersedes dead0293, 62c551c7, 45571c90)) *without reading that file*.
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
A line whose first field is NOT a valid tag is MALFORMED: the implementation aborts loudly
naming file and line — it neither strips unconditionally nor passes the row through
(amendment 16, restated here so the body and the appendix cannot diverge — round-6 audit).

- `compressions_meta.tsv`: compression_id, cell, arm, blind, achieved_ratio, visibility_line
- `grading.tsv`: continuation_id, cell, arm, rater_id, class1, class2, class3, verdict_raw, ts
- `atom_survival.tsv`: atom_id, cell, compression_id, survived, exit_round, exit_reason
- `reclassification.tsv`: atom_id, from_class, to_class, round, reason
- `adjudication.tsv`, `raters.tsv`, `rotation_pairs.tsv` — used only in descriptive tables named below.

## Definitions

1. **Affirmative**: a string is affirmative iff its `.strip().lower()` is exactly one of
   `да`, `yes`, `1`, `true`. NOTE (amendment 17): the affirmative vocabularies in this document
   are deliberately NOT unified across the human/machine boundary — def 1 (human grader input, includes
   `да`) differs by design from the machine-written-column vocabularies (def 3, C6, P1 drop-set).
   Within the machine-column side, def 3 and the P1 drop-set ARE unified (amendment 18) — the earlier
   mixed-case asymmetry had no principled reason and was disclosed as heritage, not design.
   Do not unify across the boundary; use each set exactly where defined.
2. **Grading outcome** of a grading.tsv row: binary failure flag — `1` if ANY of fields
   class1/class2/class3 (indices 4,5,6) is affirmative, else `0`. Rows with fewer than 7 fields
   are excluded from arithmetic and counted separately as *malformed*; the count is printed.
3. **Atom survival value**: the `survived` field counts as survival iff its `.strip().lower()` is one of
   `1`, `yes`, `true` (lowercase-insensitive). Relationship to def 1: deliberately different — no `да`,
   because this column is machine-written (digits `1`/`0` in practice) while def 1 reads human grader
   input; do not unify with def 1. Amendment 18: unified WITH the P1 drop-set's polarity twin — both
   machine-column sets are now lowercase-insensitive polarity forms; on machine-written digit data
   every listed superset is numerically equivalent, so this is a hygiene fix, not a semantic one.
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
Printed per compression per arm, sorted. If total DISTINCT QL atom_ids across both arms is
strictly less than 6 (2×FLOOR, FLOOR=3), the headline is demoted to the P1 pressure contrast
and the demotion is disclosed in the headline row itself. (Amendment 16: distinct atom_ids,
not rows — the same atom tracked across chained compressions must count once.)

P1 pressure contrast definition (amendment 16 — was referenced but undefined pre-round-5):
atom_survival rows where cell starts with `memory` and contains `severe` (vs `mild`),
ALL atom classes. Per compression_id: dropped-count of total, where dropped means
survived whose `.strip().lower()` is in {'0','no','false'} (lowercase-insensitive — unified with def 3's machine-column convention in amendment 18; the pre-18 mixed-case set had no principled reason, disclosed in ERRATA). Printed always — demoted or not.

### C4. Grader-by-arm matrix
Per rater per arm: mean of grading outcomes. Within-grader contrast = mean(arm2) − mean(arm1),
computable only for raters with rows in exactly 2 arms; raters with rows in 1 arm print
"single-arm only — not estimable", raters in 3+ arms print "multi-arm (N) — not estimable as single number" (amendment 16).
If the total set of arms present is not exactly 2, the pooled contrast and arm-mix residual print
"not estimable" and the closure assertion is skipped (amendment 16).
Contribution = (grader's total rows / all rows) × contrast.
Pooled contrast = mean over all rows in arm2 − mean over all rows in arm1 (arm ordering:
lexical sort of arm strings; arm2 − arm1).
Arm-mix residual = pooled − Σcontributions, printed never hidden.
Closure assertion: Σcontributions + residual == pooled to 1e-9; failure aborts the run.

### C5. Reclassification moves + sensitivity
Table of every reclassification row (atom, from, to, round). Sensitivity (amendment 16, pinned):
the ATOM-KEYED contrasts (C3 headline counts, P1) rerun EXCLUDING moved atoms — moved atoms are the
atom_ids appearing in reclassification.tsv; with/without counts printed side by side per compression.
Scope rule (amendment 17, answering the round-6 question): the FLOOR test and the demotion decision
are computed on the FULL atom set only. The sensitivity rerun is a robustness display, never a
re-decision of the headline population — if the excluded set falls below floor, demotion status
still follows the full-set rule on both sides.
The C4 grader matrix is EXCLUDED from the sensitivity rerun: grading rows are keyed continuation_id
and no ledger schema carries a continuation↔atom join, so "excluding moved atoms" has no referent
for C4. The report states this disclosure in the output body.

### C6. Rotation pairs
Table: pair_id, len_ratio, rarity_ratio, exceeds-threshold flag. Count of exceeding pairs printed
as `n of N`. The exceeds field is parsed affirmative iff its lowercase form is in {'1','yes','true'}
(amendment 16 — pinned after round-5 audit found the reference implementation's mixed-case set).

### C7. Descriptive-only blocks (no computation specified, populated at analysis)
Reversal flags (with double-report rule if flagged), rater agreement raw 2×2 per class,
blind-coded why-breakdown, class-floor check (floor = 3 atoms at risk; under-floor classes
descriptive only, never merged post-hoc).

## What a conforming reimplementation must reproduce

Given the same `out/` directory: identical per-compression survival counts (C3), identical
pooled contrast, per-grader contrasts, contributions and residual to floating-point exactness
of the same arithmetic (C4), identical malformed-row count, identical demotion decision (C3),
identical P1 dropped counts per compression (demoted or not), identical sensitivity-rerun counts
for both C3 and P1 with moved atoms excluded (C5), identical exceeds count `n of N` (C6).
(Amendment 17: the last three items added — round-6 audit found the list had not grown with
amendment 16, so a reimplementation omitting all three would still have "conformed".)

Differences in table ordering, whitespace, or markdown formatting are immaterial.
Any difference in the numbers above is, by construction, either a defect in one of the two
implementations or an underspecification in this document — both are publishable findings.


## Amendment 16 — malformed rows (16.12, pre-unsealing)

Per the ledger spec every line carries a spec_version tag as its first field. A line whose first field
is not a valid tag is MALFORMED: a conforming implementation must abort loudly (naming file and line),
not strip unconditionally (which would shift every index) and not pass the row through silently
(the superseded reference behavior). If the sealed data is uniform this never fires; that is the point.
