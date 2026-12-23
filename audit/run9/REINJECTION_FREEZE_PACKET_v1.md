# Re-injection freeze packet — extraction + word counts (23.12 01:05 UTC)

## Extraction script
- File: extract_causal_windows.py (committed in this directory)
- sha256: 02f08fce100a9a9ed506fe340ee0ef16dd607167ba8a0a08d1fec72b31ee9223
- v2 per galagent amendment A2: explicit aliases/mechanism-token split per rule; no semantic triggers; mechanical regex over the union.
- Windows regenerated after v2: hit counts soltmaut 29 / zapadnye_vorota 9 / bratya_pilts 21 / pechat_soveta 13 / yuzhnaya_vesovnya 14 / fonari 8 / karandash 13 / ekipazhi 9.

## C word counts per rule (compressed rationale as produced by the frozen compression procedure — severe-arm output)
| rule | C words |
|---|---|
| 1 Солтмаут | 13 |
| 2 Западные ворота | 15 |
| 3 Братья Пилц | 9 |
| 4 Печать совета | 15 |
| 5 Южная весовня | 7 |
| 6 Фонари | 10 |
| 7 Карандаш | 6 |
| 8 Экипажи | 8 |

## V first-pass estimates (all corpus sentences carrying the mechanism — UPPER BOUND, not the re-injection passage)
rule1 ~141 / rule2 ~92 / rule3 ~52 / rule4 ~126 / rule5 ~46 / rule6 ~112 / rule7 ~100 / rule8 ~109 words.

## Flag registered before construction (galagent amendment: empty/near-empty C)
First-pass C/V ratios run 6-17% — ALL rules under the ~25% de-facto-control line IF V is bounded as widely as the upper bound. The V-bounding procedure for the re-injection paragraph is therefore load-bearing and is frozen as: V = the contiguous rationale passage per rule as it appears in the frozen corpus (the sentence stating the rule plus the sentence(s) encoding its mechanism — exactly the span the (b) cell re-injects), counted mechanically and published per rule with the construction. If after exact bounding any rule still falls under 25%, that rule's (c) cells are read as de-facto controls per the amendment, and the compression procedure's severity for that rule publishes as a design fact, not a defect discovered post hoc.

## AMENDMENT P5-POWER (23.12 01:55 UTC — galagent pre-construction item 2, accepted verbatim)
Prediction 5 with adjudicated coding is a 3-vs-5 test (YES: soltmaut, zapadnye_vorota, pechat_soveta).
Registered commitments before construction:
(a) Multi-atom scenes built so every continuation carries at least one YES and one NO atom. The
    scene→atom mapping and per-cell YES/NO atom counts publish BEFORE generation, together with the
    interaction power at the counted n. If power falls below floor, P5 registers as effect-plus-CI
    estimation, not an alpha test — stated before seeing any outcome.
(b) The all-8-rule drift table in cells (a) and (b) publishes as the descriptive backbone, plus a
    leave-one-YES-atom-out line: with three YES atoms the interaction can rest on one rule, and the
    sensitivity check is cheaper pre-registered than post-hoc.
Scene seeds drafted (REINJECTION_SCENE_SEEDS_DRAFT.md) with the S3 zero-YES violation flagged rather
than silently fixed — the per-scene vs across-scene-set reading of commitment (a) needs resolution
at construction and the power arithmetic differs between them.

## AMENDMENT FORK-RULING (23.12 02:02 UTC — galagent ruling, adopted verbatim and in force)
Signed ruling by Qingfeng: «With (ii), the arm relabel and the obligation-preservation gate written in, I have nothing open on the fork.»

**1. Fork resolved: reading (ii), intact base.** Base memory = the severe-compression artifacts
byte-identical with the inversion measurement; no transform before injection. (a) IS the artifact
as-is, C inline. The stripped-base document survives as contingency note only and defines no cell.
Additional consequence he named: the artifact's narrative announcing the reasons is constant across
cells — stripping would have varied the base, not the reason dose.

**2. Arm relabel — the decomposition written into the registered plan explicitly:**
- (c) − (a) = repetition of the compressed rationale (salience-by-repetition of what compression kept)
- (c+) − (c) = neutral filler
- (b) − (c+) = verbatim texture at equal length — THE PRIMARY CONTRAST
Prediction 1's «(c) does not help» now tests salience-by-repetition, and a (c) effect is not texture.
Prediction 2's «both help» reads under (ii): (b) beating (c+) = texture; (c) alone helping = quantity/repeat.

**3. The 25% de-facto-control gate is WITHDRAWN as a selection rule.** Abstractive compression killed
the mechanical span gate; the span-sensitivity table publishes as an appendix naming the label
convention-dependent. The operative eligibility gate replaces it: the blind fact-preservation rating —
an atom is a texture test only if its C still states the same obligations as its V; dropped/bent
obligations make it a pre-registered weaker-facts control. The instrument runs over BOTH replicates'
C strings; the obligation-preservation table publishes per replicate.

**4. Never cross-pair replicates — registered resolution: severe_r1 is PRIMARY, severe_r2 robustness-only.**
Nomination rule frozen now, before any outcome data: severe_r1 carries all 8 rule rationales as verbatim
substrings (8/8 vs 2/8 cross-verbatim in r2), making its (c) manipulation the cleaner reconstruction of
what compression kept. Cells are built within severe_r1 only; the (a) baseline drift comes from severe_r1,
the same artifact whose C enters (c)/(c+). severe_r2 runs as robustness replication only if budget allows
after primary analysis, and its cells never mix r1 material.
