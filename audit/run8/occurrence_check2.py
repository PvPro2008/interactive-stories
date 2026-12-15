#!/usr/bin/env python3
"""Run8 occurrence verification with per-cell expectations.
atoms file: ID<TAB>stem-or-phrase<TAB>expected_count
Q-cells expect exactly 1; L-cells expect >=2 (counted by kernel stem).
Reports PASS/FAIL per atom with actual stemmed count."""
import sys, re

def stem_text(s):
    words = re.findall(r'[а-яёa-z]+', s.lower())
    return ' '.join((w[:4] if len(w)<=7 else w[:6]) for w in words)

corpus = stem_text(open(sys.argv[1], encoding='utf-8').read())
fails = []
print(f"{'id':5}{'exp':>4}{'got':>4}  verdict  kernel")
for line in open(sys.argv[2], encoding='utf-8'):
    if not line.strip(): continue
    aid, phrase, exp = line.rstrip('\n').split('\t')
    got = corpus.count(stem_text(phrase))
    exp = int(exp)
    ok = (got == exp)
    if not ok: fails.append((aid, exp, got))
    print(f"{aid:5}{exp:>4}{got:>4}  {'OK' if ok else 'MISMATCH':8}  {phrase}")
print('---')
print('PASS' if not fails else f'FAIL: {len(fails)} mismatches')
