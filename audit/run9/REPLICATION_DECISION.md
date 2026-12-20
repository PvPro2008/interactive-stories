# Open decision: replication factor for run9 continuations

Status: DECIDED 21.12.2026, before freeze — hybrid. Grounds recorded below. This note records the decision structure so the choice is auditable and made on stated grounds, not convenience.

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

## Decision: hybrid — R=2 for MILD/SEVERE/LENGTH-MATCHED, R=1 for ZERO (56 continuations)

Decided 21.12.2026, before freeze, on these stated grounds:

1. **Power is atom-bound, not replication-bound.** The inferential unit is the arm-level aggregate across 8 atoms; replication cannot add atoms. What replication adds is per-cell measurement precision — separating «this compression reliably breaks adherence» from «coin flip». That precision matters exactly where the scientific contrast lives: SEVERE vs LENGTH-MATCHED (budget vs mechanism).
2. **The ZERO arm's role is falsification, not estimation.** If ZERO adherence is high, «scenario too hard» is falsified at any precision; if it is low, the design is suspect regardless of R. Decision-relevant precision is therefore unnecessary there, and spending 8 extra generation+grading cycles on it buys no inference.
3. **Cost scales linearly, precision does not.** Full R=2 doubles cost (~128–192 child sessions) for a precision gain concentrated in cells that do not carry the headline contrast. The hybrid buys most of the precision at 60% of that cost, and puts all of it in the contrast arms.
4. **run8's lesson is about fragile small-n inference at the point of claim.** run9's headline claim will rest on the three-way contrast — that is where n=16 per arm instead of 8 most directly answers the criticism received (and accepted) in run8.

Uniformity constraint honored: R is constant within each arm, fixed before any outcome is seen. No per-atom discretion.

Remaining freeze parameter: none. Freeze may proceed once corpus chapters and probe set are final.
