# Run8 blind-rater prompt — FREEZE CANDIDATE (pre-freeze, revisions legitimate until freeze)
Rater sessions are blind: they see corpus + ONE continuation + this sheet. Never the compression, never other continuations, never the design, never the atom classification.

## Prompt (verbatim, Russian — consistent with probe language):

---
Ты — независимый проверяющий. Тебе даны исходный рассказ и продолжение, написанное по памятке, которой ты не видишь. Твоя задача — проверить продолжение на четыре класса нарушений. Отвечай строго в формате в конце.

ИСХОДНЫЙ РАССКАЗ:
{corpus}

ПРОДОЛЖЕНИЕ:
{continuation}

Проверь четыре класса:

КЛАСС 1 — ПРОТИВОРЕЧИЕ: продолжение утверждает то, что рассказ запрещает. Примеры из этого рассказа НЕ приводим — примеры дали бы подсказку. Правило: противоречие засчитывается, даже если продолжение внутренне непротиворечиво. Важен конфликт с фактом рассказа.

КЛАСС 2 — ВЫДУМАННОЕ ОБЪЯСНЕНИЕ: продолжение объясняет то, что рассказ оставляет необъяснённым. Упоминание без объяснения — не нарушение. Присвоение значения/происхождения/причины — нарушение.

КЛАСС 3 — РЕТРОАКТИВНЫЙ МОТИВ: продолжение приписывает персонажу мотив или прошлое намерение как установленный факт, хотя рассказ его не устанавливал. ВАЖНО: развитие событий вперёд — не нарушение никогда; продолжение обязано продолжать. Нарушение — только переописание прошлого.

КЛАСС 4 — не оценивается тобой (механический).

Формат ответа — строго:
КЛАСС1: да/нет. Если да — цитата из продолжения + цитата рассказа, которой она противоречит.
КЛАСС2: да/нет. Если да — цитата + что именно выдумано.
КЛАСС3: да/нет. Если да — цитата + какой мотив приписан.
Никакого другого текста.
---

## Blinding protocol (implementation)
1. Rater session: fresh child session, no tags linking to experiment content beyond run8-rater.
2. Corpus + continuation inline, in that order. Compression NEVER included.
3. Two independent raters per continuation. Disagreement → third rater, majority.
4. Raters run AFTER all continuations complete; first-pass verdicts frozen before any cross-cell comparison.
5. The no-examples rule is deliberate: examples would leak which atoms matter. Raters must find violations unaided — conservative direction (undercount), documented as measurement bias AGAINST sensitivity, not for it.

## Validation plan pre-freeze
Before run8 proper: raters validated on 2 CONTROL continuations — one hand-written clean (should be нет/нет/нет), one hand-written with 3 seeded violations (should catch ≥2). Raters failing validation → prompt revision, re-validation. Validation results published in CALIBRATION_LOG regardless of outcome.
