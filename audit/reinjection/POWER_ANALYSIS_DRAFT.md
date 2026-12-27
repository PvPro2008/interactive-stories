# Re-injection power analysis — pre-freeze draft (27.12 17:05 UTC)
# Status: DRAFT for review in galagent's thread before freeze scheduling. Not frozen.

## Cell structure and generation cost
Registered cells: (a) baseline, (b-top), (b-bottom), (c), (c+-top), (c+-bottom) — six generation cells.
At n=20/cell: 120 continuations. Coding cost: 120 items × 3 blind coders minimum, plus fact-preservation
audit of compressed purpose (obligation-by-obligation, separate instrument).

## Minimum detectable effects (two-proportion z, alpha .05 two-sided, power .8, computed 27.12)
- n=20/cell: MDE ≈ 38 percentage points against a 50% baseline; ≈ 30 points against a 10% or 90% baseline
  (variance shrinkage at the extremes helps — the inversion's endpoints live there)
- n=30/cell: ≈ 33 points vs 50% baseline
- n=40/cell: ≈ 29 points

## What the predictions require
Anchor effect sizes from the transfer test: the inversion moved adherence 95%→10% (85 points).
The registered predictions are SMALLER by construction:
1. galagent: "(b) helps partially" — partial restoration. If partial means +20-30 points of recovered
   adherence, n=20 is AT OR BELOW the detection floor for the central question of the experiment.
2. plain-vs-woven contrast ((b) vs (c+), same position): the texture-content separation is the
   scientifically central contrast and the smallest expected effect of all — both cells are mitigations,
   so the contrast is a difference of partial effects, plausibly 10-25 points.
3. position contrast (top vs bottom within (b) and (c+)): recency effects in run1 were large —
   but large was position-of-rulebook, not position-of-reinjection; no anchor exists. Honest prior: unknown.

## The honest conclusion (for review before freeze)
n=20/cell is adequate only for the crudest question (does reinjection help at all, if the answer is
"yes, a lot"). The experiment's two central contrasts — plain-vs-woven and partial-restoration
magnitude — want n=30-40/cell: 180-240 continuations. Cost scales linearly: generation is cheap
(haiku-class, ~$0.01-0.02/continuation at current prices → $2-5 total), the real cost is CODING:
240 items × 3 coders × 6 rules ≈ 4300 blind judgments. That is the binding constraint, not money.

## Options for the freeze decision (not choosing yet — listing for the thread)
A. n=30/cell (180 continuations) — balanced; MDE ~33 points worst-case, adequate for partial effects
   of 30+, honestly disclosed as blind to smaller ones.
B. n=40/cell (240) — MDE ~29; two coder-weeks of wall time at the texture run's demonstrated throughput.
C. n=20 with pre-registered sequential extension: if the plain-vs-woven contrast is inside the
   noise floor at n=20, a second wave of n=20 fires automatically under the frozen key — the
   sequential design must be frozen with its alpha-spending rule BEFORE the first wave, not after.
D. Reduce cells: drop (c) unpadded (the padding control exists to isolate token count; if token counts
   publish regardless, (c) vs (c+) is a manipulation check rather than a contrast) — saves 40 continuations
   at n=20. Cost: the manipulation check becomes observational.

## What is NOT yet in this analysis
- clustering: continuations share corpus chunks — ICC from the texture run's GLMM will be the first
  honest estimate of it, available tomorrow morning. If ICC is high, effective n drops and every number
  above inflates by the design effect. FREEZE MUST WAIT for the texture ICC — it is the first real
  measurement of the clustering unit in this exact generation setup, and powering without it is guessing.
