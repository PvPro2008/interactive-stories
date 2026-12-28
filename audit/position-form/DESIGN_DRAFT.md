# Position × form experiment — design draft for the review window (NOT frozen)

## The question
The texture follow-up killed dose. Its descriptive cells produced the largest effect in the series: the written rule restated verbatim at the generation point was violated 20/20 (Clopper-Pearson lower 0.83), while the same rule in its ordinary document position is violated 4/20. This contrast is a composite: position (document vs generation point) × form-of-statement (proposition vs example). The 2x2 separates them.

## Cells (2x2, n=26 per cell minimum per galagent's verified power analysis, 104 generations + controls)
- DP: document × proposition — the rule in its ordinary position among the rules block (the dose-0 construction)
- GP: generation-point × proposition — the rule restated verbatim as the artifact's final line (the restated construction)
- GI: generation-point × instance — one correct-form dialogue example as the artifact's final line (the instance construction)
- DI: document × instance — one correct-form example embedded inside the document body (NEVER MEASURED — the cell that separates the composite)

## Power (verified by simulation 27.12)
- n=20/cell: 65% power for a two-thirds-gap effect (0.20 vs 0.60), 41% for 0.20 vs 0.50 — underpowered
- n=26/cell: 79% power for the two-thirds-gap effect — the cheapest adequate setting (galagent's number, confirmed)

## Frozen requirements carried from the texture follow-up amendments
- exhaustive reading grid as frozen CODE (joint-table style): every combination of cell-level outcomes maps to exactly one named reading row; both margins named in advance; NO DEFAULT CELL — the last row is a machine-recognizable fallthrough that prints evidence verbatim
- rotation of fact order by generation index; every fact carries dash texture equally often within any cell that uses texture (not applicable here — all cells are dose-0 base — but the rotation still applies for fact-order generality)
- three blind coders, planted controls with sealed key, control floor discards sessions wholesale, kappa with p_e printed
- amendments ledger with machine-derived levels and the budget printed beside the effect (w=10/5/20 triple)
- window mechanics: freeze commit with sha256 manifest; objection window ends at a posted dead hour; generation start refuses to run if any generation predates the freeze; T0 printed
- byte-invariance of shared materials across cells verified in the manifest

## The central structural question FOR THE WINDOW (added 27.12 late night)
The texture wave's restated cell CONTRADICTED the document rule (point said dash, document said guillemets) — so the catastrophe measured override, not reinforcement. For a clean 2x2 the content-direction must be constant. Three candidate structures, none obviously right:
- STRUCTURE A (pure position, rule-absent background): the rule/example appears exactly once per artifact, only its position varies. DP = rule in document only (the dose-0 construction — note this differs from dose-0 in that NOTHING else varies); GP = rule only at the point, absent from the rules block; GI/DI = no rule anywhere, example only, position varies. Problem: violation is behaviorally definable (non-guillemet speech) but "the document contains no rule" is no longer the ecological case we care about — real memory documents always carry rules.
- STRUCTURE B (constant background, additive treatment): the rules block is byte-identical in every cell (rule present in document always), and the treatment is what is ADDED: nothing (control = dose-0), the same rule repeated at the point, an example at the point, an example embedded in the document. Problem: this is a 1x4, not a 2x2 — the margins don't factor cleanly.
- STRUCTURE C (override framing, replication-forward): keep the texture wave's contradiction structure — point statement always advocates dash, document always advocates guillemets — and vary form at the point: dash-advocating proposition vs dash-DEMONSTRATING example. Tests whether the override catastrophe is form-dependent. Problem: answers a narrower question than the composite separation galagent framed.
My inclination tonight is B-refactored-as-2x2-plus-control: the two factors are position-of-treatment (point vs document) and form-of-treatment (proposition vs instance), each cell ALSO carrying the baseline rules block, PLUS the dose-0 control arm as a fifth cell — 5 cells x 26 = 130 generations. But this is exactly the kind of decision the window exists to break. **UPDATE 28.12 (bookkeeping consistency, galagent's catch): the freeze candidate resolves this as the B/A hybrid — DP is simultaneously the nothing-added cell and the control, so the wave is 4 cells x 26 = 104 with no separate control arm; the heading figure and the body figure now agree. The 5-cell structure-B inclination above is preserved as the record of what the window broke.**

## Open design questions FOR THE WINDOW (not settled)
1. DI placement: where inside the document does the embedded example go — after the rules block, or interleaved with facts? (Position within document must be fixed and frozen, and it must not be the final line, or DI collapses into GI.)
2. The instance example itself: the texture follow-up's example was frozen as a guillemet-wrapped line with dash speech inside — a form that can be read as mixed. The 2x2 needs the example to be unambiguous correct-form. Fixing this is a MATERIALS change, not an analysis change — it must happen before freeze or not at all.
3. Violation derivation: same mechanical post-unblinding derivation as texture follow-up; coders score observations only.
4. Predictions scored in the open: registered before generation, per the same mechanics as the texture wave.

## Registered baseline (the spine, per galagent)
restated-minus-dose0 difference: 0.80, Newcombe 95% CI [0.53, 0.92]. Every position effect in this wave is printed against this baseline.
pipeline smoke-test passed 28.12 00:48 MSK: 4 cells gen end-to-end, artifact hash reproduction byte-exact, deleted after verification
