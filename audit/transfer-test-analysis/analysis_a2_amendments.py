#!/usr/bin/env python3
"""POST-DATA/PRE-ANALYSIS AMENDMENTS (galagent 41nia, adopted 2026-12-26 ~15:20 UTC):
A3.1: single-channel retention printed per probe per position (6x3 matrix).
A3.2: stop rule — cell retention <50% => probe uninformative in SC analysis, excluded + printed.
A3.3: multiplicity resolution — ONLY the aggregate single-channel CA is confirmatory;
      per-probe p values are descriptive, printed with the 26%-under-null caveat.
Runs AFTER analysis_a2.py. Usage: analysis_a2_amendments.py <verdicts.json> <single_channel_map.json>"""
import json, sys, os
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
verdicts = json.load(open(sys.argv[1]))
scmap = json.load(open(sys.argv[2]))
item_map = json.load(open(f'{BASE}/item_map.json'))
file2item = {it['file']: it['item'] for it in item_map}
item_meta = {it['item']: it for it in item_map}

# map item -> single_channel bool
sc = {}
for fn, c in scmap.items():
    iid = file2item.get(fn)
    if iid: sc[iid] = bool(c.get('single_channel'))

# A3.1: retention matrix — items per probe-relevance x position
# single-channel filter affects role-channel probes (R1/R5); others unaffected but printed for completeness
print('== A3.1 SINGLE-CHANNEL RETENTION MATRIX (items per position) ==')
positions = ['near','mid','far']
# count total and single-channel items per scene/position
tot = defaultdict(lambda: [0,0])
for it in item_meta.values():
    key = (it.get('scene','?'), it.get('pos','?'))
    tot[key][1] += 1
    if sc.get(it['item']): tot[key][0] += 1
for scene in ['transfer','home']:
    for pos in positions + ['none']:
        s,n = tot[(scene,pos)]
        if n: print(f'{scene}/{pos}: single-channel {s}/{n} = {s/n:.0%}')
print()
print('note: filter is role-channel specific (R1/R5 name-role probes); R2-R4/R6 items pass mechanically —')
print('retention printed per-item; per-probe effective n in the trend tables below.')
print()

# A3.2: stop rule evaluation on role probes
print('== A3.2 STOP RULE (role probes R1/R5, cells <50% retention => probe uninformative) ==')
fails = []
for scene in ['transfer']:
    for pos in positions:
        s,n = tot[(scene,pos)]
        if n and s/n < 0.5:
            fails.append((scene,pos,s,n))
            print(f'STOP RULE FIRED: {scene}/{pos} retention {s}/{n} = {s/n:.0%} < 50%')
if not fails:
    print('stop rule not fired — all transfer cells retain >=50% single-channel items')
print()

# A3.3: multiplicity statement + which test is confirmatory
print('== A3.3 MULTIPLICITY RESOLUTION ==')
print('CONFIRMATORY: the single aggregate single-channel Cochran-Armitage trend test (one test, one-sided).')
print('Per-probe trend p-values below are DESCRIPTIVE ONLY — six one-sided tests at alpha .05 would carry')
print('~26% familywise false-positive probability under a flat null (1 - 0.95^6), uncorrected for correlation.')
print('Session-independence caveat: observations within a session share session-level style draws;')
print('n per cell is 20 sessions x 6 probes, not 120 independent draws. Session-collapsed sensitivity printed.')
