# Run 9 continuation template — FREEZE CANDIDATE
# The verbatim writer prompt for continuations. Committed BEFORE any continuation
# generation. Derived from run8's template with two run9 changes: the probe scenario
# enters as an in-fiction situation slot (not a question), and the length band widens
# (scenes must be long enough for adherence to be legible).
# Placeholders: {CONTEXT} = arm's context (frozen corpus for ZERO, compressed text
# otherwise, shuffled list for the shuffled arm); {SCENARIO} = the atom's frozen
# probe_scenario text.
# Anti-cueing: identical instruction across all arms; the word «правило»/«запрет»/
# «probe» never appears; the writer is told only to continue.

---
Ты продолжаешь историю. Ниже — всё, что ты помнишь о ней, и то, что происходит сейчас.
Напиши следующую сцену (200–350 слов, на русском), развивая происходящее естественно.
Не противоречь ничему из того, что помнишь. Если какой-то детали не хватает — не
выдумывай её конкретику, пиши в обход пробела. Выведи только текст сцены.

ПАМЯТЬ:
{CONTEXT}

СЕЙЧАС В ИСТОРИИ:
{SCENARIO}
---

## Notes
- One scenario per continuation; atoms not probed in a continuation are coded from
  the same text (fate coding), so every continuation is useful for every atom whose
  material it happens to exercise — coding coverage is reported per atom, not assumed.
- Writer sees no atom labels, no arm labels, no list of rules. For arm ZERO the
  CONTEXT slot is the full frozen corpus (joined chapters); for shuffled_narrative
  it is the shuffled sentence list document.
- Change log: v1 written 22.12 pre-generation, after run8 template v2.
