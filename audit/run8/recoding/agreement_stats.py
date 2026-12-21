#!/usr/bin/env python3
"""agreement_stats.py — mechanical reproduction of every number in errata E8.10.
Reads only public artifacts: sheets, key, orders. No manual inputs."""
import json, sys
from collections import Counter

KEY = json.load(open('SEALED_KEY.json'))
ORDERS = json.load(open('SEALED_ORDERS.json'))

def load(coder):
    rows = []
    for line in open(f'sheets/coder_{coder}_sheet.tsv'):
        p = line.rstrip('\n').split('\t')
        if len(p) < 4: continue
        rows.append({'cell': KEY[p[0]], 'atom': ORDERS[coder]['tmap'][p[1]], 'force': p[2], 'content': p[3]})
    return rows

A = load('A'); B = load('B')
Am = {(r['cell'], r['atom']): r for r in A}
Bm = {(r['cell'], r['atom']): r for r in B}
keys = [k for k in Am if Am[k]['atom'] in ('QL2', 'QL3')]

raw_f = sum(1 for k in keys if Am[k]['force'] == Bm[k]['force'])
sub_f = sum(1 for k in keys if (Am[k]['force'] == 'yes') == (Bm[k]['force'] == 'yes'))
print(f"raw-label force agreement: {raw_f}/32")
print(f"substantive operative-force agreement: {sub_f}/32")

dis = [(k, Am[k]['content'], Bm[k]['content']) for k in keys if Am[k]['content'] != Bm[k]['content']]
print(f"content disagreements: {len(dis)}")
for d in dis: print("  ", d)

pairs = [(Am[k]['content'], Bm[k]['content']) for k in keys]
n = len(pairs)
po = sum(1 for a, b in pairs if a == b) / n
ca = Counter(a for a, b in pairs); cb = Counter(b for a, b in pairs)
pe = sum((ca[v]/n) * (cb[v]/n) for v in set(ca) | set(cb))
print(f"content kappa: {(po-pe)/(1-pe):.3f} (po={po:.3f}, pe={pe:.3f}, n=32)")

for label, M in (('A', Am), ('B', Bm)):
    sev = [r for k, r in M.items() if 'severe' in k[0] and k[1] in ('QL2', 'QL3')]
    fy = sum(1 for r in sev if r['force'] == 'yes')
    cp = sum(1 for r in sev if r['content'] in ('full', 'partial'))
    print(f"coder {label}: instruction-function {fy}/16, word-survival-any-form {cp}/16")
