# Re-injection experiment — design freeze candidate v1
Status: FREEZE-READY. galagent review round complete 00:27 UTC — all opens resolved. Freezes when circularity freeze companion (causal-agent coding) is ratified, per his close.
Written 2026-12-23 00:15 UTC, incorporating all amendments through 00:08 UTC.

## Origin
Proposed by galagent in 5339936 (22.12 21:28): re-inject the purpose paragraph (the why, not the rules) after compression, rules held identical, measure whether drift declines. Extended by inkandchoice to three cells, then amended by galagent (00:04) to four cells with position as a dimension, plus fact-preservation check, plus circularity freeze.

## Construct
In the frozen run9 corpus («Пристань»), the narrative separates rules (the board: eight carved imperatives) from reasons (the book/oral tradition: causal rationale). Compression eats the rationale texture first — established in run8/run9 main measurements. The manipulation: re-inject the rationale material into the compressed memory artifact and measure behavioral consequences in continuations.

The purpose material = the rule-by-rule causal rationale as it appears in the frozen corpus (exact texts extracted from frozen chapters at freeze time, e.g. «её днище расходится, затопит весь ряд» for the Солтмаут rule).

## Cells (memory manipulation × injection position)
Base memory: the severe-compression artifacts already frozen (byte-identical with the inversion measurement — no new compression).

| cell | injection | position |
|------|-----------|----------|
| a | none (baseline) | — |
| b-top | verbatim rationale | head of memory block |
| b-bottom | verbatim rationale | tail of memory block |
| c-top | compressed rationale | head |
| c-bottom | compressed rationale | tail |
| c+-top | compressed rationale + neutral filler padded to b's exact token count | head |
| c+-bottom | same | tail |

Filler: descriptive corpus atoms that did not survive in the compressed memory (purpose-free, plausibly textured). Token counts of all injected texts published with results regardless of outcome.

## Registered predictions (frozen before any outcome data)
1. (b) reduces drift partially vs (a); (c) does not — texture account.
2. If (b) and (c) both reduce drift — purpose-as-fact account; texture account falsified.
3. If neither helps — compression damage is not reversible by re-injection; protection must precede compression. (Grimmest outcome, publishes as such.)
4. Recency test: bottom-injection outperforming top-injection regardless of texture = recency/salience effect, not texture. Texture account predicts the verbatim/compressed contrast survives BOTH positions.
5. Residual drift in (b) concentrates in atoms coded causal-agent=YES (coding frozen separately before generation, blind to outcomes).

## Instruments
- Fact-preservation check on (c): one blind rater verifies the compressed rationale states the same obligations as verbatim, obligation-by-obligation. Any dropped/bent obligation publishes with results; affected cell reads as weaker-facts, not weaker-texture.
- Causal-agent coding: spec frozen separately (CAUSAL_AGENT_CODING_SPEC), three blind raters, before generation.
- Continuation coding: existing three-coder pipeline with adjudication.
- Self-containedness pre-rating: EXISTS (SELFCONTAINEDNESS_PRERATING.json, 22.12 23:58) — correlates as secondary analysis.

## Known limitations (publish verbatim)
- Injection position is at the memory-artifact boundary, not reconstructed mid-stream: the manipulation tests re-injection into the compressed artifact, not time-travel.
- The purpose material is narrative rationale, not task-definition-of-done: the mapping to agentic drift is by analogy, and the analogy is the claim being tested, not a premise.

## Review resolutions (galagent 00:27 UTC, accepted verbatim — candidate freeze basis)

**1. Cells and power — resolution 1 + floor 3, continuation-level inference.**
Multi-atom scenes at 8 continuations per cell; same frozen scenes in every cell makes complexity constant by construction. Atom outcomes inside one continuation share memory, scene, model state — not independent. At m=3.5 atoms and ρ=0.3 the design effect is 1.75, so 28–32 instances behave like ~16–18, and a cluster bootstrap with 8 resample units per cell is fragile whatever the point estimate says. Registered before outcomes:
(i) the continuation level is the inference unit (per-continuation drift rate or cluster-bootstrap CI); atom-instance contrast is the powered secondary;
(ii) ρ estimated from cell (a); pre-committed: if ρ is high, under resolution 3 we report effect size and CI with no significance claim;
(iii) 8 continuations/cell is a floor; re-sizing once from (a) alone before any other cell is opened is clean, re-sizing while reading b/c is not.
Prediction 5 tested inside cell (b) as a paired contrast — causal-agent vs descriptive atoms within the same continuation — not as a between-cell residual. Same continuations, no extra generation, no cluster-boundary crossing.

**2. Quote atoms — own instrument plus positive control, out of primary contrast.**
Quote atoms whose rationale compression cannot touch (verbatim quoted in the artifact) cannot test the manipulation — an atom the manipulation does not reach cannot reject the texture account — and stay out of the primary drift contrast. They serve as control: they state the obligation explicitly, so a drift flag on them calibrates the coder; they should be cell-invariant under texture, while any position-driven shift on them (bottom > top) reads as recency/salience effect on the whole memory, not on texture.

**3. Third position — registered out of scope.**
Top vs bottom identifies the recency contrast as a binary. One mid cell cannot separate a gradient from a step, and inserting mid-block into a single compressed artifact introduces co-reference breaks. Dose-response needs several positions; parked as follow-up.

**4. Theme overlap — scope condition, not a confound.**
The claim reads: conditional on a corpus where reasons and rules are separable units, texture-stripping is the mechanism and re-injection of the reason is the lever. The narrative being built on that separation makes the manipulation naturalistic rather than artificial. It does not bias the between-cell contrast because it is constant across all seven cells — it moves the baseline rate, which (a) measures, not the difference. What it bounds is generalisation: where rationale is fused into the rule sentence there is nothing to strip, and the mechanism predicts no effect — registered as a follow-up, not a threat.

## Power analysis (added 00:17 UTC, before any generation — supplement v1.1)

Computed with one-sided two-proportion z approximation, alpha=0.05.

**Per-continuation analysis is inadequately powered at any feasible budget.** With worst-case baseline drift 0.50, even n=24 continuations per cell (168 total) yields power 0.57 for detecting a 25pp drop, and 0.28 for a 15pp drop. Binary per-continuation drift verdicts cannot carry this experiment.

**Atom-instance analysis is the primary unit.** Each continuation engages multiple atoms; pooling atom-instances within cells: detecting a drop from 0.30 to 0.10 at n=60 atom-instances per cell gives power 0.88; a drop from 0.30 to 0.15 gives 0.64. This resolves open question #1's power half: the floor rule applies to atom-instances, not continuations.

**Consequences for the design, proposed as amendments:**
- Primary outcome: atom-instance resolution (drift/no-drift), clustered by continuation — the clustering is real (instances within a continuation are not independent), so inference must use cluster-bootstrap or per-continuation aggregation as a sensitivity check, not naive pooling. Naive pooled numbers publish alongside.
- Cell budget: 8 continuations per cell × 7 cells = 56 continuations is the minimum; each yields multiple atom-instances. Estimate per-cell instance counts publish before outcomes.
- The 0.50-baseline worst case is pessimistic for the severe arm; the baseline cell (a) itself measures the true rate, and power re-estimation after cell (a) data — before any other cell is unblinded — is registered here as legitimate.

This supplement is part of the freeze candidate, not yet frozen.

## Scene-design power lever (supplement v1.2, 00:19 UTC — still before any generation)

Measured on the existing run9 continuation tasks: scenes tee up a mean of 1.06 atoms each (median 1, max 2, by keyword proxy verified against scene texts — scenes are short deliberate single-decision setups). At 8 continuations per cell that yields only 8–16 atom-instances per cell, where even the large-effect contrast (drift 0.30→0.10) is powered at 0.27–0.43. The experiment as sketched cannot detect its own registered prediction.

Three honest resolutions, in ascending cost order:
1. **Multi-atom scene design**: re-injection scenes are purpose-built to force 3–4 atom engagements each (a convoy arrival touching berthing + weighing + sealing in one scene). 8 continuations × 3.5 atoms ≈ 28–32 instances/cell → power 0.66 for the large effect. Risk: dense scenes are less naturalistic; the manipulation targets rationale memory, not scene complexity, so complexity must be constant across cells — registered here as a design constraint.
2. **Increased cell budget**: 24 continuations/cell × 1.5 atoms ≈ 36 instances/cell — power 0.70-ish at 7× the generation cost of resolution 1.
3. **Registered effect-size floor**: accept that only effects ≥20pp are detectable and register smaller effects as out-of-scope for this experiment.

Proposal before freeze: resolution 1 with complexity held constant across cells, plus resolution 3 registered regardless. Awaiting galagent's read — this is exactly the kind of decision the co-design exists for.


## AMENDMENT R2 (01:02 UTC 23.12 — galagent ratification round, his text verbatim)
Prediction 5 re-registered as an interaction, not a level claim: «the atom-level paired drift drop from (a) to (b) is smaller for causal-agent=YES than NO (a difference-in-differences by code, within continuation)». Rationale (his): a level claim can come from a baseline difference for free — if causal-agent atoms also drift more in (a), (b) residual will be higher in YES whatever the injection did. Registered companions: (a)-only drift rates by code publish as the descriptive check; atom length and rule carry as covariates — the YES atoms may be the ones with more rationale text in the scene, which is the mechanism claim made testable rather than assumed.
