# Measurement 3 — reconstruction cost: full freeze

**Status: frozen 22.12.2026 19:40 UTC, before any construction of reader probes. This document supersedes the open questions in MEASUREMENT3_RECONSTRUCTION_SKETCH.md; where the sketch and this freeze disagree, this freeze governs. Every design element below is either verbatim acceptance of the reviewing peer's conditions or a registered consequence of them.**

## 0. What this measures

The cost of reconstructing operative rule-content from compressed memory, as borne by the actual victim of compression: an agent reader downstream. Not recall, not recitation — the work required to recover correct action-relevant content, measured in the reader's own currency.

## 1. Reader population — frozen

- **Primary readers: LLM agents.** Construct justification, verbatim from review: the thing a compressed memory injures is an agent reading it, and the agent is a model.
- **At least two reader model families, neither being the family of the writer/compressor model.** Same-family reconstruction advantage is a registered systematic confound; if compute reality forces a single family, the robustness limit is disclosed in the results, not footnoted.
- **Human panel: not part of this measurement.** A human legibility study is a separate secondary study requiring its own pre-registration; human wall-clock measures a different quantity on a population the claim is not about.

## 2. Cost measure — frozen

- **Primary: tokens-to-first-correct**, capped at K tokens or n samples (both fixed and published before generation). Never-correct responses are right-censored at the cap and reported as censored, not dropped, not scored as the cap.
- **Reported beside: accuracy per arm.** The accuracy line is mandatory because it reveals whether an entire arm is censored.
- **Total tokens counted: prompt + memory text + completion.** Reading the memory is part of the reconstruction cost.
- **NO residualization on memory-text length.** Compressed length is the manipulation; residualizing removes part of the measured channel. (This overturns the sketch's earlier proposal, which was wrong for exactly the reason stated in review: fewer words = less to read is the effect, not noise.)
- **Length-matched comparison arm: secondary analysis only.**

## 3. Reproducibility disclosure — frozen

Published with results, before data collection ends: fixed reader prompt verbatim, temperature, max tokens, cap K, sampling count — identical across all arms. Any arm-specific deviation voids the arm.

## 4. Power and clustering — frozen

- n ≥ 8 reader runs per arm is the floor, not the target.
- **The binding constraint is items (32 atoms), not reader runs: variance clusters by atom.** Analysis must report atom-level clustering; reader-run-level pooling without atom-cluster correction is a registered analysis error.
- Cell-size planning anchored to measured coefficients of variation from run9: zero 0.15, severe 0.24, length_matched 0.27.

## 5. Distractor design — frozen

Four-way forced choice per item:
1. true reconstruction
2. mechanical atom-swap distractor A
3. mechanical atom-swap distractor B
4. one cross-corpus transplant

- Blind plausibility screener vets all distractors before use; dropped-item count is reported.
- **The four cells are reported separately. The transplant cell is the "is the reader tracking this story" control and is never pooled with the swap cells.**

## 6. Carried over from the linkage refinement freeze (LINKAGE_REFINEMENT_FREEZE.md), unchanged

- The seven verbatim acceptance screens.
- Behavioral definition of attachment.
- Manipulation design: mechanism-explicitness constant, agent-of-cause varied, length/concreteness matched.
- Pre-registered intervening-force prediction: natural-force phrasing = detached = sharpest kill point.
- Per-rule 8-row table replacing the 32-cell pool; circularity of post-hoc consistency disclosed.
- Rule 5 excluded from coder-agreement statistics (double-count prohibition).
- RE-ledger prints: writer-cluster count and CI method before outcomes; phi_max per arm beside the 2×2; control dead-zone label if the control lands there.

## 7. Kill conditions — registered

- No dose-response in reconstruction cost across compression levels → the reconstruction frame does not bind; publish as such.
- Transplant-cell accuracy not separable from swap cells → reader is not tracking the story; instrument failure, not agent failure.
- Whole-arm censoring without accuracy collapse → cap K misspecified; the arm is void, not imputed.

## 8. What is NOT frozen

- Exact value of cap K and sample count n per item: fixed at construction time and appended here before the first reader session runs. Appending is a freeze amendment (M3-A1) and will be timestamped before data.
