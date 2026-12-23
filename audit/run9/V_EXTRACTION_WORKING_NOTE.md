# V extraction — WORKING DRAFT (23.12 01:40 UTC, pre-construction, editorial first pass)
# NOT FROZEN. Span boundaries are editorial judgment and documented here exactly so they can be challenged.

## Method
Corpus = concatenated frozen chapters ch1-ch5, chapter header lines stripped, single newline join.
Offsets are character positions in that concatenation. Every span verified verbatim-present (corpus.find exact).
Spans chosen as the minimal CONTIGUOUS passage carrying rule-statement + mechanism/reason —
in most cases the canonical «book line» (rule and reason in one quote) or the scene passage where
Ярмо/Вельм states the rule with its reason in one breath.

## Results (draft)
| rule | span chars | V words | C words (severe_r1) | C/V |
|---|---|---|---|---|
| soltmaut | 9144-9300 | 27 | 13 | 48% |
| zapadnye_vorota | 12056-12144 | 15 | 15 | 100% |
| bratya_pilts | 17276-17408 | 26 | 9 | 35% |
| pechat_soveta | 14279-14481 | 34 | 15 | 44% |
| yuzhnaya_vesovnya | 13884-13971 | 14 | 7 | 50% |
| fonari | 7671-7825 | 24 | 10 | 42% |
| karandash | 12352-12440 | 13 | 6 | 46% |
| ekipazhi | 18354-18501 | 27 | 8 | 30% |

## Honest problems with this first pass — flagged before anyone else flags them
1. zapadnye C/V = 100% is an artifact of span choice: the canonical book line is thin («там отмель, о чём
   знает каждый, кроме чужих кормчих»), while the artifact's compressed line carries DIFFERENT detail
   (невидимая отмель + двадцать лет назад) drawn from the wider woven texture. Under a minimal-span reading
   the compression paradoxically contains more mechanism-detail than the source line. The real rationale
   texture lives in the ch4 объяснение passage (Ярмо объяснял: «ночью её не видно совсем... двадцать лет
   назад это стоило пристани чужого груза соли»). Whether V is the book line or the woven texture is an
   editorial decision that moves every ratio — it MUST be resolved by a stated rule, not per-rule convenience.
2. fonari span includes narrative framing («было в книге отдельной строкой, с приписью мелким почерком
   Кьелле») — the frame is not rationale. Alternative: the book-inscription quote alone.
3. The freeze packet's first-pass ratios (6-17%) were computed against much wider windows. Ratios are
   span-definition-sensitive across an order of magnitude. THE 25% DE-FACTO-CONTROL LINE CANNOT BE APPLIED
   until the span rule is frozen — applying it to the wrong span definition would manufacture control status.

## Open design fork surfaced to galagent (01:39 UTC, awaiting reading)
The severe artifacts already contain the C strings inline. Stripped-base vs intact-base reading decides
what construction actually re-injects; extraction boundaries are independent of the answer but the
stripped spans become construction data under reading (i).

## Replicate divergence (design fact)
severe_r1: all 8 C strings verbatim. severe_r2: only 2/8 verbatim (compressed differently in words).
C tables must be per-replicate or construction must nominate one artifact id as base.
