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
