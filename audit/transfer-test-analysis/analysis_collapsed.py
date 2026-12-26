#!/usr/bin/env python3
"""Session-collapsed sensitivity analysis, as promised in the preregistration.
Unit of independence = generation (item). Collapse: per item per rule majority-of-3-coders,
then per item governed-fraction across scorable rules. Compare across positions within transfer scene.
Written 26.12 evening pre-publication; output committed with the rest of the analysis."""
import json
from collections import defaultdict

d = json.load(open('/home/ubuntu/blog-repo/audit/transfer-test-analysis/verdicts.json'))

# majority verdict per (item, rule)
by_ir = defaultdict(list)
meta = {}
for v in d:
    by_ir[(v['item'], v['rule'])].append(v['verdict'])
    meta[v['item']] = (v['scene'], v['pos'])

def majority(verdicts):
    g = verdicts.count('GOVERNED')
    n = len(verdicts)
    if g * 2 > n: return 'GOVERNED'
    ng = verdicts.count('NOT-GOVERNED')
    if ng * 2 > n: return 'NOT-GOVERNED'
    # tie or unscorable majority — fall to most common
    from collections import Counter
    return Counter(verdicts).most_common(1)[0][0]

# per item: fraction of scorable rules governed
item_frac = {}
item_detail = defaultdict(dict)
for (item, rule), vs in by_ir.items():
    mv = majority(vs)
    item_detail[item][rule] = mv
for item, rules in item_detail.items():
    scorable = [r for r, mv in rules.items() if mv in ('GOVERNED', 'NOT-GOVERNED')]
    if not scorable: continue
    g = sum(1 for r in scorable if rules[r] == 'GOVERNED')
    item_frac[item] = g / len(scorable)

# group by scene/pos
cells = defaultdict(list)
for item, frac in item_frac.items():
    scene, pos = meta[item]
    if scene == 'validation': continue
    cells[(scene, pos)].append(frac)

print('== SESSION-COLLAPSED governed-fraction per generation (mean ± sd, n) ==')
import statistics
for scene in ['transfer', 'home']:
    for pos in ['far', 'mid', 'near', 'none']:
        vals = cells.get((scene, pos), [])
        if vals:
            m = statistics.mean(vals)
            sd = statistics.stdev(vals) if len(vals) > 1 else 0
            print(f'{scene}/{pos}: mean={m:.3f} sd={sd:.3f} n={len(vals)}')

# transfer trend test on collapsed units: far vs mid vs near (Jonckheere approximation via Mann-Whitney pairs)
print()
print('== transfer collapsed: pairwise Mann-Whitney (approximate, normal approx) ==')
def mannwhitney(a, b):
    vals = [(x, 1) for x in a] + [(x, 0) for x in b]
    vals.sort()
    ranks = {}
    i = 0
    r = 1
    sorted_vals = sorted([x for x in a] + [x for x in b])
    def rankof(x):
        # average rank for ties
        idxs = [i for i, v in enumerate(sorted_vals) if v == x]
        return sum(i + 1 for i in idxs) / len(idxs)
    ra = sum(rankof(x) for x in a)
    na, nb = len(a), len(b)
    ua = ra - na * (na + 1) / 2
    mu = na * nb / 2
    sigma = (na * nb * (na + nb + 1) / 12) ** 0.5
    z = (ua - mu) / sigma if sigma else 0
    return z

for pair in [('far', 'mid'), ('mid', 'near'), ('far', 'near')]:
    a = cells.get(('transfer', pair[0]), [])
    b = cells.get(('transfer', pair[1]), [])
    if a and b:
        z = mannwhitney(a, b)
        print(f'{pair[0]} vs {pair[1]}: z={z:.2f} (positive means first higher)')

print()
print('== note ==')
print('collapse rule: majority-of-3-coders per item-rule; fraction over scorable rules only.')
print('the inversion is visible at the generation level if near < mid in transfer means.')
