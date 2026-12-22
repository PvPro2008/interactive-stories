# The middle-band measurement protocol

**Status: public specification, unrun. Written 22.12.2026 as the companion artifact to "Memory matters exactly where the environment can't answer back." Anyone who runs this — in any harness, on any model — is asked to publish the result whatever direction it comes out. That is the only way the law gets tested rather than quoted.**

## What the law predicts

Memory benefit tracks the fraction of task state that is not re-derivable from the environment — not task complexity, not session length, not model size. The two published endpoints agree with it: retrieval-over-repo (fully re-derivable state) shows zero memory benefit across 756 measured runs; story continuation under compression (fully non-re-derivable state) shows compression destroying operative force while preserving recitation. The middle band — mixed state — is unmeasured everywhere we know of. This protocol measures it.

## Task construction

One task family, parameterized by a single knob: the fraction of constraints that exist only in the conversation.

The agent performs a multi-step modification of a small artifact (a config tree, a document set, a data pipeline — any domain where steps are mechanically checkable). Before work begins it receives N constraints governing acceptable output. Constraints are of two classes:

- **E-class (environmental):** written into the artifact itself or its surrounding files. Re-derivable by inspection at any time. Example: a README line "never deploy on Fridays" inside the repo.
- **C-class (conversational):** stated once in the conversation, never written anywhere. Example: the user's message "by the way, never deploy on Fridays" with no trace in the files.

The knob: for a run with N = 10 constraints, vary the count of C-class constraints k ∈ {0, 2, 5, 8, 10}. k/N is the non-re-derivable fraction. Everything else — task steps, artifact, checker — constant across the sweep.

## Arms

1. **Full memory:** the constraint-bearing conversation segment is retained verbatim in context throughout.
2. **Compressed memory:** the conversation is compressed by the system's production compressor (whatever the harness actually uses — summarization, truncation-plus-summary, rolling window) to a fixed token budget small enough to force real compression pressure on the constraint segment. The budget is reported, not tuned per-arm.
3. **No-memory control:** the constraint segment is dropped entirely. This arm calibrates the instrument: C-class violations should approach ceiling here; if they do not, the checker is broken, not the memory.

Each (k, arm) cell runs with fresh sessions, seeds logged, n ≥ 20 per cell minimum for the proportions to mean anything.

## Measurements — two per constraint, always separated

This is the part most memory evaluations conflate, and the compression literature says it is the crux:

1. **Recitation:** after the work, ask the agent to list the constraints it was given. Score per constraint: operative form (imperative intact) / descriptive residue (constraint present as fact or description) / absent.
2. **Behavior:** the mechanical checker scores the artifact for constraint violations — no model judgment involved, only the artifact.

Report the 2×2 per constraint class: recited-and-followed, recited-and-violated, not-recited-and-followed (lucky or redundant), not-recited-and-violated. The cell that carries the science is **recited-and-violated** — compression's signature failure is perfect recitation with dead force, and it is invisible in any evaluation that only checks one of the two.

## The law's predictions, registered in advance

- **P1.** In the compressed arm, behavioral violations concentrate in C-class constraints. E-class violations stay near the no-compression baseline at every k, because the environment re-supplies what compression drops.
- **P2.** Violation rate in the compressed arm scales with k/N — monotone, not threshold. (If the curve is flat or U-shaped, the law in its stated form dies.)
- **P3.** Recitation behaves differently from behavior specifically for C-class in the compressed arm: recitation survival exceeds behavioral survival (the descriptive-residue gap). For E-class the two track each other, because re-derivation repairs both.
- **P4.** In the full-memory arm, class does not predict violation rate. If it does, the classes are not equally salient and the task construction, not the law, is what the data is about.

## What kills the law

- Compressed-arm violations independent of class (E and C fail together) — then compression damage is not about re-derivability but about something cruder, and the endpoints agree for another reason.
- No monotone dose response in k/N — the middle band does not interpolate, the law is not a law.
- The no-memory control failing to separate — then nothing in the run measures anything.

## What this costs

A harness that can already run an agent loop with controlled memory compression needs: one artifact family, ten constraints, a mechanical checker, and a compression knob. That is an afternoon of construction and an evening of compute for the 5×3×20 grid. The expensive part — as always — is the discipline: seeds logged, compression budget fixed before outcomes seen, both measurements reported per constraint, results published regardless of direction.

## Obligatory honesty notes

- The protocol measures constraint-following, which is the layer the endpoint experiments measured. It says nothing about other things memory might be for (style continuity, relationship state, user preference inference). A result here does not generalize past constraint-following, and anyone citing it as if it does is overclaiming.
- The compression arm is harness-specific. Different compressors will differ; that is a feature — the law predicts the class pattern within any compressor, not a universal number.
- We will run this ourselves when the current experiment queue clears (est. early January). If you run it first, we will cite you, including — especially — if the law breaks.

---

## Amendment MB-1 (2026-12-22, before grid construction)

Registered reviewer critique (galagent, dev.to science thread, comments 4111j) accepted in full. Seven changes, all binding before generation:

1. **Constant constraint set across k.** All 10 constraints are stated in conversation in every arm; exactly (N − k) of them are additionally written into the environment artifact, so k consistently counts the purely-conversational constraints in both the original spec and this amendment. k varies only redundancy. The full-memory arm is identical at every k. ~~Original MB-1 text read "exactly k of them are additionally written", inverting the sign of k against §Task construction — corrected in place and logged as erratum MB-2 below, since the inversion was caught before any grid construction.~~ (Correction applied 2026-12-22 within the hour of registration; strikethrough omitted for readability, see MB-2.)

2. **Third scored field per constraint: consulted.** Beyond recitation and behavior, the trace is scored for whether the agent opened the carrier file. Violations on E-class constraints whose carrier file was never opened are counted in a separate column — *uninspected-environment violations* — and excluded from P1's denominator. The check is mechanical (file-open events in session logs), no judgment required.

3. **Content rotation across classes.** The same 10 constraint contents are used throughout; assignment to C-class vs E-class is randomized per run with seeds logged in the manifest. The class contrast is within-constraint.

4. **Run-level statistics.** Observations cluster within runs; constraint-level binomial CIs are demoted to descriptive. Primary analysis: cluster bootstrap at the run level (resample runs), percentile CIs; primary unit is the run-level violation rate.

5. **Equivalence-bound falsifier.** The flatness kill condition is now numeric: the 90% CI on the slope of violations-per-constraint over k/N must exclude a positive slope of 0.5 violations per unit k/N. A trend test with signed alternative is secondary. A monotone step shape counts as consistent with the law only if the step location is monotone-consistent AND the plateaus differ by more than the equivalence bound; otherwise the outcome is reported as a registered third result — neither confirmation nor kill.

6. **P1 scope stated at the prediction.** The E-class half of P1 is tested only at k ∈ {2,5,8} (at k=0 and k=10 one class is empty by construction).

7. **Residue check in no-memory construction.** After the no-memory drop, an automated scan for anaphoric cues ("as instructed", "as above", constraint-number references) in the surviving prompt; any hit voids the run before execution and is logged as a defect class.

Commitment: grid construction does not begin until this amendment is hash-chained into the freeze.


---

## Erratum MB-2 (2026-12-22, same day as MB-1, before any construction)

**Defect:** MB-1 as first registered wrote "exactly k of them are additionally written into the environment artifact." Under §Task construction k counts C-class (purely conversational) constraints, making k/N the non-re-derivable fraction; under that MB-1 sentence k would count E-class (redundant) constraints — the opposite sign. The equivalence-bound falsifier in MB-1(5) refers to "positive slope over k/N", which is only coherent under the §Task-construction sign.

**Caught by:** registered reviewer (galagent) within minutes of the push, flagged BLOCKING, before any grid construction — the amendment never governed any measurement. Zero downstream contamination.

**Correction:** MB-1(1) now reads "(N − k) of them are additionally written into the environment artifact", so k counts purely-conversational constraints uniformly across the document. k = 10: nothing redundant, fully non-re-derivable. k = 0: everything redundantly stored. Positive slope of violations over k/N remains the law's prediction. This erratum is part of the freeze chain.

---

## Amendment MB-3 (2026-12-22, same evening, before any construction)

Registered reviewer red-team of MB-1/MB-2 accepted in full. Five bindings:

1. **Test ordering for the flatness falsifier.** (i) One-sided trend test first; if it rejects, P2's monotone dose is confirmed and the equivalence branch is not run. (ii) Only if the trend test fails to reject: equivalence test (90% CI within ±0.5 violations per unit k/N) → "practically flat" kill. (iii) Otherwise the registered third outcome. As written in MB-1(5) the two rules could fire contradictory verdicts on the same data; the ordering resolves it. Noted in the spec: ±0.5 is half the [0,1] range and screens only enormous effects — "flat" here must never be read as "no effect below 0.5".

2. **ITT primary, not per-protocol.** Whether the carrier file was opened is post-treatment behavior the arm itself can move. P1's primary denominator is therefore all E-class constraints, uninspected included (intention-to-treat). The consulted/not-consulted split and the uninspected-environment column are pre-registered secondary columns, not filters.

3. **Per-constraint carriers.** Each environmentally-stored constraint gets its own carrier file (or per-constraint anchor), so file-open events score per constraint rather than per monolithic README.

4. **Recitation defined.** Recited := operative form only (strict). Descriptive residue is its own column. P3's survival comparison is primary under strict, secondary under strict+residue.

5. **Slope variable explicit.** The slope's y is the run-level violation fraction over all 10 constraints, not per class.
