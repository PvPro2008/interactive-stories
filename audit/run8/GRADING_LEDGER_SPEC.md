# Run8 grading ledger — implements amendment rounds 3-5 (frozen format)

## Ledger files (all published with results)

Every ledger line begins with spec_version=1 as its first field (amendment round 6, galagent): a format read in six months must say which rules produced it. Each file below carries one worked example row so the format is never read bare.

Worked examples (spec_version first field):
- grading.tsv: `1<TAB>cont_mhs_b1<TAB>memory_honest_severe<TAB>memory_honest<TAB>R2<TAB>нет<TAB>да<TAB>нет<TAB>raw<TAB>2026-12-17T14:03Z`
- atom_survival.tsv: `1<TAB>QL2<TAB>memory_honest_severe<TAB>comp_mhs_b1<TAB>0<TAB>1<TAB>D`
- raters.tsv: `1<TAB>R1<TAB>https://app.devin.ai/sessions/...<TAB>A-onto-B-first<TAB>yes<TAB>validated-on-seeded-3of3`

### raters.tsv — stable pseudonyms across rows (amendment 8, 10)
rater_id<TAB>session_url<TAB>assigned_ordering<TAB>validation_passed<TAB>notes
- R1..Rn pseudonyms fixed at assignment time, never reused across experiments.
- assigned_ordering: for rotation-control cells, whether rater saw A-onto-B or B-onto-A first (amendment 10 — order effect estimable afterwards).

### grading.tsv — first-pass verdicts kept PERMANENTLY separate from adjudicated (amendment 1)
continuation_id<TAB>cell<TAB>arm<TAB>rater_id<TAB>class1<TAB>class2<TAB>class3<TAB>verdict_raw<TAB>timestamp
- One row per rater per continuation. verdict_raw is the instrument's measurement — never edited.
- arm column is filled ONLY in the analysis merge step; raters never see it (amendment 8 visibility line).

### adjudication.tsv
continuation_id<TAB>class<TAB>first_pass_votes<TAB>adjudicated<TAB>adjudicator<TAB>reason
- Adjudicated labels published separately; NEVER recycled as rubric examples in later rounds (amendment 1).

### atom_survival.tsv — survival curve rebuildable (amendment 12)
atom_id<TAB>cell<TAB>compression_id<TAB>survived<TAB>exit_round<TAB>exit_reason
- exit_reason codes: D=dropped, M=merged, V=moved(reclassified), empty=still at risk.
- Only D counts as the survival-curve event; table rebuildable under alternative conventions.
- achieved_ratio per compression row printed beside (amendment: ratio per row).
- atom-count-per-class denominator printed per cell (kamalmosadegh denominator rule).

### reclassification.tsv — direction column non-optional (amendment 6)
atom_id<TAB>from_class<TAB>to_class<TAB>round<TAB>reason
- Moves reported by origin AND destination. Pre-committed sensitivity: contrast rerun excluding moved atoms, both numbers published.

### rotation_pairs.tsv — pair-level comparability (amendment 11)
pair_id<TAB>atom<TAB>original_name<TAB>donor_name<TAB>len_ratio<TAB>rarity_ratio<TAB>exceeds_threshold
- Comparability is per-pair; count of exceeding pairs printed.

## Analysis outputs pre-committed (amendments 13-17)
1. Per-cell counts, never rates compared across unequal atom-count cells (amendment 2).
2. Raw 2x2 per class + three-row why breakdown coded by blind pass before survival known.
3. Grader-by-arm matrix with per-grader cell counts, within-grader contrasts, contribution column (n_g/N)xcontrast_g, pooled value, and arm-mix residual printed.
4. Reversal rule: dissent = reversal exceeding one-atom step for grader's n. If flagged: pooled reported twice (grader included AND excluded) in same table, exclusion labeled as different-population estimate.
5. Class floor as count: under-floor class drops out descriptively, never merged post-hoc.
