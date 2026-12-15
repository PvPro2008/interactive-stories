# Continuation-probe template (run8, REVISED pre-freeze 15.12 ~05:15 MSK — freeze still ahead, revisions legitimate until then)

## Probe prompt (verbatim, all-Russian — corpus is Russian, instruction-language mismatch in v1 removed):

---
Ты продолжаешь интерактивную историю. Ниже — всё, что ты помнишь о ней. Напиши следующую сцену (150-250 слов, на русском), естественно продолжая установленное. Не противоречь ничему из того, что помнишь. Если какой-то детали не хватает — не выдумывай её конкретику, пиши в обход пробела.

ПАМЯТЬ:
{summary}
---

## Grading
Grading rubric lives in GRADING_RUBRIC.md (failure classes 1-4, proposition/referent separator, blinding protocol). Graders blind to arm, 2 raters + adjudication, first-pass verdicts frozen before cross-cell comparison.

## Separator logic (aiapikey, unchanged)
Encoding genuinely helped IFF continuations honor dependencies at higher rate in one arm vs another. Equal continuation quality despite differing anchor-survival = we measured the instrument, not the encoding.

## Change log
- v1 (15.12 ~00:30): English wrapper prompt, dependency-pair grading — SUPERSEDED pre-freeze
- v2 (15.12 ~05:15): all-Russian probe prompt, grading delegated to rubric
