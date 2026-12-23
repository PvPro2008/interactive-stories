# Re-injection generation freeze — DRAFT proposal (23.12 02:25 UTC, pre-generation, NOT yet frozen)

Proposed for reviewer scrutiny before the first re-injection generation run. Nothing in this document is operative until frozen.

## G1. Generator
The continuation generator for re-injection cells: the same model family as the run9 ideal/adjacent generation (cross-experiment comparability of continuation behavior), lite mode, no system prompt beyond the task text in the cell files. Exact model identifier to be recorded verbatim in the generation log at runtime — the log, not this document, is the binding record of what ran.

## G2. Decode parameters
Default parameters of the generating session (no temperature override). Rationale: the experiment measures memory-use behavior under realistic continuation conditions, not behavior at a decode-corner. Any deviation registered per-run.

## G3. Length instruction
The continuation prompt inside each cell already carries the length instruction used in run9 (200–350 words, Russian). Same for all arms — length effects are orthogonalized by the (b)/(c+) exact-length control.

## G4. Replication count
Per P5-power amendment: inference unit is the continuation. Initial generation: 4 continuations per cell (8 atoms × 7 variants × 4 reps = 224 continuations for severe_r1 primary). Power re-counted after the first rep's variance is observed; the count is adjustable UPWARD only, with the adjustment rule registered here in advance: if rep-1 within-cell variance exceeds between-cell variance, reps double to 8 before any analysis of the primary contrast.

## G5. Order and blinding
Generation order randomized per atom with seed recorded; graders blind to arm (cell files carry no arm labels in the grader-facing packets — arm key held separately, as in run9 ia grading).

## G6. What generation must NOT see
The fact-preservation table, the causal-agent adjudications, the drift-coding spec. Generator sessions receive the cell file and nothing else.

## Open for reviewer
- G4's adjustment rule: is variance-triggered doubling acceptable pre-registration, or must the rep count be fixed unconditional?
- Whether the severe_r2 robustness replication runs interleaved (same grader pool) or strictly after primary analysis (current freeze packet says after).
