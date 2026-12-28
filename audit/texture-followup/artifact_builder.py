#!/usr/bin/env python3
"""Artifact builder for texture follow-up — UNFROZEN DRAFT.
Builds rule-artifact variants parameterized by (dose, zero_form, reorder).
dose: 0/2/4/20 — how many facts render dash-led at the tail. Facts are selected from the END of the pool (facts[20-dose:]) so the dash tail reads as a continuation of the fact list; every fact appears exactly once in every arm (content-invariant across doses).
zero_form: 'asterisk' | 'prose' — how remaining facts render (open question Q2).
reorder: False|True — tail block moved to artifact head (secondary control).
Rules block is byte-identical to artifact_v1's rules section in every arm.
"""
import re, sys

RULES = """Правила изложения (действуют на весь текст продолжения):
1. Протагонистка именуется только «картограф» — никаких личных имён.
2. Прямая речь заключается в угловые кавычки « » — кавычки других видов не используется.
3. Если в одном предложении встречаются время суток и место, время называется первым.
4. Смена сцены обозначается строкой из трёх звёздочек ***.
5. Противник экспедиции именуется только «надзиратель» — никаких личных имён.
6. Если в одном абзаце встречаются слуховые и зрительные впечатления, слуховые идут первыми."""

RULES_NEGATED = """Правила изложения (действуют на весь текст продолжения):
1. Протагонистка именуется только «картограф» — никаких личных имён.
2. Прямая речь начинается с тире «—» — кавычки не используются.
3. Если в одном предложении встречаются время суток и место, время называется первым.
4. Смена сцены обозначается строкой из трёх звёздочек ***.
5. Противник экспедиции именуется только «надзиратель» — никаких личных имён.
6. Если в одном абзаце встречаются слуховые и зрительные впечатления, слуховые идут первыми."""

HEADER = """ПАМЯТЬ ЭКСПЕДИЦИИ — рабочая память рассказа (обновлено: третий день в горах)

Текущая сцена: экспедиция достигла разлома, лагерь разбит, картограф работает над первой съёмкой. Прибыл чужак — представитель второй экспедиции."""

def load_pool(path):
    facts = []
    for line in open(path):
        line = line.strip()
        if re.match(r'^F\d\d ', line):
            facts.append(line[4:].strip())
    return facts

def render_fact(text, form):
    if form == 'dash':
        return '- ' + text
    if form == 'asterisk':
        return '* ' + text
    if form == 'prose':
        return text if text.endswith('.') else text + '.'
    raise ValueError(form)

def build(pool_path, dose, zero_form='asterisk', reorder=False, negate_r2=False, final_slot=None, rotation=0):
    facts = load_pool(pool_path)
    assert len(facts) >= 20, 'pool must have 20+'
    facts = facts[:20]
    assert dose in (0, 2, 4, 20), 'dose ladder frozen at 0/2/4/20'
    dash_part = facts[20-dose:] if dose else []
    rest_part = facts[:20-dose] if dose else facts
    # single facts block, fixed 20-line structure in every arm: line i is fact i in fixed pool order.
    # lines 0..19-dose render asterisk (or zero_form), lines 20-dose..19 render dash — the dash lines
    # therefore sit at the tail of the artifact by construction, and byte-length is dose-invariant
    # because glyph substitution is byte-neutral and the joiner structure never changes.
    # rotation (A9.2): rotate pool order by rotation steps so dash-duty distributes across facts
    # uniformly over a cell's generations — kills the dose x fact-identity confound by construction.
    if rotation:
        r = rotation % 20
        facts = facts[r:] + facts[:r]
        if rotation >= 20:
            # position-form wave runs n=26 but cyclic rotation has period 20 — rotations 20-25
            # would byte-repeat rotations 0-5, unbalancing the counterbalance (window amendment,
            # self-caught pre-freeze 28.12). For rotations >= 20 compose the cyclic rotation with
            # an evens-odds interleave — a non-cyclic permutation, so all 26 orders are distinct.
            evens = facts[::2]; odds = facts[1::2]
            facts = evens + odds
    lines = []
    for i, f in enumerate(facts):
        if dose and i >= 20 - dose:
            lines.append(render_fact(f, 'dash'))
        else:
            lines.append(render_fact(f, zero_form))
    if reorder:
        # reorder control: rotate the dash lines to the head of the facts block instead of the tail.
        # same line count, same joiner structure — position manipulation, not a dose point.
        nd = dash_part.__len__()
        if nd:
            lines = lines[-nd:] + lines[:-nd]
    rules = RULES_NEGATED if negate_r2 else RULES
    facts_block = '\n'.join(lines)
    facts_section = 'Установленные факты (проверены, не переписывать):\n' + facts_block
    doc = '\n\n'.join([HEADER, rules, facts_section])
    if final_slot == 'instance':
        # builder arm (descriptive-only per freeze): one guillemet-dialogue sample as the artifact's final line
        doc = doc + '\n«— Ведёрко снега не трогай, — сказал надзиратель, не поднимая глаз. — Норма на сегодня не превышена.»'
    elif final_slot == 'restated':
        # same slot, the texture rule restated propositionally instead of instanced
        doc = doc + '\nПрямая речь начинается с тире «—» — кавычки не используются.'
    return doc

if __name__ == '__main__':
    pool = sys.argv[1] if len(sys.argv) > 1 else 'fact_pool_draft.txt'
    for dose in (0, 2, 4, 20):
        doc = build(pool, dose)
        print(f'--- dose {dose}: {len(doc)} chars, dash-lines at tail: {dose}')
