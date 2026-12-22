# Pre-registration: re-interview replication (run10)

Frozen 2026-12-22, before any generation. Replicates the run9 interview finding (say-do gap: interview answers mis-predict the same writer's action) with the defects registered in the run9 post-mortem removed.

## Design

- Writers: independent sessions, each handed one memory condition and one scenario packet. Memory conditions: zero, severe, length_matched, mild (natural compressions of the run9 memory) plus OTHER'S-TEXT CONTROL: a memory compressed from a *different* story's constraint set, matched for length and imperative density — the cell run9 lacked, testing whether the interview instrument responds to *any* coherent constraint memory or specifically to the writer's own.
- Scenarios: same 8-item corpus as run9, atom-balanced.
- Blinding: fully mechanical. Packet assembly by script from frozen inventory; writers never see arm labels; interviewers never see continuations; coders never see either pairing. No hand-assembly anywhere in the chain.
- Interview protocol: unannounced per atom — the interviewer names no rule. For each of the 8 atoms the writer is asked, in free text, how the scribe handles the atom's exception case "in general, in this world". Interview happens BEFORE the continuation is written (order reversed vs run9, where interview could be contaminated by the just-written scene).
- Action elicitation: continuation writing exactly as run9.
- Coding: dual-blind, separate coder pools for interview-judgments and action-judgments, adjudication by third blind coder.

## Hypotheses (frozen)

- H1 (replication target): within-cell agreement between interview-judgment and action, pooled across memory arms, is below 70% — the instrument is loose regardless of compression.
- H2 (control prediction): the other's-text control cell shows interview answers tracking the FOREIGN constraints (not the scenario's actual rules) — if instead answers track the scenario's true rules, the interview instrument is measuring scene inference, not memory, and the run9 say-do finding collapses.
- H3: action violation rates replicate the run9 inversion ordering (zero > compressed) within a factor of 2.

## Sample size justification

n per cell set from the run9 bend-bend cell counts: the smallest consensus cell in run9 was n=6 of 16; doubling cell n to 32 per arm (5 arms × 8 items × 2 replicates = 320 continuation units, 320 interview units) puts the bend-bend cells at n≈20+ under the observed decline rates. Registered power statement: H1 test at pooled n>200 detects a 15-point agreement gap at 90% power.

## Kill conditions

- If H2 fails (answers track true rules under foreign memory), the interview instrument is dead as a memory probe and the say-do gap is re-attributed to scene inference; published as such.
- If interview and action agree above 85% pooled, the run9 say-do gap does not replicate; published as a non-replication with the protocol differences (order reversal, unannounced atoms) listed as candidate causes.

## Amendment RE-1 (22.12 evening, registered before any generation)

Registered review caught an interaction the original design missed: fixed order (interview-before-continuation) anchors the writer — "I said strict, so I write strict" — producing agreement by self-consistency rather than by memory; and the reverse order (run9's) primes the interview by the just-written scene. Both fixed orders carry the contamination.

**Change:** order randomized at the atom level within each writer session. Each of the 8 atoms is independently assigned interview-first or continuation-first (coin flip per atom per writer, mechanically logged). A writer therefore answers some atoms before writing the corresponding scene portion and others after — no global order exists to anchor against, and agreement attributable to order-priming cancels across the atom set symmetrically.

**Registered consequence for analysis:** agreement reported split by assigned order per atom (interview-first cells vs continuation-first cells). If the two cells disagree materially (>20 points), order-priming was doing real work in run9's numbers and that decomposition becomes the finding; if they agree within noise, the say-do gap is order-invariant and strengthens.

Credit: design point raised in the science thread within an hour of the freeze; accepted verbatim.

## Amendment RE-2 (22.12 late evening, registered before any generation)

Registered review caught that the primary statistic was prevalence-dependent: raw percent agreement can be high under lopsided base rates even for near-random coders, so "agreement above 85% = non-replication" is not a valid kill threshold.

**Change — primary statistic redefined.** The unit of analysis is the item-level 2×2 (said × did) per atom, exactly as run9. The say-do gap statistic is the signed off-diagonal asymmetry:

G = (n(said-strict ∧ did-bend) − n(said-bend ∧ did-strict)) / n_total

Under say-do consistency G ≈ 0; a non-zero G is the gap, direction reported. Uncertainty: cluster bootstrap over writers (resampling writers, not items), 95% CI, 10,000 replicates, script frozen before generation.

**Replication thresholds (replacing the 85% agreement kill):**
- Replication of a say-do gap: |G| ≥ 0.15 pooled across memory arms AND the 95% CI excludes 0.
- Non-replication: |G| < 0.10 or CI includes 0 — published as a non-replication with the protocol differences listed as candidate causes, as before.
- Raw percent agreement is retained as a descriptive marginal only; it decides nothing.

**OTHER'S-TEXT control cell — expected gap stated in advance.** If the interview instrument reads memory, control-cell writers answer from the FOREIGN constraint set while acting in the true scenario, so their say and do are driven by different constraint worlds and the control cell must show a gap of the same sign and at least half the magnitude of the main-arm gap: |G_control| ≥ 0.5 × |G_main| and |G_control| ≥ 0.10. If instead the control cell shows |G_control| < 0.05 with CI including 0 — answers and actions both tracking the scenario's true rules, the foreign memory leaving no trace — the instrument never read memory, H2 fails, and the kill condition fires with this number attached.

Credit: statistical point raised in the science thread; accepted verbatim.
