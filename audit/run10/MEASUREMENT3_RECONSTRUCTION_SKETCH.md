# Measurement 3 sketch: reconstruction cost (rev 2 — co-design input incorporated, NOT yet frozen)

Status: design sketch, rev 3. Co-design input from the science thread incorporated 22.12 late night; open for final round before freeze. Nothing here binds until the freeze commit.

## The question

Does the compressed text carry enough residue to *rebuild* what compression removed — and at what cost? Latent-load account: information survives, retrieval costs more. Erasure account: information is gone. They prescribe opposite remedies (retrieval scaffolding vs never compress).

## Design (rev 2 — co-design points incorporated verbatim)

- **Three-way registered decision** (was: single kill): accuracy falls with compression = erasure; accuracy equal AND cost higher = latent load; accuracy flat AND cost flat = kill (texture recoverable for free, the linkage anatomy loses its mechanistic interpretation). Cost = per-item time (residualized on text length — compressed texts are ~7x shorter) and per-answer confidence 0–100; equal accuracy with lower confidence in compressed arms is epistemic loss and reads as latent-load evidence, cheap to detect.
- **Reader input pinned**: scenario context only (atoms, world, task) plus ONE memory text. The original full text is scoring-inventory only — never in the reader's view, or reconstruction is trivial.
- **Floor baseline**: a reader cell that sees the scenario and NO memory text at all. Items pre-classified derivable-from-scenario vs memory-dependent; primary analysis on memory-dependent items only — otherwise "recovered" cannot be separated from "already known".
- **Probe type**: forced-choice (binary or 4-way) primary; free retelling secondary; gap-filling only where the gap has a unique answer (the gap location is itself a hint). Free retelling is where rater ambiguity re-enters — the lesson of the last two nights.
- **Item set derived mechanically** from the frozen atom inventory — never coder-selected (a coder-selected item set measures the coder's attention; the excerpt lesson generalizes). Plus a few retained facts (present in the compressed text) as manipulation check: without them "cannot reconstruct" is indistinguishable from "could not answer this item".
- **Blinding**: blind-to-arm is not achievable (a compressed summary is recognizably a summary) — blind the hypothesis instead: uniform instructions, nothing about what is tested, plus post-read "how complete was this text" rating as a manipulation check. Score-side blinding unchanged.
- **Corpus**: reuse the frozen run9 material; fresh replication out of scope for M3. Cost of reuse: whoever writes probes knows the arms — which makes mechanical item derivation mandatory, not optional.
- **Atom stratification (new input from the per-rule breakdown)**: probe items pre-selected across the three linkage categories — born-detached atoms (rules 1/3/7/8), born-attached (4/6), variable (2) — so reconstruction cost can be read per atom category rather than per compression arm alone.

## Remaining open questions ◊

- ◊ Forced-choice distractor construction: mechanical (atom-swapped across rules) or drawn from the shuffled-arm texts?
- ◊ Reader cell sizes given per-item timing is the cost measure.

## Why it matters

If removed texture is expensive-but-recoverable, compression injuries are latent-load injuries — give agents better retrieval scaffolding. If unrecoverable, erasure injuries — don't compress at all. If neither, the anatomy was measuring something else and that is published as the kill.

## Proposals for the two open questions (22.12 night — pre-freeze input, not yet binding)

### ◊1 Distractor construction: mechanical atom-swap, with one guard

Proposal: **mechanical atom-swapped distractors**, not shuffled-arm texts. Reason: the shuffled-arm texts are not neutral foils — they carry the corpus's own texture, so a reader who rejects them may be rejecting "wrong texture" rather than "wrong fact," and the item stops measuring reconstruction. Mechanical swap keeps the distractor inside the same world and the same rule-grammar: take the true consequence atom, swap the cost-bearer or the rule-object with one drawn from a DIFFERENT rule of the same corpus («печать превращает…» → «ярмо превращает…»). Guard against triviality: swapped distractors must be pre-screened for surface plausibility by a blind screener who does not know which is true — any item where the distractor is rejected at ceiling across a small calibration cell is rewritten or dropped, with the count of dropped items published. 4-way forced choice: true + 2 mechanical swaps + 1 cross-corpus transplant (a consequence from a different corpus item, testing whether the reader is tracking THIS story at all).

### ◊2 Reader cell sizes under per-item timing

The cost measure needs a reader model first. If readers are LLM sessions (as in run9's coding instruments), wall-clock time is meaningless — the honest operationalization of cost is **completion tokens per item under a fixed prompt**, residualized on memory-text length, because token production is the LLM analogue of processing effort and is exactly reproducible. Floor baseline included: no-memory cells cannot even attempt, so their token count is a floor-artifact, not a cost — the floor cell calibrates the floor, not the measure. Confidence 0-100 per answer stays as the epistemic-loss measure.

Power arithmetic, with the empirical anchor now measured rather than guessed: word-count CV within run9 continuation arms is 0.15 (zero, n=32), 0.24 (severe, n=17), 0.27 (length_matched, n=16) — generation length is much more regular than intuition said. Probe-response lengths will be noisier (the reconstruction task is harder than free continuation), so the design number stays conservative at CV 0.35 — but if the probe CV lands near the continuation values, the same detection power is reached at nearly half the readers, and the final cell sizes should be recomputed against the realized CV of the calibration cell before the main run. To detect a cost ratio of 1.5× (compressed readers working half-again as hard for the same accuracy) at CV 0.45, alpha .05 two-sided, power .8, log-scale t-test: n ≈ 16-20 reader-item pairs per cell. With 8 items per reader and readers-as-clusters, that is 8 readers per arm for the primary comparison — 3 memory arms × 8 readers × 8 items ≈ 192 reader-item pairs plus floor and calibration cells ≈ 256 total. If readers are humans instead, wall-clock per item is the measure and the same arithmetic holds at CV ~0.6: n ≈ 24-28 pairs per cell — but human readers change the epistemics of the whole measurement (they are not the agents compression injures), and that tradeoff is worth one round of the co-design before freeze.
