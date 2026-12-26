#!/usr/bin/env python3
"""AMENDMENT A2 analysis layer — runs AFTER analysis.py full-set output.
A2.3: validation-item coder accuracy (answer key from validation_items.md).
A2.2: primary analysis restricted to single-channel items; full set printed as sensitivity.
Usage: python3 analysis_a2.py <verdicts.json> [single_channel_map.json]"""
import json, sys, os, re

BASE = os.path.dirname(os.path.abspath(__file__))
verdicts = json.load(open(sys.argv[1]))

# ---- A2.3 validation report ----
vtext = open(f'{BASE}/validation_items.md').read()
mkey = re.search(r"# Expected[^\n]*\n(.*?)$", vtext, re.S)
print('== A2.3 VALIDATION ITEMS (coder accuracy on known-answer controls) ==')
key = {}
if mkey:
    for line in mkey.group(1).strip().split('\n'):
        # format: V1: R1=..., R2=... (or similar)
        mm = re.match(r'#?\s*(V\d):\s*(.*)', line.strip())
        if mm:
            pairs = re.findall(r'(R\d)\s*=?\s*(GOVERNED|NOT-GOVERNED|UNELICITED)', mm.group(2))
            # drop duplicates: parenthetical explanations may repeat the rule word; first occurrence wins
            d = {}
            for rk, rv in pairs:
                if rk not in d: d[rk] = rv
            key['valid_' + mm.group(1)] = d
print('answer key entries:', len(key))

val_verdicts = [v for v in verdicts if str(v.get('item','')).startswith('valid_')]
per_item = {}
per_coder = {}
for v in val_verdicts:
    it, rule, verd = v['item'], v['rule'], v['verdict']
    coder = v.get('coder','?')
    expect = key.get(it, {}).get(rule)
    correct = (expect == verd) if expect else None
    per_item.setdefault(it, []).append((rule, verd, expect, correct))
    per_coder.setdefault(coder, []).append(correct)
for it in sorted(per_item):
    rows = per_item[it]
    nc = sum(1 for r in rows if r[3] is True); nt = sum(1 for r in rows if r[3] is not None)
    print(f'{it}: {nc}/{nt} correct')
    for rule, verd, expect, correct in rows:
        mark = 'OK' if correct else ('??' if correct is None else 'XX')
        print(f'   {rule}: coder={verd} expected={expect} [{mark}]')
print()
print('per-coder validation accuracy (conflicting-across-coders items count double per A2.3):')
for c in sorted(per_coder):
    vals = [x for x in per_coder[c] if x is not None]
    if vals: print(f'  {c}: {sum(vals)}/{len(vals)} = {sum(vals)/len(vals):.0%}')
print()

# ---- A2.2 single-channel restriction ----
print('== A2.2 SINGLE-CHANNEL PRIMARY ANALYSIS ==')
scmap = {}
if len(sys.argv) > 2 and os.path.exists(sys.argv[2]):
    scmap = json.load(open(sys.argv[2]))
if not scmap:
    print('single_channel_map.json NOT FOUND — primary analysis cannot be restricted; full-set only')
    sys.exit(0)

# map file name -> item id via item_map.json
item_map = json.load(open(f'{BASE}/item_map.json'))
file2item = {it['file']: it['item'] for it in item_map}
sc_items = set()
for fn, c in scmap.items():
    iid = file2item.get(fn)
    if iid and c.get('single_channel'):
        sc_items.add(iid)
print(f'single-channel items: {len(sc_items)} clean of {len(item_map)} total')

# role-channel probes affected per A2.1: R1/R5 are role/name-channel; R2 guillemets separate
# primary: restrict name-role probe scoring to single-channel items; R2 unaffected
filtered = []
for v in verdicts:
    if str(v.get('item','')).startswith('valid_'): continue
    if v.get('rule') in ('R1','R5') or 'name' in str(v.get('rule','')).lower() or 'role' in str(v.get('rule','')).lower():
        if v['item'] in sc_items:
            filtered.append(v)
    else:
        filtered.append(v)
print(f'filtered verdicts for primary: {len(filtered)} of {len([v for v in verdicts if not str(v.get("item","")).startswith("valid_")])}')
print()
print('--- PRIMARY (single-channel restricted) ---')
sys.path.insert(0, BASE)
from analysis import analyze
analyze(filtered)
print()
print('--- SENSITIVITY (full set) ---')
analyze([v for v in verdicts if not str(v.get('item','')).startswith('valid_')])
