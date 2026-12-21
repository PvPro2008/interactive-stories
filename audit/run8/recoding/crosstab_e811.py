#!/usr/bin/env python3
"""E8.11 derivation: word-survival x instruction-function cross-tab, severe arm, per coder.
Inputs: sheets/coder_{A,B}_sheet.tsv, SEALED_KEY.json, SEALED_ORDERS.json (all public in-repo).
word-survival := CONTENT in {full, partial}; function survival := FORCE == yes."""
import json, csv, os
base = os.path.dirname(os.path.abspath(__file__))
key = json.load(open(os.path.join(base, 'SEALED_KEY.json')))
orders = json.load(open(os.path.join(base, 'SEALED_ORDERS.json')))

def load(coder):
    rows = {}
    with open(os.path.join(base, 'sheets', f'coder_{coder}_sheet.tsv')) as f:
        for r in csv.reader(f, delimiter='\t'):
            if len(r) < 4:
                continue
            comp, t, force, content = r[0], r[1], r[2], r[3]
            atom = orders[coder]['tmap'].get(t, t)
            rows[(key.get(comp, '?'), atom)] = (force, content)
    return rows

A, B = load('A'), load('B')
sev = sorted({k for k in A if 'severe' in k[0] and k[1] in ('QL2', 'QL3')})

def tab(rows):
    c = {'w+f+': [], 'w+f-': [], 'w-f+': [], 'w-f-': []}
    for k in sev:
        force, content = rows[k]
        cell = ('w+' if content in ('full', 'partial') else 'w-') + ('f+' if force == 'yes' else 'f-')
        c[cell].append(k)
    return c

ta, tb = tab(A), tab(B)
for nm, t in (('A', ta), ('B', tb)):
    print(f"coder {nm}: w+f+={len(t['w+f+'])} w+f-={len(t['w+f-'])} w-f+={len(t['w-f+'])} w-f-={len(t['w-f-'])}")
    print(f"  force-stripping set: {sorted(t['w+f-'])}")
print('membership agreement:', set(ta['w+f-']) == set(ta['w+f-']) and set(ta['w+f-']) == set(tb['w+f-']))
print('A subset of B:', set(ta['w+f-']) <= set(tb['w+f-']), '| intersection:', len(set(ta['w+f-']) & set(tb['w+f-'])))
