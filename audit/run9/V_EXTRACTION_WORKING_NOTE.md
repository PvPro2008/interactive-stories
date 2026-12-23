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

## Alternative wide spans (V_WIDE_SPANS_DRAFT.json) — 01:45 UTC update
Spans widened to include the woven rationale texture (the passages containing ALL detail tokens the
compressed artifacts kept). Same verification: verbatim-present, char offsets documented.

| rule | V_wide words | C words | C/V_wide | under 25%? |
|---|---|---|---|---|
| soltmaut | 27 | 13 | 48% | no |
| zapadnye_vorota | 63 | 15 | 24% | YES (borderline) |
| bratya_pilts | 26 | 9 | 35% | no |
| pechat_soveta | 34 | 15 | 44% | no |
| yuzhnaya_vesovnya | 43 | 7 | 16% | YES |
| fonari | 60 | 10 | 17% | YES |
| karandash | 13 | 6 | 46% | no |
| ekipazhi | 27 | 8 | 30% | no |

DEMONSTRATED SENSITIVITY: zapadnye_vorota flips from 100% (narrow book-line) to 24% (wide texture) —
across the de-facto-control line in both directions. fonari 42%→17%, vesovnya 50%→16%. The span-definition
rule is therefore load-bearing for which rules register as controls, and MUST be frozen as a mechanical
procedure before the control flags mean anything. Candidate mechanical rule for review: V = the minimal
contiguous passage containing every content token of the rule's C string plus the rule statement itself
(a coverage-defined span, no editorial judgment beyond tokenization). This note will be superseded by
whatever rule the freeze adopts; both span sets are preserved for the sensitivity record.
