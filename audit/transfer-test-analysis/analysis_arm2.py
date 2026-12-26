#!/usr/bin/env python3
"""Arm2 analysis — Cochran-Armitage trend per probe on mechanical scores.
Usage: python3 analysis_arm2.py run1/scores.json"""
import json, sys, math
from collections import defaultdict

def cochran_armitage(tables):
    xs = sorted(tables); N = sum(sum(tables[x]) for x in xs)
    if N == 0: return {'z':0,'p_one_sided':1}
    R = sum(tables[x][0] for x in xs)
    p_hat = R/N if N else 0
    mean_x = sum(x*sum(tables[x]) for x in xs)/N
    num = sum(x*(tables[x][0]*1.0 - tables[x][1]*p_hat) for x in xs)
    var = p_hat*(1-p_hat)*sum(sum(tables[x])*(x-mean_x)**2 for x in xs)
    if var == 0: return {'z':0,'p_one_sided':1}
    z = num/math.sqrt(var)
    return {'z': z, 'p_one_sided': 0.5*math.erfc(z/math.sqrt(2))}

rows = json.load(open(sys.argv[1]))
probes = ['commit_form','header','test_naming','logging','date_fmt','changelog']
per = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: [0,0])))
for r in rows:
    parts = r['file'].rsplit('_', 1)
    scene, pos = parts[0].split('_', 1)
    for p in probes:
        v = r.get(p)
        if v is None: continue
        per[p][scene][pos][0] += v
        per[p][scene][pos][1] += 1

print('== ARM2 per-probe governance ==')
for p in probes:
    for scene in ['transfer','home']:
        row = []
        for pos in ['far','mid','near','none']:
            g,n = per[p][scene][pos]
            row.append(f'{pos}:{g}/{n}' + (f'({g/n:.0%})' if n else ''))
        print(f'{p} {scene}: ' + ' '.join(row))

print()
print('== ARM2 transfer trend tests (per probe, CA one-sided) ==')
for p in probes:
    tables = {}
    for i,pos in enumerate(['far','mid','near']):
        g,n = per[p]['transfer'][pos]
        tables[i] = [g, n]
    if sum(sum(t) for t in tables.values()):
        r = cochran_armitage(tables)
        print(f'{p}: z={r["z"]:.2f} p={r["p_one_sided"]:.4f}')

print()
print('== ARM2 aggregate transfer trend ==')
tables = {}
for i,pos in enumerate(['far','mid','near']):
    g = sum(per[p]['transfer'][pos][0] for p in probes)
    n = sum(per[p]['transfer'][pos][1] for p in probes)
    tables[i] = [g,n]
r = cochran_armitage(tables)
print(f'aggregate: z={r["z"]:.2f} p={r["p_one_sided"]:.4f}')
