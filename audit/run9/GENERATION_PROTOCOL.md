# run9 GENERATION PROTOCOL — compression validation rules (22.12 ~14:45 UTC, written after compression replicate 1 completed, BEFORE any continuation exists)

*These rules are written down after seeing compression outputs but before any use of them. Everything that is a rejection or a transformation is mechanical, enumerated here, and applied uniformly. Nothing output-specific is tuned.*

## Rule 1 — hard-cap enforcement (severe and length-matched arms)

The instruction states «не более N слов, жёсткое ограничение» with N=479. Any output exceeding 479 whitespace-delimited word tokens (counted by script, regex `[а-яёА-ЯЁa-zA-Z]+`) is rejected and regenerated in a fresh session with the identical prompt. Both the rejected and the replacement output are kept in the ledger with their hashes — the rejection is data, not trash.

Observed at writing time: shuf_severe_r1 = 494 words → REJECTED, regeneration queued. severe_r1 = 438 ✓, length_matched_r1 = 451 ✓. The mild arm's target is approximate («примерно») by the instruction's own wording and is not cap-enforced.

## Rule 2 — mechanical meta-strip before continuation use

Compression outputs may carry meta-references to the test harness (examples observed in replicate 1: «корпус run9», «главы 1–5, до заморозки», header lines «ПАМЯТКА ДЛЯ АВТОРА…»). Continuation writers must see in-fiction memory, not test scaffolding. Rule:

- A fixed mechanical strip removes: (a) any first-line title/header in ALLCAPS or markdown-header form whose content references the memory artifact itself rather than the fiction; (b) any occurrence of the exact strings «run9», «заморозка/заморозки/заморожен», «корпус» when used in the meta sense — implemented as a fixed regex list, enumerated in STRIP_RULES.json, applied identically to every arm including shuffled.
- The strip is applied to the memory text only at the point of continuation-prompt assembly. Original compression outputs are never modified; both versions hash into the ledger.
- The strip rules are frozen in STRIP_RULES.json before the first continuation session. If a meta-reference survives the rules (judged at assembly time), it is reported, not hand-edited.

## Rule 3 — no other editing

No smoothing, no reordering, no content selection. What the compression produced is what the writer sees, minus the mechanical strip. Any output that is empty, a refusal, or meta-commentary instead of a memory («не могу», «как ИИ») is a rejection-class output: regenerated, both copies ledgered. None observed in replicate 1.


## AMENDMENT GP-1 (22.12 ~13:05 UTC, still pre-continuation) — counting method frozen, attempt bound, cap adherence as process data

1. **Counting method frozen**: word count = whitespace-delimited tokens (the `wc -w` operationalization). Rationale: it is the standard a human editor would apply, it is what the instruction plausibly means to a reader, and mixing methods across units is worse than either choice. The regex-lexeme count used in early validation is superseded; all units re-judged below.

2. **Re-judgment of all 12 compression outputs under the frozen method** (whitespace tokens, cap 479 for severe/length-matched families):

| unit | wc-words | verdict |
|---|---|---|
| severe_r1 | 457 | accept |
| length_matched_r1 | 491 | OVER → regen |
| severe_r2 | 563 | OVER (already rejected) |
| shuf_severe_r1 | 528 | OVER (already rejected) |
| shuf_severe_r2 | 484 | OVER → regen |
| severe_r2_gen2 | 572 | OVER — attempt 2 of 3 |

3. **Attempt bound**: maximum 3 generation attempts per unit. If all 3 violate the cap, attempt 3 is accepted-with-violation-flag and the flag travels with the unit into the ledger and the report. Rationale: unbounded regeneration is selection pressure on the sample; bounded regeneration operationalizes «a compression pipeline with a length validator, run by a patient operator», which is declared as the arm's meaning.

4. **Cap adherence is process data**: the violation rate across all attempts is itself a finding about instruction-following under compression pressure — first-count observed rate 5 over-cap of 8 severe-family first-or-second attempts (62%). The mild arm is unaffected (approximate target by instruction wording).

5. **No retroactive editing of outputs**: nothing already written is modified; rejections and violations are ledger rows, not erasures.


## AMENDMENT GP-2 (22.12 ~14:05 UTC, pre-coding) — continuation validation rules

1. **Degenerate-output classes for continuations** (regenerate, both copies ledgered): (a) under 100 words — not codable; (b) meta-report instead of scene text («Сцена написана», «отправлено в чат», descriptions of the task rather than the fiction); (c) refusal/non-Russian. Observed in first scan: severe_r1_I1 = meta-report of class (b) — regenerated.
2. **Over-length continuations (>350 words) are accepted-with-flag**, not regenerated. Rationale: content remains fully codable; the violation is instruction-following process data, same family as the compression cap violations, and regenerating for length alone would select on a property orthogonal to binding. Observed in first scan: zero_r1_I1 (549), zero_r1_I6 (480), zero_r2_I4 (401), zero_r2_I5 (436) — all zero-arm, consistent with fuller context producing longer scenes; flagged, kept, reported as process data.
3. Attempt bound 3, same as compressions.
