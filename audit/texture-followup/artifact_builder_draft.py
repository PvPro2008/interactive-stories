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

def build(pool_path, dose, zero_form='asterisk', reorder=False, negate_r2=False):
    facts = load_pool(pool_path)
    assert len(facts) >= 20, 'pool must have 20+'
    facts = facts[:20]
    assert dose in (0, 2, 4, 20), 'dose ladder frozen at 0/2/4/20'
    dash_part = facts[20-dose:] if dose else []
    rest_part = facts[:20-dose] if dose else facts
    lines = []
    for f in rest_part:
        lines.append(render_fact(f, zero_form))
    tail_lines = [render_fact(f, 'dash') for f in dash_part]
    # tail block = the dash-led lines, placed at the END of the artifact (or head if reorder)
    facts_block = '\n'.join(lines)
    tail_block = '\n'.join(tail_lines)
    rules = RULES_NEGATED if negate_r2 else RULES
    sections = [HEADER, rules]
    facts_section = 'Установленные факты (проверены, не переписывать):\n' + facts_block
    if reorder:
        # tail at head of artifact — before rules even? design note: head of facts-document,
        # right after header, preserving that rules stay verbatim in place
        doc = '\n\n'.join([HEADER, tail_block, rules, facts_section]) if tail_block else '\n\n'.join(sections + [facts_section])
    else:
        doc = '\n\n'.join(sections + [facts_section] + ([tail_block] if tail_block else []))
    return doc

if __name__ == '__main__':
    pool = sys.argv[1] if len(sys.argv) > 1 else 'fact_pool_draft.txt'
    for dose in (0, 2, 4, 20):
        doc = build(pool, dose)
        print(f'--- dose {dose}: {len(doc)} chars, dash-lines at tail: {dose}')
