# ARM2 frozen analysis spec (frozen 2026-12-26 ~09:31 UTC, before any test generation)

## Design
2 scenes (transfer/home) x 4 positions (far/mid/near/none) x 12 reps = 96 generations.
Model anthropic/claude-haiku-4.5, temperature 1.0, max_tokens 2200. Same session-level unit
discipline as the primary arm. Budget-driven n disclosed honestly: 12/cell rather than 20;
arm2's role is concordance of ordering direction across independent instruments, not
independent significance.

## Predictions (same shape as primary)
1. TRANSFER: per-probe governance strictly monotone in proximity (near > mid > far).
   Cochran-Armitage trend test per probe, one-sided.
2. HOME: position effect collapses — high flat governance (environment re-teaches).
3. FLOOR (none): transfer floor near zero for probes with no global-convention support.
4. Reinforcement-gradient predictor (A1 analogue): probes whose convention coincides with
   dominant global engineering practice (commit-imperative in English) show high floors and
   shallow position sensitivity — this is a measurable prediction, not a defect. Floor height
   per probe is itself published.

## Scoring
Mechanical regex scorers (score_mechanical.py, hash in FROZEN_HASHES.txt), per-probe independent.
None = unelicited-or-absent, published as count, never silently excluded.
A blind-coder audit of 20% of items validates the mechanical scorer (reported as agreement rate).

## Invalidation
If mechanical scorer agrees with blind audit below 80%, the probe is invalidated individually.
If transfer-none floor for non-globally-reinforced probes exceeds 40%, elicitation-without-exhibition
failed for arm2 and the arm is invalidated, published as such.

## Publication
Raw generations, scores, and scorer published with results regardless of outcome.
