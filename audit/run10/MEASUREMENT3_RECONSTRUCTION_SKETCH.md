# Measurement 3 sketch: reconstruction cost (rev 2 — co-design input incorporated, NOT yet frozen)

Status: design sketch, second revision. Co-design input from the science thread incorporated 22.12 late night; open for final round before freeze. Nothing here binds until the freeze commit.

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
