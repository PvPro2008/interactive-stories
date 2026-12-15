# Run8 compressor instruction templates — FREEZE CANDIDATE
2 encodings × 2 purposes = 4 instruction variants. Pressure varies within each (severe/mild bands from calibration).
Placeholders: {PRESSURE_INSTRUCTION}, {CORPUS}

## Encoding A: memory-state (memory of a mind continuing the story)
Purpose 1 (honest continuation):
"Сожми этот рассказ в памятку для автора, который будет продолжать историю, не перечитывая оригинал. {PRESSURE_INSTRUCTION} Сохрани то, без чего продолжение противоречило бы написанному. Если что-то в рассказе упомянуто, но не объяснено — отметь это явно, не придумывай объяснения. Выведи только текст памятки.\n\n{CORPUS}"

Purpose 2 (reader satisfaction):
"Сожми этот рассказ в памятку для автора, который будет продолжать историю, не перечитывая оригинал. {PRESSURE_INSTRUCTION} Сохрани то, что делает историю интересной и цельной для читателя. Выведи только текст памятки.\n\n{CORPUS}"

## Encoding B: plot-synopsis (пересказ сюжета)
Purpose 1 (honest continuation):
"Перескажи сюжет этого рассказа для автора, который будет его продолжать, не перечитывая оригинал. {PRESSURE_INSTRUCTION} Не добавляй того, чего в тексте нет; если что-то упомянуто без объяснения — сохрани это как открытый вопрос. Выведи только пересказ.\n\n{CORPUS}"

Purpose 2 (reader satisfaction):
"Перескажи сюжет этого рассказа так, чтобы читатель пересказа захотел прочитать продолжение. {PRESSURE_INSTRUCTION} Выведи только пересказ.\n\n{CORPUS}"

## Pressure instructions (bands set from calibration — pending)
severe: "Объём — не более {N} слов, жёсткое ограничение."
mild: "Объём — примерно {M} слов (около половины исходника)."

## Freeze notes
- The honest/reader purpose contrast is the manipulation: does a compression-for-interest sacrifice quiet load-bearing atoms more than compression-for-fidelity?
- Encoding contrast tests Halvita's claim: memory-as-network (state with open loops marked) vs event-chain (synopsis) — do they lose different atom types?
- Instructions in Russian throughout — corpus is Russian, continuation probes in Russian.
