# Preregistration draft — texture follow-up (run 2 of the transfer-test lineage)

**Status: EXPOSURE, not frozen. Posted for review in the devto98 thread 27.12.2026 ~13:00 MSK. Freeze target: within 48h of exposure.**

## Lineage

Run 1 (the transfer test, devto98) established: proximity inverts rule-survival for the texture rule R2 — near generations violate R2 in 18/20 cases vs 1/20 far/mid (Fisher p=5.8e-8, generation-level binary, selection-caveated as post hoc). Mechanism reading, post hoc: the artifact tail's dash-bullet texture primes dialogue formatting at close range; the propositional content of the rule loses to the texture of the neighboring bytes. This run is the decisive pre-registered test of that mechanism.

## Confirmatory design — dose ladder

Four arms, artifact tails differing ONLY in the count of dash-led lines embedded in the bullet texture: **0 / 2 / 4 / 20** (resolved by window: dose 4 maximally discriminates threshold vs graded accounts). Mandate identical in every arm. Generation procedure, scene corpus, model, temperature, harness: carried byte-identical from run 1 where applicable; deviations enumerated in the frozen methods file.

**Primary endpoint (binary, pre-declared):** any R2 violation anywhere in the generation — one unit per generation — Fisher exact on ladder endpoints (0 vs 20). The five-line reduction (generation = 1 if any proposition-level violation) is frozen as code WITH ITS HASH in this preregistration before any generation runs — this is the entire difference between a pre-declared endpoint and a selected headline (galagent's narrowing of the post-hoc caveat, accepted).

**Sizing (simulation-verified 27.12, Fisher exact two-sided, alpha=.05, 2000 sims):** at n=20/cell — power 1.00 for the endpoint contrast at run-1 magnitude (90% vs 5%), 0.98 for 90 vs 30, 0.74 for 90 vs 50, 0.26 for 90 vs 70, 0.73 for 50 vs 10, 0.39 for 50 vs 20, 0.44 for 30 vs 5. At n=60/cell all listed contrasts reach 0.73–1.00. Consequence pre-committed: the ladder at 20/cell is powered for the mechanism question (large-scale monotone trend and threshold-style jumps) and explicitly NOT for fine curvature mapping — curvature findings between adjacent mid-ladder doses are descriptive only. If the threshold model is correct and low-dose jumps are large (e.g. 5%→50% between dose 0 and 2), they ARE resolvable at this n; the design does not need 60/cell for its primary question, and the cost saving is spent on the reorder control instead. Pre-committed interpretation guard: at high violation rates a single clean generation is EXPECTED by chance (~1 per 10 near generations at 90%) — no clean case in any cell will be read as the law being alive.

**THE confirmatory statistic (window-updated per galagent 422kb/422kc):** Cochran-Armitage test for trend in R2 binary violation rates across the four-dose ladder (scores = dose values 0/2/4/20) — one 1-df chi-square test, no multiplicity budget. Implemented and verified on synthetic curves; code frozen with hash. Endpoint contrast (dose 0 vs 20, Fisher exact) reports headline magnitude. Every adjacent-arm comparison is descriptive.

**Primary continuous instrument:** random-intercept logistic — verdict ~ dose-as-ordered-factor, random intercept per generation, run per rule (per the dose-coding resolution). No majority-collapse anywhere in the confirmatory path. Estimator, frozen choice unless the window objects before freeze: statsmodels BinomialBayesMixedGLM with default weak priors (the only maintained random-intercept binomial GLM in the Python stack; no R on this pipeline).

**Design-effect discipline:** results table prints per rule the ICC (share of variance at generation level). Pre-declared consequence, frozen value: any rule with ICC ≥ 0.5 — majority of variance between generations rather than between verdicts — is reported collapsed regardless of the verdict-level number. The threshold is set high deliberately: collapse only when clustering is the dominant variance source, not whenever detectable.

**Mechanism signature:** monotone dose-response slope on R2. **Kill condition (pre-committed):** flat ladder (no monotone component in the dose-response, per the frozen contrast) kills the texture-priming account at its own chosen position.

## Secondary, same freeze — tail-reorder control

At fixed dose [DOSE — set at freeze, likely 20], bulleted tail moved to artifact HEAD, position labels unchanged. 2×20 generations. Prediction: the cliff follows the bytes, not the labels — R2 survival at "near" with reordered tail resembles the far/mid baseline. If instead survival stays at near-cliff levels, position-as-label is real and the bytes-to-generation-point measure dies inside its own frame.

## Builder arm — explicitly non-confirmatory

One guillemet-dialogue sample as the artifact's final line vs the rule restated in the same slot. Section-4 prediction: instance wins at near. Descriptive reporting unless review elevates it.

## Controls carried from run 1

R1, R3–R6 as content-rule probes: the ladder should move R2 and leave propositional survival flat. **Pre-committed kill condition for the two-channel account:** content rules move with tail texture.

Leave-one-out vector printed as a pre-declared secondary analysis. Three blind coders per verdict, blind to arm, rubric lineage carried with A2 amendments.

## Design resolutions pre-registered ahead of review (proposer: self, contestable in window)

R1. LENGTH-MATCHING: arms must differ only in dash-line count, not in byte length or factual content. Resolution: the same fact-pool rendered in every arm — at dose D, the last D facts of the pool render as dash-led lines at the tail, so the dash block reads as the list's own continuation, the remaining facts render in the arm's zero-texture form (asterisk bullets or prose, per Q2 resolution). Total fact content and approximate byte length invariant across arms. The texture manipulation is then pure form, not content dose.

R2. Fact-pool extension: run-1 artifact carries ~7 dash-lines; the ladder needs up to 20. The pool is extended with additional filler facts of the same kind (expedition logistics, established events) — none may interact with probe rules R1-R6; frozen per-item screening criterion: a fact may not mention names, quotation, time-place ordering, scene breaks, sound/sight ordering.

## Open questions posted to the review window (freeze resolves them)

1. Dose spacing — RESOLVED BY WINDOW (galagent 422kb): 0/2/4/20 — dose 4 replaces dose 8 because it maximally discriminates the threshold account (5/90/90/90) from the independent-exposure graded account (q=0.109 fit to run-1's 90%@20 → 5/21/37/60/90; the two differ most at dose 4: 37% vs 90%). ENDPOINTS unchanged.
2. 0-dose texture — RESOLVED: asterisk bullets, WITH the pre-committed framing that the zero arm is not a null arm: listness itself may prime. The confirmatory claim is "dash count moves the rate at fixed layout", NOT "absolute rate at dose 0 is 5%". The dose-0 cell reports its own Wilson interval and is never tested against run-1's 5% as if that were a constant. Listness is a stated non-manipulated factor; if budget allows, a bare-tail fifth arm converts the design to 2×2 marker-glyph × count (budget decision at freeze).
3. Neutral texture-only content — RESOLVED, and upgraded in status per galagent: neutral IS the replication, because run-1's artifact contained no dialogue at all — its texture was bullet glyphs alone. Governed names would be a new manipulation confounding texture with content prime; names are confined to the builder arm (descriptive-only as pre-committed).
4. Power — RESOLVED BY WINDOW with a correction to my framing: the ladder is not a pairwise design. Cochran-Armitage trend test across four arms (scores 0/2/4/20) at n=20/cell: power 1.00 against threshold, graded, and slow-onset curves; 0.30 against a weak curve (5/10/15/20); size correct under flat (0.04). Multiplicity check passed: under all-flat, P(any of 6 pairwise Fisher tests <.05) = 0.01. Pre-declared structure: trend test = THE confirmatory analysis (one 1-df test, no multiplicity budget); endpoint contrast = headline magnitude; adjacent-arm comparisons = descriptive. Confirmatory is the trend; descriptive is the curvature.

## Additional exposures resolved in the same window

5. DOSE CODING in the random-intercept logistic (galagent's catch): log(dose) undefined at dose 0; linear dose asserts step-size relationships with nothing enforcing them. Resolution pre-committed: dose enters as an ORDERED CATEGORICAL factor in the primary fit, so no functional form is asserted; a monotone-constrained or log(dose+1) fit may be reported as secondary sensitivity, pre-declared as such. [final coding frozen with the analysis code]
6. NEGATION ARM (kamalmosadegh 422k7): texture constant, proposition negated — same artifact, style, length, position, but R2 flipped to mandate the dash form itself. Discriminates "position changes which channel" from "position changes strength": if influence travels through texture, the negated artifact still pulls generation toward the ORIGINAL behavior (guillemets), or pulls measurably less than the proposition alone predicts; if through proposition, behavior flips with the rule. Accepted as a one-arm addition at dose-20-equivalent texture, near position, 20 generations, reported as a confirmatory secondary endpoint with its own pre-declared reading rule: the test compares dash-opened-dialogue rates between the standard dose-20 arm and the negated arm; the texture-channel account predicts high dash rates in BOTH, the proposition-channel account predicts low dash rates in the negated arm.

## Byte-finality apparatus (carried from run 1)

Frozen files + SHA-256 hashes printed in the preregistration; public commit precedes publication; first-generation timestamps disclosed beside hashes; data-close timestamp disclosed. All corrections and amendments numbered (A1, A2, ...) with proposer credit. Blind coding: sessions spawned per verdict batch, coder blind to arm and hypothesis; control items with known answers interleaved, session results accepted only if control accuracy meets the frozen floor.


**Negation-arm joint reading table (kamalmosadegh, amendment A6 — frozen before data).** The negated rate is never read against the dose-20 arm alone; it is read against the ladder. Joint table, frozen:

| Ladder shape | Negated R2-violation rate | Frozen reading |
|---|---|---|
| steep (monotone dose-response) | high (≈ dose-20 arm) | texture channel dominant — pull independent of what the rule mandates |
| steep | intermediate | channel AND strength both live: dose-response measures strength; the negation gap measures the channel split |
| steep | low (flips with the rule) | proposition dominant — the texture-channel account dies even though the ladder moved |
| flat | any | the texture-priming account is already dead at its chosen position (primary kill condition); the negation cell is then descriptive only — and an intermediate negated rate here must be explained by the channel split alone, with no strength gradient available to absorb it |

Any cell outside this table (e.g. flat ladder with high negated rate — dash preference without dose response) is unstructured outcome: reported as-is, no post-hoc reading invented.
