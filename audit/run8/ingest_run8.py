#!/usr/bin/env python3
"""Run8 ingest tooling — converts raw session outputs into spec-format ledgers.
POST-FREEZE operational tool (not part of frozen analysis; ledger assembly is ingest,
and per the frozen invariant each ledger is written ONCE here and opened read-only after).

Rater output format (frozen in RATER_PROMPT_TEMPLATE):
  КЛАСС1: да/нет. [опционально цитата...]
  КЛАСС2: да/нет. ...
  КЛАСС3: да/нет. ...
  Никакого другого текста.

Usage:
  python3 ingest_run8.py rater <session_text_file> <continuation_id> <cell> <arm> <rater_id>  → grading.tsv row on stdout
  python3 ingest_run8.py survival <compression_file> → atom survival rows on stdout (mechanical stem-match, class 4)
"""
import sys, re, os

def parse_rater(text):
    """Extract class verdicts from rater output. Returns (c1,c2,c3) as 'да'/'нет' or raises."""
    out = []
    for k in ('КЛАСС1', 'КЛАСС2', 'КЛАСС3'):
        m = re.search(k + r'\s*:\s*(да|нет)', text, re.I)
        if not m:
            raise ValueError(f'no verdict for {k} — rater output malformed, do NOT hand-fix; re-run or adjudicate')
        out.append('да' if m.group(1).lower() == 'да' else 'нет')
    return out

def stem_text(s):
    words = re.findall(r'[а-яёa-z]+', s.lower())
    return ' '.join((w[:4] if len(w) <= 7 else w[:6]) for w in words)

def survival_rows(comp_file, atoms_file, cell, comp_id):
    """Mechanical atom survival in a compression (class 4 equivalent / survival ledger)."""
    corpus = stem_text(open(comp_file, encoding='utf-8').read())
    rows = []
    for line in open(atoms_file, encoding='utf-8'):
        if not line.strip(): continue
        aid, phrase, _ = line.rstrip('\n').split('\t')
        present = 1 if stem_text(phrase) in corpus else 0
        # spec: spec_version, atom_id, cell, compression_id, survived, exit_round, exit_reason
        rows.append('\t'.join(['1', aid, cell, comp_id, str(present), '', 'D' if not present else '']))
    return rows

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == 'rater':
        text = open(sys.argv[2], encoding='utf-8').read()
        cont, cell, arm, rater = sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6]
        c1, c2, c3 = parse_rater(text)
        import time
        ts = time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())
        # spec: spec_version, continuation_id, cell, arm, rater_id, class1, class2, class3, verdict_raw, ts
        print('\t'.join(['1', cont, cell, arm, rater, c1, c2, c3, 'raw', ts]))
    elif mode == 'survival':
        rows = survival_rows(sys.argv[2], os.path.join(os.path.dirname(os.path.abspath(__file__)), 'atoms_final.tsv'), sys.argv[3], sys.argv[4])
        print('\n'.join(rows))
    else:
        print(__doc__)
