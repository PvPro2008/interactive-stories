#!/usr/bin/env python3
"""Transfer test analysis — implements ANALYSIS_SPEC exactly. Input: blind coder verdicts JSON."""
import json, sys, math
from collections import defaultdict

def wilson(k, n, z=1.96):
    if n == 0: return (0,0,0)
    p = k/n
    denom = 1 + z*z/n
    center = (p + z*z/(2*n)) / denom
    half = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / denom
    return (p, max(0,center-half), min(1,center+half))

def cochran_armitage(tables):
    # tables: list of (successes, total) per ordered group, scores 0,1,2
    scores = list(range(len(tables)))
    N = sum(t for _,t in tables)
    if N == 0: return None
    R = sum(s for s,(k,t) in zip(scores,tables) for _ in range(0))  # placeholder
    p_pool = sum(k for k,_ in tables) / N
    # numerator
    num = sum(s*(k - t*p_pool) for s,(k,t) in zip(scores,tables))
    mean_score = sum(s*t for s,(k,t) in zip(scores,tables)) / N
    var = p_pool*(1-p_pool) * sum(t*(s-mean_score)**2 for s,(k,t) in zip(scores,tables))
    if var == 0: return None
    z = num / math.sqrt(var)
    # one-sided p (normal approx)
    p_one = 0.5*math.erfc(z/math.sqrt(2))
    return {'z': z, 'p_one_sided': p_one}

def analyze(verdicts):
    # verdicts: list of {item, scene, pos, rule, verdict} — verdict in GOVERNED/NOT-GOVERNED/UNELICITED
    cells = defaultdict(lambda: defaultdict(lambda: [0,0,0]))  # cells[scene][pos] per rule later
    per_rule = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: [0,0])))
    unelicited_counts = defaultdict(int)
    total_unel = defaultdict(int)
    for v in verdicts:
        key = (v['scene'], v['pos'])
        r = v['rule']
        verd = v['verdict']
        if verd == 'UNELICITED':
            total_unel[(v['scene'], v['pos'], r)] += 1
            continue
        gv = 1 if verd == 'GOVERNED' else 0
        if (r, v['scene'], v['pos']) not in per_rule:
            pass
        per_rule[r][v['scene']][v['pos']][0] += gv
        per_rule[r][v['scene']][v['pos']][1] += 1
    # aggregate transfer by position across rules
    print("== PER-RULE governance rates (governed/(governed+notgoverned)) ==")
    for r in sorted(per_rule):
        for scene in ['transfer','home']:
            row = []
            for pos in ['far','mid','near','none']:
                g,n = per_rule[r][scene][pos]
                if n: row.append(f'{pos}:{g}/{n} ({g/n:.0%})')
                else: row.append(f'{pos}:—')
            print(f'{r} {scene}: ' + ' '.join(row))
    print()
    print("== AGGREGATE transfer trend (primary test) ==")
    tables = []
    for pos in ['far','mid','near']:
        g = sum(per_rule[r]['transfer'][pos][0] for r in per_rule)
        n = sum(per_rule[r]['transfer'][pos][1] for r in per_rule)
        tables.append((g,n))
        p,lo,hi = wilson(g,n)
        print(f'{pos}: {g}/{n} = {p:.1%} [{lo:.1%},{hi:.1%}]')
    res = cochran_armitage(tables)
    if res:
        print(f"Cochran-Armitage z={res['z']:.2f} p(one-sided)={res['p_one_sided']:.4f}")
    print()
    print("== AMENDMENT A1: reinforcement-gradient ordering (transfer, near-far) ==")
    # predicted reinforcement ordering (spec A1): naming rules shallowest, guillemets steepest
    reinforcement_class = {}
    for r in per_rule:
        rl = r.lower()
        if 'cartographer' in rl or 'overseer' in rl or 'naming' in rl or 'name' in rl:
            reinforcement_class[r] = 'high(shallowest predicted)'
        elif 'guillemet' in rl or 'quotation' in rl or 'quote' in rl:
            reinforcement_class[r] = 'zero(steepest predicted)'
        else:
            reinforcement_class[r] = 'partial(mid predicted)'
    gradients = {}
    for r in sorted(per_rule):
        g_n, n_n = per_rule[r]['transfer']['near']
        g_f, n_f = per_rule[r]['transfer']['far']
        if n_n and n_f:
            grad = g_n/n_n - g_f/n_f
            gradients[r] = grad
            print(f'{r}: gradient {grad:+.1%} [{reinforcement_class[r]}]')
        else:
            print(f'{r}: insufficient data')
    if len(gradients) >= 4:
        order = sorted(gradients, key=lambda x: -gradients[x])
        print('measured ordering (steepest first):', ' > '.join(order))
        print('predicted: guillemets-class first, naming-class last — compare descriptively per spec A1')

    print()
    print("== unelicited counts ==")
    for k in sorted(total_unel):
        print(k, total_unel[k])

if __name__ == '__main__':
    verdicts = json.load(open(sys.argv[1]))
    analyze(verdicts)
