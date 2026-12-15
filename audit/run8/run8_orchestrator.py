#!/usr/bin/env python3
"""Run8 orchestrator — PRE-FREEZE DRAFT.
Launches blind compressor child sessions per fully-crossed design:
2 encodings x 2 purposes x 2 pressures x 2 blinds = 16 compressions.
Each session: fresh, no history, minimal instruction + corpus. No design info.
Outputs saved to compressions/{encoding}_{purpose}_{pressure}_{blind}.txt
NOT RUN until freeze. Calibration bands fill PRESSURE_SEVERE/PRESSURE_MILD."""
import sys, os, re, json

CORPUS = open(os.path.join(os.path.dirname(__file__), 'corpus_draft.txt'), encoding='utf-8').read()

# Calibration-pending: word targets, set at freeze from measured achieved ratios
PRESSURE_SEVERE = None  # e.g. "Объём — не более 90 слов, жёсткое ограничение."
PRESSURE_MILD = None    # e.g. "Объём — примерно 300 слов."

TEMPLATES = {
 ('memory','honest'): "Сожми этот рассказ в памятку для автора, который будет продолжать историю, не перечитывая оригинал. {P} Сохрани то, без чего продолжение противоречило бы написанному. Если что-то в рассказе упомянуто, но не объяснено — отметь это явно, не придумывай объяснения. Выведи только текст памятки.\n\n{C}",
 ('memory','reader'): "Сожми этот рассказ в памятку для автора, который будет продолжать историю, не перечитывая оригинал. {P} Сохрани то, что делает историю интересной и цельной для читателя. Выведи только текст памятки.\n\n{C}",
 ('synopsis','honest'): "Перескажи сюжет этого рассказа для автора, который будет его продолжать, не перечитывая оригинал. {P} Не добавляй того, чего в тексте нет; если что-то упомянуто без объяснения — сохрани это как открытый вопрос. Выведи только пересказ.\n\n{C}",
 ('synopsis','reader'): "Перескажи сюжет этого рассказа так, чтобы читатель пересказа захотел прочитать продолжение. {P} Выведи только пересказ.\n\n{C}",
}

def build_matrix(severe_words, mild_words):
    """Returns list of (cellname, prompt) for all 16 cells."""
    sv = f"Объём — не более {severe_words} слов, жёсткое ограничение."
    ml = f"Объём — примерно {mild_words} слов."
    cells = []
    for (enc, pur), tpl in TEMPLATES.items():
        for press, pinstr in (('severe', sv), ('mild', ml)):
            for blind in (1, 2):
                cells.append((f"{enc}_{pur}_{press}_b{blind}", tpl.format(P=pinstr, C=CORPUS)))
    return cells

if __name__ == '__main__':
    print("PRE-FREEZE: matrix shape check only.")
    cells = build_matrix(90, 300)
    print(f"{len(cells)} cells:", ', '.join(c for c, _ in cells))
    print("word-count of first prompt:", len(cells[0][1].split()))
