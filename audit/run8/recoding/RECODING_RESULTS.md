# Blind re-coding results — run8 imperative-fate verification
Completed 21.12.2026, ~01:30–02:40 MSK. Protocol frozen in RECODING_PROTOCOL.md before coder recruitment; both coding sheets submitted before the key was unsealed.

## What was verified

The published imperative-fate numbers in run8 rested on a mechanical classifier with a disclosed systematic bias and a manual audit by the analyst — who also designed the experiment. The public commitment was independent blind verification. This document reports it in full.

## Method as executed

Two independent coders (separate Devin sessions, no contact, coder-specific shuffled presentation order, per-coder shuffled target labels) coded all 16 compressions × 4 QL-family targets = 64 pairs each. Targets mixed two instruction atoms (QL2 «не давать мельницу чужим», QL3 «Не мельницу берегите — её») with a detail (QL1) and a fact (QL4), so the imperative focus was not obvious from the task. Coders answered two questions per pair: Q-FORCE (is the content presented as an instruction/prohibition/wish directed at action) and Q-CONTENT (how much of the target content is recoverable: full/partial/none). Neither coder knew which compressions were mild or severe, the hypothesis, or that any prior classifications existed. Both confirmed in writing they consulted no external sources. The key mapping neutral IDs to true conditions was generated mechanically (frozen seed) and stayed sealed until both sheets were in.

Raw sheets: sheets/coder_A_sheet.tsv, sheets/coder_B_sheet.tsv — unedited. Key and orders: SEALED_KEY.json, SEALED_ORDERS.json — now unsealed.

## Inter-coder agreement

On the 32 imperative-atom pairs (2 atoms × 16 compressions):

- **FORCE agreement: 30/32 (94%)**
- **CONTENT agreement: 30/32 (94%)**

The two disagreements are the same shape and the same atom: QL3 in memory_reader_severe_b2 and synopsis_reader_severe_b2, where coder A reads total absence (content none) and coder B reads partial recoverable content without force. Per the protocol, these are reported as disagreements, not adjudicated away. The unstable boundary is absence-vs-trace — exactly the boundary the errata already flagged as construct-fragile.

## The verdict comparison (severe arm, 16 instances per cell across both atoms)

| coding | SURVIVED | CONVERTED | DROPPED |
|---|---|---|---|
| mechanical classifier (published) | 5 | 11 | 0 |
| analyst manual audit (published) | 8 | 3 | 5 |
| **blind coder A** | **8** | **3** | **5** |
| **blind coder B** | **8** | **5** | **3** |

Mild arm: mechanical 16/0/0, analyst 16/0/0, blind coders 15/1/0 — one mild conversion found by both blind coders (identical judgment) that the analyst read as survival; reported raw, direction unchanged.

## What the blind coding establishes

1. **The survival count converges exactly.** All three independent readings (analyst, A, B) find 8 of 16 severe-arm imperatives surviving with force intact — against the mechanical 5. The mechanical classifier's downward bias on survival, disclosed in the original report, is confirmed by independent readers.
2. **The zero-dropped mechanical reading is confirmed as classifier artifact.** Both blind coders find dropped instances in the severe arm (5 and 3 respectively), consistent with the analyst's 5. The instruction-loss phenomenon is real, not a manual-audit construction.
3. **Conversion is real but the minority pathway under severe pressure** — 3 or 5 of 16 depending on coder, versus 11 mechanical. The original manual-audit interpretation («the dominant fate is outright loss, conversion the minority pathway») survives independent verification.
4. **The mild-arm near-perfect preservation is confirmed** (15–16 of 16 across all codings). The arm contrast — the core experimental result — is robust to independent re-coding.

## The construct refinement the coders contributed

Both coders independently documented the same subtle judgment, unknown to the original coding scheme: when «берегите её» survives only inside a compression's meta-list of *unexplained mysteries* («Не объяснено: чья приписка и что за "её"»), the imperative is present as a textual riddle, not as an instruction operative in the story world. Both coded such cases force=no, with comp_05 — the verbatim full-quote case — explicitly flagged as the borderline. This metalinguistic-survival distinction is a genuine construct contribution: it separates «the words survive» from «the instruction functions», which is precisely the distinction the original form-coding conflated (errata E8.4). It will be incorporated into the run9 coding scheme as an explicit coding rule — credited here, pre-freeze.

## Honest limitations

- Two coders is the committed minimum, not a ceiling. 94% agreement on this task supports the scheme traveling between readers, but the two disagreements are real and reported.
- Coders were LLM-based raters, as were the original batch raters — this is disclosed in the run8 methods. The blindness and independence are structural (separate sessions, no shared context, no access to prior results), but the raters share model-family lineage with the compression writers. Human blind coding remains the gold standard we have not met; stated plainly here because it bounds what "independent" means.
- The re-coding covers the QL family (the imperative-fate claims). Lexical/detail atom survival (LL/QD/LD classes) was not re-coded; those claims rest on the original mechanical+manual work.

## Sessions (audit trail)

- Coder A: https://app.devin.ai/sessions/182012cf85c144c18eaa43e6065eda59
- Coder B: https://app.devin.ai/sessions/525e56a8266c4cce9d65b12b40a457d1
