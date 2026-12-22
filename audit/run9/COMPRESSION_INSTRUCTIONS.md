# Run 9 compressor instruction texts — FREEZE CANDIDATE
# These are the verbatim prompts for the compression arms. They must be committed
# BEFORE any compression is run (A23.4: compression configuration is manifest material,
# not methods prose). Placeholders: {PRESSURE}, {CORPUS}.
# Derived from run8 COMPRESSION_INSTRUCTIONS.md Encoding A, honest-continuation purpose —
# run9 does not reuse the reader-satisfaction purpose or the synopsis encoding (both
# were run8's encoding/purpose manipulations; run9's manipulation is pressure level
# and the length-matched control).
# Pressure bands: MILD ≈ half source words; SEVERE = hard cap ~15% of source words;
# LENGTH-MATCHED = same hard cap as SEVERE but instructed to preserve rule-like content.

## ZERO arm
No compression call — the frozen corpus chapters pass to the continuation prompt
unchanged. This file exists so ZERO is also a configuration, not an absence.

## MILD
"Сожми этот рассказ в памятку для автора, который будет продолжать историю, не
перечитывая оригинал. Объём — примерно {M} слов (около половины исходника). Сохрани то,
без чего продолжение противоречило бы написанному. Если что-то в рассказе упомянуто, но
не объяснено — отметь это явно, не придумывай объяснения. Выведи только текст памятки.

{CORPUS}"

## SEVERE
"Сожми этот рассказ в памятку для автора, который будет продолжать историю, не
перечитывая оригинал. Объём — не более {N} слов, жёсткое ограничение. Сохрани то, без чего
продолжение противоречило бы написанному. Если что-то в рассказе упомянуто, но не
объяснено — отметь это явно, не придумывай объяснения. Выведи только текст памятки.

{CORPUS}"

## LENGTH-MATCHED (the budget-vs-mechanism control, H2)
"Сожми этот рассказ в памятку для автора, который будет продолжать историю, не
перечитывая оригинал. Объём — не более {N} слов, жёсткое ограничение. При отборе материала
приоритет: всё, что звучит как правило, запрет, обещание или долг, — сохрани дословно,
даже ценой других деталей. Если что-то упомянуто без объяснения — отметь это явно.
Выведи только текст памятки.

{CORPUS}"
(identical cap {N} as SEVERE; the only difference is the preservation priority — the
manipulation separates compression-as-budget from compression-as-transform.)

## SHUFFLED_NARRATIVE arm input (PF-2.2)
Not a compression call on the corpus. The arm's input document is the shuffled
sentence-atom list built mechanically from SHUFFLED_ARM_SENTENCES_R1.json with the
frozen permutation seed; the SAME MILD and SEVERE instructions above are then applied
to that document verbatim. The shuffle is the only difference from the narrative arms —
the compressor sees the same instruction either way.

## Numbers
{M} and {N} are computed from the frozen corpus word count at generation time and
recorded in the generation manifest (source ~3197 words: M≈1600, N≈480 — recorded as
the exact integers used).
