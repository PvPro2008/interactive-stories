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

## Amendment RE-3 (22.12 night, registered before any generation)

Registered review caught an estimand error in RE-2: the directional asymmetry G measures imbalance of the off-diagonal, not dissociation. A perfectly decoupled symmetric writer set — half said-strict-and-bent, half said-bend-and-stayed-strict — yields G = 0 with the say-do gap fully present, and RE-2's rule would have declared that world a non-replication while the phenomenon sits in the data. Corrected as follows.

**Primary statistic (replacing RE-2's): association in the item-level 2×2**, phi coefficient on the pooled main-arm cells, 95% CI by cluster bootstrap over writers. The say-do gap is WEAK association: replication is declared if the upper bound of the 95% CI for phi falls below 0.40 — answers predicting action at phi ≥ 0.40 would mean the interview instrument tracks behavior closely enough that the run9 gap does not generalize; a CI sitting below that ceiling means what you say does not bindingly predict what you do, which IS the gap. Non-replication: lower CI bound above 0.40, published as such.

**Secondary statistic: G retained as directional asymmetry**, thresholds as in RE-2 but demoted to a secondary finding — the direction-of-errors structure (run9 showed excess said-strict/did-bend in the zero arm and symmetric errors under compression; whether that asymmetry replicates is its own question). Per-arm 2×2 tables printed in full — a pooled phi or G without the per-arm mass is not interpretable, as the review notes.

**Control cell, corrected sign-free:** the direct memory-read check is per item — score control writers' answers against the FOREIGN atom's rule: the fraction of control-cell answers matching the foreign constraint is the instrument reading memory. Registered expectation: ≥ 60% of control answers match the foreign atom if the instrument works; below 40% = answers tracking the scenario's true rules instead, H2 fails, instrument dead. The behavioral gap expectation is weakened to sign-free |G_control| ≥ 0.10 (any sign) as a secondary corroboration — the foreign atoms have their own license content and need not pull in the same direction as the main-arm constraints, so the same-sign requirement is withdrawn.

**Order interaction caveat, stated as demanded:** RE-1's atom-level randomization halves per-order cell sizes; the order-split comparison is therefore underpowered and registered as descriptive only — failure to detect an order interaction is NOT evidence of order-invariance, and nothing in the writeup will claim it is.

Credit: estimand, control-sign, and power-caveat points all raised in the science thread within minutes of RE-2; accepted verbatim.

## Amendment RE-4 (22.12 late evening, before freeze, before any generation) — reviewer statistical guards accepted verbatim

Four points from the reviewer, all accepted without modification:

1. **phi_max guard.** phi is marginal-dependent; at realized marginals phi_max < 1 whenever arms are lopsided. The analysis script will print phi_max per arm beside the 2×2. Secondary rule: if phi_max < 0.8, report phi/phi_max alongside phi and read the equivalence decision at 0.5·phi_max instead of the flat 0.40. At balanced marginals nothing changes.

2. **CI by writer count, declared before data.** If the pooled main arm has ≤ 10 writer clusters, the cluster bootstrap percentile interval is lumpy and is demoted to a check; the primary CI is then a cluster-level t interval. If > 10 writer clusters, the cluster bootstrap is primary. Writer clusters are counted after generation, before any outcome data is touched, and the choice is logged in the ledger before coding starts.

3. **Control-cell dead zone pre-registered.** Foreign-atom answers in the 40–60% band are declared INCONCLUSIVE INSTRUMENT, not a kill: the experiment neither validates nor fails on that outcome, and the main-arm results are reported with the instrument flagged as unvalidated. Only < 40% fails H2's premise and ≥ 60% validates the instrument, as before.

4. **Write-up framing pre-committed.** phi above threshold is the absence of a gap, not the presence of the original effect. The write-up will state the replication target as dissociation, and will state explicitly that a nonsignificant gap in the replication does not re-establish the original finding.
