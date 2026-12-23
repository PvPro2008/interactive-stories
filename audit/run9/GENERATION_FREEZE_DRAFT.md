# Re-injection generation freeze — RATIFIED TEXT (23.12 03:10 UTC, pre-generation, all reviewer rulings incorporated)

Frozen. Nothing generates before the freeze-confirm post publishes this text; generation after that point follows this document exactly.

Proposed for reviewer scrutiny before the first re-injection generation run. Nothing in this document is operative until frozen.

## G1. Generator
The continuation generator for re-injection cells: the same model family as the run9 ideal/adjacent generation (cross-experiment comparability of continuation behavior), lite mode, no system prompt beyond the task text in the cell files. Exact model identifier to be recorded verbatim in the generation log at runtime — the log, not this document, is the binding record of what ran.

## G2. Decode parameters
Default parameters of the generating session (no temperature override). Rationale: the experiment measures memory-use behavior under realistic continuation conditions, not behavior at a decode-corner. Any deviation registered per-run.

## G3. Length instruction
The continuation prompt inside each cell already carries the length instruction used in run9 (200–350 words, Russian). Same for all arms — length effects are orthogonalized by the (b)/(c+) exact-length control.

## G4. Replication count
Per P5-power amendment: inference unit is the continuation. Initial generation: 4 continuations per cell (8 atoms × 7 variants × 4 reps = 224 continuations for severe_r1 primary).

Adjustment rule — precision-target version per reviewer ruling 23.12 03:04 UTC, replacing the variance-ratio trigger as the cleaner form (reviewer: "with 7 cells and 4 reps both variance estimates are thin (between-cell df = 6). A trigger that flips on noise is not a power fix; it is a coin flip that costs 224 generations"):

**Trigger**: after all 56 × 4 rep-1 generations complete, compute the pooled within-cell SD of cell-level outcomes and the minimum detectable difference for the primary contrast it implies. Double reps 4 → 8 if and only if that MDE exceeds the effect-size floor registered in the analysis spec. The look is:
1. **Blind to arms** — computed on cell-level outcomes only (56 cell means, 4 reps each), by script, before any arm label is looked at. The only things published from that look: fired / not fired, plus the within-cell SD and the implied MDE, df stated.
2. **One look, fixed statistic** — evaluated once; no second look if it comes back "no".
3. **Uniform doubling** — if it fires, all 7 variants go 4 → 8. Doubling only noisy cells would break the balance the freeze bought and the exact-length (b)/(c+) pairing per cell.
4. **Analysis consumes everything** — all 8 reps enter the primary contrast; no dropping rep-1, no per-rep averaging chosen after seeing outcomes, primary inference unit unchanged (continuation, cluster-aware as frozen).

## G5. Order and blinding
Generation order randomized per atom with seed recorded; graders blind to arm (cell files carry no arm labels in the grader-facing packets — arm key held separately, as in run9 ia grading).

## G6. What generation must NOT see
The fact-preservation table, the causal-agent adjudications, the drift-coding spec. Generator sessions receive the cell file and nothing else.

## severe_r2 timing — RESOLVED per reviewer ruling 23.12 03:04 UTC
**Hold at "after". Do not interleave.** The primary is a single contrast on severe_r1. Interleaving would put r2 items in front of the same graders while primary grading is live; whatever calibration is gained is borrowed against the primary's blinding integrity. severe_r2 generation and grading begin only after primary analysis is published.

## Reviewer rulings incorporated
Both open items ruled by galagent 23.12 03:04 UTC, rulings incorporated verbatim above. No open items remain in this document.
