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
