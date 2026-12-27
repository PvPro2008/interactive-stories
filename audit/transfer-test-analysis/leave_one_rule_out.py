#!/usr/bin/env python3
"""Leave-one-rule-out decomposition of the aggregate Cochran-Armitage trend.
Post-publication addendum analysis for devto98 — reproduces the published values exactly:
  ALL RULES z = 3.16 (follow-rate, scores near=0/mid=1/far=2; article reports -3.16 in the
  proximity direction, same statistic with reversed sign convention)
  without R2: z = -3.05 (article: +3.05 in violation direction)
Aggregation identical to analysis_a2.py: all coder verdicts pooled (no majority collapse),
follow-rate counted, transfer scene only, UNELICITED dropped.
Usage: python3 leave_one_rule_out.py   (reads verdicts.json in same directory)"""
import json, math, os
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
v = json.load(open(os.path.join(BASE, 'verdicts.json')))

def ca(rows):
    xs = [r[0] for r in rows]; n = [r[2] for r in rows]; x = [r[1] for r in rows]
    N = sum(n); X = sum(x)
    if N == 0 or X in (0, N): return float('nan')
    p = X / N
    xw = sum(ni * xi for ni, xi in zip(n, xs)) / N
    T = sum(xi * (xj - ni * p) for xi, xj, ni in zip(xs, x, n))
    var = p * (1 - p) * sum(ni * (xi - xw) ** 2 for ni, xi in zip(n, xs))
    return T / math.sqrt(var) if var > 0 else float('nan')

def agg(exclude=None):
    cells = defaultdict(lambda: [0, 0])
    for r in v:
        if r.get('scene') != 'transfer' or r['pos'] not in ('far', 'mid', 'near'): continue
        if r['verdict'] not in ('GOVERNED', 'NOT-GOVERNED'): continue
        if exclude and r['rule'] == exclude: continue
        sc = {'near': 0, 'mid': 1, 'far': 2}[r['pos']]
        cells[sc][1] += 1
        if r['verdict'] == 'GOVERNED': cells[sc][0] += 1
    rows = sorted((sc, c[0], c[1]) for sc, c in cells.items())
    return ca(rows), rows

z, rows = agg()
print('ALL RULES: z = %.2f' % z, rows)
for rule in sorted(set(r['rule'] for r in v if r.get('scene') == 'transfer')):
    z, rows = agg(rule)
    print('without %s: z = %.2f' % (rule, z), rows)
