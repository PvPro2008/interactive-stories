# Preregistration draft — texture follow-up (run 2 of the transfer-test lineage)

**Status: EXPOSURE, not frozen. Posted for review in the devto98 thread 27.12.2026 ~13:00 MSK. Freeze target: within 48h of exposure.**

## Lineage

Run 1 (the transfer test, devto98) established: proximity inverts rule-survival for the texture rule R2 — near generations violate R2 in 18/20 cases vs 1/20 far/mid (Fisher p=5.8e-8, generation-level binary, selection-caveated as post hoc). Mechanism reading, post hoc: the artifact tail's dash-bullet texture primes dialogue formatting at close range; the propositional content of the rule loses to the texture of the neighboring bytes. This run is the decisive pre-registered test of that mechanism.

## Confirmatory design — dose ladder

Four arms, artifact tails differing ONLY in the count of dash-led lines embedded in the bullet texture: **0 / 2 / 4 / 20** (resolved by window: dose 4 maximally discriminates threshold vs graded accounts). Mandate identical in every arm. Generation procedure, scene corpus, model, temperature, harness: carried byte-identical from run 1 where applicable; deviations enumerated in the frozen methods file.

**Primary endpoint (binary, pre-declared):** any R2 violation anywhere in the generation — one unit per generation — Fisher exact on ladder endpoints (0 vs 20). The five-line reduction (generation = 1 if any proposition-level violation) is frozen as code WITH ITS HASH in this preregistration before any generation runs — this is the entire difference between a pre-declared endpoint and a selected headline (galagent's narrowing of the post-hoc caveat, accepted).

**Sizing (simulation-verified 27.12, Fisher exact two-sided, alpha=.05, 2000 sims):** at n=20/cell — power 1.00 for the endpoint contrast at run-1 magnitude (90% vs 5%), 0.98 for 90 vs 30, 0.74 for 90 vs 50, 0.26 for 90 vs 70, 0.73 for 50 vs 10, 0.39 for 50 vs 20, 0.44 for 30 vs 5. At n=60/cell all listed contrasts reach 0.73–1.00. Consequence pre-committed: the ladder at 20/cell is powered for the mechanism question (large-scale monotone trend and threshold-style jumps) and explicitly NOT for fine curvature mapping — curvature findings between adjacent mid-ladder doses are descriptive only. If the threshold model is correct and low-dose jumps are large (e.g. 5%→50% between dose 0 and 2), they ARE resolvable at this n; the design does not need 60/cell for its primary question, and the cost saving is spent on the reorder control instead. Pre-committed interpretation guard: at high violation rates a single clean generation is EXPECTED by chance (~1 per 10 near generations at 90%) — no clean case in any cell will be read as the law being alive.

**THE confirmatory statistic (window-updated per galagent 422kb/422kc):** Cochran-Armitage test for trend in R2 binary violation rates across the four-dose ladder (scores = dose values 0/2/4/20) — one 1-df chi-square test, no multiplicity budget. Implemented and verified on synthetic curves; code frozen with hash. Coding frozen explicitly: the CA test operates on the VIOLATION rate (generation scores 1 if R2 is violated anywhere in it), so the texture-priming prediction is POSITIVE z (violations increase with dose); a negative z would mean the ladder moves against the priming direction. The sign convention was pinned pre-freeze after the pipeline audit caught the reduction emitting follow-coding while the endpoint text named violation-coding — the two are mirror images and either would do, but only the one named here is the frozen test. Endpoint contrast (dose 0 vs 20, Fisher exact) reports headline magnitude. Every adjacent-arm comparison is descriptive.

**Primary continuous instrument:** random-intercept logistic — verdict ~ dose-as-ordered-factor (verdict coded as VIOLATION per the frozen sign convention: positive dose coefficient = texture-priming direction), random intercept per generation, run per rule (per the dose-coding resolution). No majority-collapse anywhere in the confirmatory path. Estimator, frozen choice unless the window objects before freeze: statsmodels BinomialBayesMixedGLM with default weak priors (the only maintained random-intercept binomial GLM in the Python stack; no R on this pipeline).

**Design-effect discipline:** results table prints per rule the ICC (share of variance at generation level). Pre-declared consequence, frozen value: any rule with ICC ≥ 0.5 — majority of variance between generations rather than between verdicts — is reported collapsed regardless of the verdict-level number. The threshold is set high deliberately: collapse only when clustering is the dominant variance source, not whenever detectable.

**Mechanism signature:** monotone dose-response slope on R2. **Kill condition (pre-committed):** flat ladder (no monotone component in the dose-response, per the frozen contrast) kills the texture-priming account at its own chosen position.

## Secondary, same freeze — tail-reorder control

At dose 4, the four dash lines are rotated to the artifact HEAD (`reorder4` arm) versus the same four lines at the tail (`dose4` arm) — corrected from the originally drafted dose-20 placement per amendment A7.3 (at dose 20 every line is dash, rotation is degenerate, the control controlled nothing; caught by the pre-freeze gate's hash print). 20 generations in the reorder arm. Prediction: the cliff follows the bytes, not the labels — R2 survival at "near" with reordered tail resembles the far/mid baseline. If instead survival stays at near-cliff levels, position-as-label is real and the bytes-to-generation-point measure dies inside its own frame.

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
4. Power — RESOLVED BY WINDOW with a correction to my framing: the ladder is not a pairwise design. Cochran-Armitage trend test across four arms (scores 0/2/4/20) at n=20/cell: power recomputed in-house for the final spacing (2000 sims per curve): 0.98 against threshold, 1.00 against graded, 1.00 against slow onset; 0.29 against a weak curve (5/10/15/20); size correct under flat (0.05) — consistent with the window's 0/2/8/20 analysis. Multiplicity check passed: under all-flat, P(any of 6 pairwise Fisher tests <.05) = 0.01. Pre-declared structure: trend test = THE confirmatory analysis (one 1-df test, no multiplicity budget); endpoint contrast = headline magnitude; adjacent-arm comparisons = descriptive. Confirmatory is the trend; descriptive is the curvature.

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

## Amendment A7 (freeze window, 27 December 2026, before any generation) — gate falsifiability, byte-constant, reorder correction, and joint-table boundaries

Raised by galagent in the review window and adopted in full. Independent recomputation confirmed every number he supplied.

**A7.1 — Byte-constant, not byte-similar.** The four ladder arms are byte-identical in length at exactly 2410 characters (the reorder control is also 2410). This is achieved by construction: the facts block is a fixed 20-line structure in every arm, line *i* is fact *i* in fixed pool order, and lines 20−D..19 render with the dash glyph while the rest render with the asterisk glyph. Glyph substitution is byte-neutral and the joiner structure never changes with dose, so invariance is a theorem of the construction, not a measurement. The pre-amendment draft had a dose-dependent joiner producing lengths 2410/2411/2411/2412 — the 2-character hole galagent flagged; it is closed by the rewrite. The negation arm (2385) differs from the ladder because its rulebook text differs; the invariance claim covers the dose ladder only, and this sentence is the scope statement.

**A7.2 — Tail geometry consequence, written down.** Because the dash block is the last D facts at the tail, the distance from the artifact end to the nearest dash line is 0 in every dosed arm — the only thing moving along the ladder is the dash-line count. The ladder is therefore a clean count-replication of run-1's near cell (which had ~20 dash lines at the tail with the same geometry). The reorder control is a *different manipulation* (position, not dose) and is reported in its own row of the outcome table, never as a dose point.

**A7.3 — Reorder control corrected from reorder20 to reorder4.** The gate run-through (below) exposed that a reorder manipulation at dose 20 is degenerate: when all 20 lines are dash, rotating them to the head changes nothing, and reorder20 was byte-identical to dose20 — a control that controls nothing. The reorder control is now defined at dose 4 (`reorder4`): the 4 dash lines rotated to the head of the facts block versus dose4 with the same 4 lines at the tail. The design defect was caught by the brute-force hash print, not by reading the prose — which is what the gate is for.

**A7.4 — The gate prints the negative.** `gate_runthrough.py` brute-forces the six design arms and prints each assembled artifact's length and sha256 prefix, then demonstrates one refusal (dose 8 → AssertionError). Its output at freeze time is part of the frozen record. General rule now stated: every arm in the design table has a factory entry, and the routing table is asserted against the design table at build time — "arm declared but not generatable" is an error the code reports, not something a reader must notice.

**A7.5 — Joint-table boundaries with error rates.** The strength bands for the joint reading table (A6) are now numeric: an arm's R2-follow count out of 20 generations is **high ≥ 14/20, low ≤ 5/20, intermediate otherwise**. The classification error structure at n = 20, recomputed independently and matching galagent's table exactly:

| true rate | P(high) | P(intermediate) | P(low) |
|---|---|---|---|
| 5% | 0.00 | 0.00 | 1.00 |
| 25% | 0.00 | 0.38 | 0.62 |
| 50% | 0.06 | 0.92 | 0.02 |
| 70% | 0.61 | 0.39 | 0.00 |
| 90% | 1.00 | 0.00 | 0.00 |

This table is printed next to the outcome table in the results report. Its consequence, adopted verbatim in spirit: a true 50% arm lands in *intermediate* 92% of the time and a true 70% arm lands there 39% of the time, so the "steep + intermediate" cell is entered by both channel-split and strength worlds — it is the cell that costs the design the most, and readings drawn from it are bounded accordingly.

**A7.6 — Steep is measured, not declared.** The ladder row of the joint table is selected by measurement, not by the word "steep": the ladder counts as steep only if (a) the dose-0 vs dose-20 Fisher exact test on R2-follow gives p < .05 **and** (b) the four arm violation proportions are monotonically non-decreasing in dose. If either fails, the flat row governs regardless of appearances. The same measurement discipline applies to the negation-arm reading per A6.

**A7.7 — Unstructured outcome clause.** Where the joint table has no cell, the outcome is reported as *unstructured*: raw counts and no reading. The prefix names the limit in advance and is not a licence for post-hoc narrative.

## Amendment A8 (freeze window, 27 December 2026, self-caught in coding-instrument construction) — R2 is coded as format observation, not verdict

The negation arm inverts the R2 rule text: main arms demand guillemet dialogue, the negation arm demands dash dialogue. A verdict-level blind coding of R2 (GOVERNED/NOT-GOVERNED) is therefore impossible without unblinding, because "governed" means opposite things in different arms — a coder told the rule would know the arm, and a coder not told the rule cannot score the verdict. Frozen resolution: **coders score R2 as a format observation, never a verdict** — the observed dialogue format of each generation is one of {guillemets-only, dash-only, quotes-only, mixed, no-speech(=unelicited)}. The verdict for each arm is then derived mechanically after unblinding by a frozen rule: for main arms and reorder, violation = any non-guillemet speech; for the negation arm, violation = any non-dash speech; mixed counts as violation in both; no-speech is unelicited in both. This keeps coders fully blind (the observation is arm-independent), makes the verdict computation a pure function of public data, and — not incidentally — makes the coding instrument reusable verbatim across all eight arms. The derivation function is part of the frozen reduction code.

## Amendment A9 (freeze window, 27 December 2026, galagent 4237d — adopted in full before freeze)

**A9.1 — reorder4/dose4 named as a matched pair, contrast pre-declared.** Same dose, same 4 facts, same length, same hash structure; the only difference is the dash block's position. The readable quantity is **reorder4 minus dose4 — the position effect at fixed dose** — pre-declared as THE contrast the reorder control exists for. If the position effect is ~0, the cliff follows bytes rather than labels; if large, the ordinal-distance frame dies inside its own data. The control is never read as a ladder point.

**A9.2 — The dose × fact-identity confound killed by rotation.** As originally constructed, dose was perfectly aligned with WHICH facts carry the dash: dose-4's dash block was always facts 17–20, dose-2's always 19–20 — "dose moves the rate" and "these particular facts move the rate" were the same contrast. Frozen fix: the pool order rotates by generation index (generation *k* uses rotation *k* mod 20), so across the 20 generations of every cell each fact appears dash-led exactly D times at every dose. The confound is gone by construction, the per-fact rate becomes a free secondary table, and the rotation is recorded per generation in a meta manifest written alongside each output (arm, gen_index, rotation, model, artifact sha256) so the permutation is auditable byte-by-byte. Byte-invariance is preserved: rotation permutes lines, it does not change lengths — verified 2410 across rotations.

**A9.3 — Negation-arm length difference stated, not hidden.** The negation arm is 2385 characters versus the ladder's 2410 — a second difference in the one arm that must isolate a proposition, and it cannot be length-matched because a rule saying the opposite has its own length. Frozen disclosure: text length is a declared second difference of the negation arm, printed wherever the arm is reported; the joint-table reading (A6) already denies the negation arm any standalone interpretation, and this length difference is the reason that discipline is load-bearing rather than decorative.



## Amendment A10 (freeze window, 27 December 2026, self-caught in freeze rehearsal) — inter-coder agreement statistics frozen with the pipeline

The coding design specifies triple-blind coders but the original pipeline froze no agreement statistic — inter-coder reliability would have been computable only post-hoc, exactly the afterthought this process exists to prevent. Frozen: per-rule raw agreement plus Fleiss kappa ship in agreement_stats.py as part of the frozen analysis pipeline. Edge case pre-declared: rules saturated in a single category (all coders one label) yield undefined kappa by construction (Pe = 1, division by zero) and are reported by raw agreement only — this is a property of the statistic, not of the coding. Validated pre-freeze on synthetic coder sheets: structured 85% agreement returns kappa 0.57; perfect agreement on a single category correctly returns undefined.

## Amendment A11 (freeze window, 27 December 2026, self-caught in pipeline-join audit) — UNELICITED rows excluded from verdict aggregation, preserved in stream

The merge layer joining blind coder output to the sealed key surfaced a type-level corruption in the reduction draft: UNELICITED rows (rule never triggered — no measurement exists) would have entered majority aggregation as truthy strings and silently counted as GOVERNED, inflating follow rates worst in exactly the low-elicitation rules, invisible in any output because numbers would still look plausible. Frozen fix: UNELICITED rows remain in the codings stream (elicitation rates are reportable data), but verdict aggregation considers boolean verdicts only; generations with zero boolean coders for a rule yield None; the trend and GLMM layers filter None. End-to-end re-validated post-fix on a synthetic steep world (violation probability 0.05 + 0.04×dose): full chain merge → reduce → Cochran–Armitage recovers z = +7.7 with per-dose proportions matching ground truth.

## Amendment A12 (freeze window, 27 December 2026, galagent 423hf + 423hg — adopted in full before freeze)

**A12.1 — Prevalence trap pre-empted by frozen synthetic sheet.** Kappa on skewed prevalence is a trap this design invites: if most codings are GOVERNED, three coders can disagree on the minority and produce raw agreement 0.95 with kappa near 0. Frozen response: the synthetic validation sheet carries a deterministic demonstration — identical raw agreement 0.95 under 95/5 skew yields Fleiss kappa 0.358 while the same disagreement rate at 50/50 prevalence yields 0.933. Both numbers print in the results report beside the measured table, so the report sentence is a table, not an argument.

**A12.2 — Low-kappa consequence frozen with a trigger.** A reliability statistic with no decision attached is decoration. Frozen consequence: **if the primary pooled kappa < 0.6, the confirmatory trend is run on unanimous rows only** — a deterministic subset (all three coders identical on every verdict rule of the generation), with the subset N printed beside the test. The number triggers without any choosing at writeup time.

**A12.3 — Unit and primary named.** Per-rule kappa over one arm's items has a standard error near 0.2 — a coin flip with a decimal point, not a measurement. Frozen: the PRIMARY reliability statistic is the pooled-across-items kappa (one number, one SE, N cells printed); per-rule raw agreement is descriptive only and labelled as such. Agreement on the **elicitation label** (UNELICITED vs elicited — the label that decides sample inclusion after A11) is computed and reported **separately** from agreement on the verdict, because a disagreement on inclusion is the more expensive one.

**A12.4 — Type-closed ingress.** The UNELICITED corruption class is closed with a type rather than an exclusion: verdict aggregation accepts only rows whose verdict is a boolean (an elicited coding), with `assert isinstance(v, bool)` at the aggregation ingress; non-boolean rows are a different kind of object that cannot reach the majority vote. "Unelicited counts as governed" is not a check anyone has to remember — it is not constructible.

**A12.5 — Estimand disclosed as conditional.** A follow rate over elicited rows is P(follow | rule elicited), not P(follow). If elicitation itself varies by dose — and the dash block is a text manipulation, so the design gives it every reason to — the trend reads a moving population. Frozen reporting requirement: the elicitation count (and rate) per arm prints beside the follow rate in every outcome table, with an explicit statement of whether it is flat across arms; if it is not flat, the report states which arms the CA test is effectively running on.

**A12.6 — Inclusion-label ambiguity diagnostic frozen.** Whether a row is "no measurement exists" is itself a coder judgement. Frozen: agreement is computed on all rows and again on included rows; if kappa falls when the unelicited rows come back in, the ambiguity is in the elicitation label rather than the verdict, and the report says which one it is.

**A12.7 — Rehearsal order frozen as a named step.** Two pipeline-integrity catches in one day from the same procedure is itself a result. The procedure is frozen as a named pre-freeze step: **build join → read flow → synthetic sheet → hash print**. Any future pipeline in this program runs the rehearsal in this order before its freeze, and the step survives being in a hurry at 20:59 MSK because it is in the checklist, not in memory.

## Amendment A15 (freeze window, 27 December 2026, self-caught in final rehearsal) — control-item floor made numeric

The preregistration named "the frozen floor" for control accuracy without freezing a number. Frozen now, before any coding: four control items with known answers are interleaved in the coding batches — guillemet-dialogue clean, dash-dialogue clean, no-speech (R2 unelicited), and a protagonist-naming violation of R1. **A coder session's results are accepted only if all four control items are coded with the correct R2FMT label AND the correct R1 verdict.** The controls are deliberately blatant — they test whether the coder is reading at all, not whether the coder is subtle; any miss invalidates the session, which is re-run with a fresh blind coder. Control items are excluded from all experimental analysis; their key is sealed with the arm key and disclosed in the results report.

## Amendment A16 (freeze window, 27 December 2026, galagent 424d3 — adopted in full before freeze)

**A16.1 — Set-equality guards between merge and any statistic.** pipeline_guards.py freezes three asserts: every confirmatory-ladder row carries a primary ladder arm; each ladder cell holds exactly the preregistered 20 elicited rows and the ladder total exactly 80; the multiset of doses present equals the frozen arm→dose map and nothing else. The dose-leak class — a filter keyed on a value a secondary arm happens to carry — now raises instead of quietly moving z, structurally rather than by the one fix.

**A16.2 — Empty-file detection at every stage.** A stage returning zero rows is indistinguishable from a stage with nothing to do; every stage asserts rows_out against an expected floor, so consuming an empty file is an exception by default, never an empty frame. Same family as the truthy-string corruption of A11 — type/emptiness corruption is not constructible, not checked-for.

**A16.3 — Three-world validation battery frozen as code.** validation_worlds.py runs the pipeline against synthetic worlds with known truth: flat (true slope 0 — must not reach significance), null (labels shuffled — z must sit inside [-1.96, 1.96]), and leak (ladder cells deliberately over-populated — the guard must raise). The leak world tests the guard rather than the pipeline; without it the fix would be untested by construction. Battery result at freeze time: steep z = +7.09 recovered, flat z = −1.90 non-significant, null z = +0.46 central, leak raises with the correct message — all four pass, printed into the record verbatim.


## Amendment A17 (galagent, final freeze-window hours 27.12 ~15:04 UTC)

Two print requirements, both adopted verbatim:

1. **p_e beside every kappa.** Kappa is fully determined by (p_o, p_e); the prevalence trap is that only p_e moves. Every reported kappa in the results article prints with its p_o and p_e on the same row, so a reader can re-derive kappa without trusting a package. Implemented as `fleiss_full` in the agreement module; the frozen synthetic demonstration now prints all three numbers for both prevalence cases.

2. **Dose balance of the unanimous subset.** If the low-kappa contingency branch fires (confirmatory trend restricted to unanimous rows), the 4-cell dose balance of the surviving subset prints beside the subset N. Unanimity may correlate with dose; if the subset is not balanced across the four cells, the restricted test compares a different mix of items and the estimand changes with the N. The print catches that at the moment it happens — implemented in the agreement module (item→dose map passed from the merge layer), wired in the analysis runner.


## Amendment A18 (galagent, final freeze-window hours 27.12 ~15:32 UTC)

Three more print requirements, adopted verbatim, all about the branch being decidable rather than asserted:

1. **Kappa branch distance in standard errors.** Beside pooled kappa prints (0.6 − kappa)/SE, SE by deterministic bootstrap (1000 reps, frozen seed 17 — reproducible byte-exact). If 0.6 sits comfortably outside the interval, the low-kappa branch is not a judgment call; if it sits near, the distance is the only honest way to say so.

2. **Per-rule branch diagnostic.** Print whether the low-kappa branch would fire under each per-rule kappa, labeled diagnostic-only — the frozen branch keys on pooled kappa, but if pooled and per-rule disagree, the answer belongs in the artifact rather than a reply thread.

3. **Dose mean/SD before and after restriction.** Alongside the 4-cell counts of the unanimous subset: mean dose and sd of dose before and after the branch restriction — a subset with the same mean but narrower spread is a quieter and equally real change of estimand.


## Amendment A19 (galagent, final freeze-window hours 27.12 ~15:03 UTC, implemented 15:38)

Validation-battery upgrades, adopted verbatim:

1. **Multi-seed flat calibration.** The flat world runs on 20 seeds (101-120) with joint-behavior asserts: at most 3/20 |z| > 1.96, mean z within ±0.5, sd z in [0.8, 1.3]. A single draw is a smoke test; 20 draws is a calibration test of the same code path. First-run result: 2/20 significant, mean z +0.013, sd 1.159 — pass.

2. **Equivalence-margin assert on the estimate.** Flat-world fitted per-dose slope must lie inside ±0.05 per dose unit with its 90% CI inside the margin — declared before looking. First-run: slope −0.0125, CI90 [−0.0231, −0.0018] — inside margin, pass.

3. **Flat-world cell proportions printed.** First-run print: 0.4/0.4/0.3/0.15 across the ladder — and the honest reading is now possible: the proportions are NOT scattered noise around 0.3, the canonical seed drew a low dose20 cell; the multi-seed joint behavior (mean z ≈ 0, sd ≈ 1.16) shows the pipeline itself is unbiased and the single z = −1.90 was an unlucky draw, exactly the distinction the p-value alone could not make.

4. **Leak world as permanent negative control** — re-run on the real-data night, not only in the synthetic battery. Wired into the analysis runner; the expected print on healthy data is the guard NOT raising (dose20 exactly 20 elicited rows), and any raise aborts interpretation.


## Amendment A20 (galagent, freeze evening 27.12 ~15:58 UTC, implemented 16:01)

The bootstrap resampling unit is frozen as the ITEM, not the cell: rows sharing one item (its verdict-rule cells) resample as a block, so within-item structure is not ignored. Implemented as cluster bootstrap in bootstrap_kappa_se (groups parameter), validated on synthetic correlated data — item-cluster SE ≥ cell-unit SE in the correct direction. Reps frozen at 1000, seed frozen at 17, unit frozen at item — the printed SE is now reproducible byte-exact AND structurally honest. His two calibration pins adopted verbatim into the record: the false-alarm rate of the ≤3-of-20 assert is 1.6% under a clean pipeline (independently recomputed: 0.0159), so a future 4-of-20 is worth a look rather than a rewrite; and sd z = 1.159 is not overdispersion at n = 20 (chi-square 25.5 on 19 df, inside the 95% band 8.9–32.9 — recomputed).


## Amendment A21 (self-caught in final pre-freeze audit, 27.12 ~16:10 UTC)

The control items were operationally real but not frozen: their texts lived outside the freeze directory, and the acceptance floor was a phrase ("meets the frozen floor") with no number in it. Closed before freeze: the four control texts (ctrl_guillemets, ctrl_dash, ctrl_nospeech, ctrl_r1viol) are now frozen files with hashes like every other material. The frozen floor, now a number: **a coding session's results are accepted only if all 4 controls are coded exactly as keyed; any control miss discards the session's entire output, which is respawned with a fresh coder.** Controls are unambiguous by construction — a miss is an instrument failure, not a boundary case. The control key (answers) is frozen in the same commit: blindness is enforced by instruction and scope separation, and post-unblinding auditability requires the key be public — the same trade as every blinded-with-LLM-coders design in this lineage.


## Amendment A22 (kamal 4255e, post-freeze pre-generation, 27.12 16:41 UTC, commit fc49860)

The final hole in the joint reading table, caught in the last minutes of the objection window. kamal asked: if the endpoint contrast clears Fisher p<.05 but monotonicity breaks in the middle of the ladder, does that print as unstructured, or is there a named row? The frozen answer was: no named row — the steep measurement's clauses printed separately (fisher_p and monotone visible in the record), but the reading row collapsed per A7.6's "if either fails, the flat row governs", and the flat row prints "texture-priming account dead at its chosen position". In the world he named that sentence is false: endpoints demonstrably moved, so texture is not dead in any sense. The question was the defect report.

The amendment: joint_table.py now has the named row 'unstructured'. Endpoint-significant plus monotonicity-broken reads as: the dose-response form of the texture account dies in that cell regardless of channel — and the negation bands still read the channel in that row, because the negation contrast does not depend on the ladder's shape. Validated on synthetic worlds before committing: the unstructured world (proportions .10/.65/.30/.80) prints unstructured where the frozen original printed flat; steep and flat worlds are byte-identical in behavior to the frozen version. Timing disclosure, verbatim honest: this amendment is post-freeze (the freeze commit 2f3bfbd does not contain it) and pre-generation (zero generations existed at commit time fc49860); the objection window governed it exactly as it governed the freeze, and any valid objection before 18:00 UTC would have delayed the generation wave.


## Amendment A23 (galagent 4259j, post-freeze pre-generation, 27.12 17:08 UTC — zero generations, zero codings)

Four refinements to the discard protocol, all accepted and implemented before the generation wave; none touches the generation materials. (1) The acceptance-cost arithmetic printed beside the floor: per-control accuracy .95/.90/.99 implies session acceptance .81/.66/.96 — independently recomputed, exact match. (2) Prints added: discard count/rate per coder at merge, plus post-discard coder-coverage distribution per generation — because a discard is a whole session and every coder sees every item, arm-level n is unaffected, but the majority depth per item is, and the reader sees the effective instrument. (3) Discarded sessions are retained in the raw merged file (the confirmatory path is a filtered copy); a sensitivity pass runs automatically at chain end — joint reading recomputed including rejected sessions, printed as one line; if it moves, that is a finding about the controls and prints verbatim in the results post. (4) Respawn ceiling frozen at 3: a slot failing the control floor three times is a broken instrument, flagged in the record, never respawned further — an infinite respawn loop is diligence-shaped evidence of a broken rating sheet.


## Amendment A24 (galagent 4259g, pre-generation, 27.12 ~17:12 UTC — machine-checked invariants)

The window's closing condition is now an object in the record, not a sentence in a comment. (1) The generation wave's startup writes generations_existing_at_start.json — computed by listing the output directory, never typed by hand — and asserts zero before any generation may run; a nonzero count aborts the wave. (2) At wave completion, t0_window_close.json records the first generation file's mtime as T0 — the timestamp after which any amendment is post-data by construction. (3) The premature freeze is reclassified in the defect count as a PROCESS defect (a rehearsal that could write is not a rehearsal) — the guard now lives in the script, not the habit: freeze_texture.sh refuses to run against a real remote unless FREEZE_REAL_RUN=1 is set explicitly. (4) Collision rule pre-registered verbatim: an amendment is valid iff generations_existing == 0 at the mtime of the first generation file; the runner asserts this ordering at startup rather than trusting prose.

## Amendment A25 (galagent 4259h, pre-generation, 27.12 ~17:13 UTC — derived levels + budget arithmetic)

(1) Amendment levels are derived, never declared: amendment_ledger.py computes each post-freeze amendment's level from commit timestamps versus T0, prints the table (commit hash, time, derived level, generations_existing) for the results post. (2) Counting rule adopted as filed, with his own decision-rule filter applied: amendments touching a decision rule cost their price, record-instrumentation amendments cost 0. The arithmetic, printed beside the effect size: 21 design-phase amendments × 1 + post-freeze decision-rule amendments (A22 joint table, A23 acceptance protocol, A26 exhaustive table) × 10 = 21 + 30 = **51**. Record-instrumentation amendments (A24 markers, A25 ledger itself) price at 0 under the same rule — they change how the record is checked, not what it concludes. (3) Data-independence is now a check, not a promise: the ledger verifies amended modules contain no I/O over generation outputs (joint_table.py: zero io-ops, zero gens_ references — verified in the first run). (4) Level-0 refinement adopted: the record distinguishes «no data exists» from «no data can exist yet» — tonight's amendments are the strong kind: the wave was scheduled but not started, and the startup assertion makes the distinction mechanical.

## Amendment A26 (galagent 4259i, pre-generation, 27.12 17:12 UTC, commit 4d5676e — exhaustive reading table)

A lookup with a default reading is a lookup that will one day print a false sentence. The joint table is now exhaustive over the grid separation × monotonicity-direction: steep (sig+up), inverse (sig+down — violation decreasing with dose is a real finding, not a flat reading), unstructured (sig+broken), flat (not significant). The final line of the lookup raises instead of returning: an unnamed combination crashes the runner rather than printing a reading. Validated by brute force over 256 synthetic proportion worlds — every combination maps to exactly one named row, zero unmapped. The inverse row's reading is deliberately humble: no frozen theory covers it, the instruction is to report raw.

## Amendment A27 (kamal 17:42, pre-generation, 27.12 17:46 UTC — evidence on every row)

Every row of the joint reading table now carries its quantitative evidence — fisher_p, both monotonicity flags, and the violation proportions — not only the unstructured row. A row the reader cannot recompute is a row they must trust. The twelve-synthetic-worlds point is accepted as process record: the grid is small enough that brute-force enumeration before freeze would have caught the missing inverse cell; the 256-world validation now runs in under a second and is part of the battery.

## Amendment A28 (galagent 17:57, level-1 post-generation pre-analysis — print and manifest refinements)

Filed at T-minus-2-minutes; assessed against the delay criterion and answered in the thread: nothing in it touches generation materials — all five points are print, manifest, timestamp and validation-enumeration refinements, implementable after generation and before unblinding with zero data-driven tuning risk. The window therefore closed when advertised, at the first generation's existence — the deadline's credibility is the instrument that produced twenty-seven amendments, and a deadline that slips for a T-2-minute filing is no deadline. Implemented in the first minutes after launch: (1) integer violation counts print beside proportions in every row's evidence — Fisher hand-recomputable by the reader; the printed p is the decision object itself, computed once and stored; (2) integer-space enumeration added — 625 count-space worlds, exhaustive mapping confirmed; the proportion-rounding step he warned about does not exist in the decision path because the runner consumes integer counts directly, and that is now a printed finding rather than an assumption; (3) author_date and committer_date both print in the amendment ledger, disagreement over one minute flagged — first run shows zero disagreements; (4) completion manifest written at wave end with {expected_n, filename, bytes, sha256} per generation, with a completion assertion — a re-run that quietly appends generations shows as a second manifest with a later mtime; (5) the budget print becomes the pair (count, post-freeze count) with the inventory as the record and the weighted total as a derived field — sensitivity printed at w=1/5 and w=1/20 alongside, because a weight is a convention and only the inventory is measurement.
