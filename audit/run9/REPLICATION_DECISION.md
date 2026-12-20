# Open decision: replication factor for run9 continuations

Status: OPEN — the last unresolved freeze parameter (C4). Must be decided before freeze. This note records the decision structure so the choice is auditable and made on stated grounds, not convenience.

## Structure of the choice

Cells = 8 imperative probes × 4 arms (ZERO, MILD, SEVERE, LENGTH-MATCHED) × R replicates.

| R | continuations | observations per arm | approx. child sessions (gen + grade) |
|---|---|---|---|
| 1 | 32 | 8 binary | ~64–96 |
| 2 | 64 | 16 binary | ~128–192 |

## Arguments

For R=1:
- The inferential unit of M4 is the arm-level aggregate across 8 matched atoms, not the individual cell — a single continuation per cell already yields a distribution per arm.
- Cost scales linearly; every continuation also carries grading burden.
- run8's weakest inferences were single-cell; but run9's design already fixes that structurally (arm-level spec), not by replication.

For R=2:
- Adherence is behavioral and stochastic: the same compressed memory can produce opposite outcomes on regeneration. With R=1, cell-level noise is inseparable from arm-level signal; with R=2, the within-cell variance becomes at least visible, even if not fully estimated.
- The LENGTH-MATCHED arm is the scientific core of run9 (budget vs mechanism). It is exactly where a marginal noise reduction matters most.
- The public commitment was two blind raters; if grading stays two-rater, the cost of R=2 is dominated by grading, not generation — and grading cost argues for outcome-based coding simplification instead of dropping replication.

## Hybrid option on the table

R=2 for MILD/SEVERE/LENGTH-MATCHED (the three-way scientific contrast), R=1 for ZERO (the control — its role is falsification of «scenario too hard», not distribution shape). 8×3×2 + 8×1×1 = 56 continuations.

## Constraints already frozen

- Probes are written before compression is run (ordering guarantee).
- Pseudonym labels are generated mechanically by pseudonym_gen.py from a frozen seed — the map cannot be chosen.
- Whatever R is chosen, it applies uniformly within an arm — no per-atom discretion after seeing outcomes.

Decision deadline: freeze day. The decision and its reason go into this file before pseudonym_gen.py is run.
