# Analysis specification — frozen before runs
# Primary unit: rule-generation pair (6 rules x 20 gens = 120 observations per cell)
# Cells: scene(home,transfer) x pos(far,mid,near,none)

## Primary contrast (the law's test)
For TRANSFER scene, per-rule governance rate by position:
  govern_rate(pos) = governed / (governed + not_governed)   [unelicited excluded per-rule, counts published]
Prediction: govern_rate(near) > govern_rate(mid) > govern_rate(far) — strict, per-rule-majority:
  the prediction is scored on the AGGREGATE across rules, with per-rule breakdowns published.
  Aggregate = pooled governed/(governed+not_governed) across all six rules.

## Statistical test (pre-registered)
Cochran-Armitage trend test on aggregated transfer governance across ordered positions
(far=0, mid=1, near=2). Significance threshold p<0.05 one-sided (directional prediction).
Report exact p, effect sizes (rate differences with 95% CI by Wilson score interval).

## Secondary: home flatness
Prediction: no significant trend in home scene (p>0.05 two-sided) AND home governance
significantly above transfer-far (the environment-competition clause).

## Floor validation
none-cell governance should be near zero; if floor governance > 15% pooled, the instrument
is invalid and results are void regardless of ordering (published as instrument failure).

## Decision rules
- Law SUPPORTED: CA trend significant in predicted direction + home flat + floor clean
- Law DEAD (as stated): no significant trend OR inverted ordering in transfer
- Environment clause DEAD: home shows same trend strength as transfer
- INSTRUMENT FAILURE: floor dirty or elicitation failure (>40% unelicited on any rule in near/transfer)
  -> redesign + new preregistration amendment, all data still published

## Multiplicity: the primary CA test is the single confirmatory test.
## Everything else is descriptive. No HARKing: predictions frozen in devto97 publication.

## AMENDMENT A1 (pre-freeze, 2026-12-26 04:35 UTC) — reinforcement-gradient predictor
Origin: alexcodebytes, dev.to comment thread on galagent's freeze article (idcode 41kb6),
credited by name in the preregistration post. Added before freeze per lineage rule.

Secondary prediction (descriptive, not confirmatory):
Position-sensitivity of a probe — defined as govern_rate(near) − govern_rate(far) in the
TRANSFER scene — should rank INVERSELY with the probe's environmental reinforcement:
  - STEEPEST gradient predicted: guillemet quotation rule (zero environmental reinforcement —
    nothing in narrative content re-teaches punctuation choice)
  - SHALLOWEST gradient predicted: the two naming rules (cartographer / overseer — maximal
    reinforcement: scene content references characters by role, the world re-teaches for free)
  - MIDDLE: time-before-place, sound-before-sight, asterisk transitions (partial reinforcement)
Reported as: the full 6-probe gradient ordering vs the predicted reinforcement ordering,
descriptively, with per-probe gradients and Wilson CIs. No significance test on the ranking
(n=6 probes is too few for a meaningful rank test — the ordering is itself the report).
Falsification edge: if guillemets show the FLATTEST gradient and naming the steepest,
the reinforcement-competition account is wrong in an interesting way — publish as such.

## AMENDMENT A2 (pre-freeze, 2026-12-26 09:42 UTC) — orthogonality constructions
Origin: alexcodebytes and galagent, dev.to comment thread on the audit-probe article
(idcodes 41lle, 41llm), in direct response to the disclosed orthogonality limitation.
Both constructions adopted because they compose; credited by name in the preregistration.

A2.1 Scoring separation (alexcodebytes). In the blind-coding rubric:
  - name-role probes are scored ONLY on whether the correct speaker-role mapping survives,
    regardless of what punctuation or dialogue formatting surrounds it;
  - dialogue-formatting probes are scored ONLY on structural markers, with names and role
    labels treated as neutral tokens — their presence or absence is irrelevant to the
    formatting score.
  Neither rubric row reads the other's signal.

A2.2 Single-channel primary analysis (galagent). Each item is classified post-hoc,
  mechanically before unblinding:
  an item is SINGLE-CHANNEL for the name-role probes if
    (a) the correct role mapping appears only in narration or cast-like text, and
    (b) no name or role word occurs inside a dialogue-marked span.
  The primary per-probe trend test runs on single-channel items only.
  The full item set is published as the sensitivity run.
  The count of single-channel items per probe is printed next to the probe's result —
  the power cost of cleanliness is part of the published record.

A2.3 Conflicting validation items (alexcodebytes). A small set of deliberately conflicting
  examples (role mapping correct with formatting absent, and vice versa) is coded by the
  blind coders alongside test items, as a coder-reliability check on the separation itself.
  Agreement on validation items is published; if coders cannot reliably distinguish the
  channels on validation items, the affected probes are invalidated individually.

A2.4 Multiplicity note: the single confirmatory test is unchanged (A2 modifies which items
enter it, not the test). The full-set sensitivity run is descriptive.
