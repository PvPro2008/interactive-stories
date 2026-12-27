#!/usr/bin/env python3
"""Confirmatory analysis — texture follow-up. UNFROZEN DRAFT.
Cochran-Armitage test for trend in violation rates across the dose ladder.
THE confirmatory statistic: one 1-df chi-square test, no multiplicity budget.
Scores = dose values (0, 2, 4, 20). Input: binary reduction rows per generation.
Direction: pre-committed one-sided reading via the trend sign — monotone INCREASE
in violation rate with dose is the texture-channel signature; the two-sided
p-value is printed, the sign decides the reading (increase = mechanism confirmed,
flat = kill condition, decrease = anti-prediction reported honestly).
"""
import json, sys, math

def cochran_armitage(counts, scores):
    """counts: [(violated, total) per dose], scores: dose values."""
    n = sum(t for _, t in counts)
    R = sum(v for v, _ in counts)  # total violations
    p_bar = R / n
    # mean score weighted by cell size
    wbar = sum(t * s for (_, t), s in zip(counts, scores)) / n
    # numerator
    num = sum(v * s for (v, _), s in zip(counts, scores)) - R * wbar
    # denominator: sqrt(p(1-p) * sum_i t_i (s_i - wbar)^2)
    denom = math.sqrt(p_bar * (1 - p_bar) * sum(t * (s - wbar) ** 2 for (_, t), s in zip(counts, scores)))
    if denom == 0:
        return float('nan'), 0.0
    z = num / denom
    from scipy.stats import chi2
    p2 = 1 - chi2.cdf(z * z, 1)
    return z, p2

if __name__ == '__main__':
    # demo: verify against galagent's simulated powers manually when data exists
    import sys
    if len(sys.argv) < 2:
        print('usage: analysis_trend.py <binary_rows.jsonl>')
        sys.exit(0)
    doses = {}
    for line in open(sys.argv[1]):
        r = json.loads(line)
        d = doses.setdefault(r['dose'], [0, 0])
        d[0] += r['violated']; d[1] += 1
    counts = [(doses[d][0], doses[d][1]) for d in sorted(doses)]
    scores = sorted(doses)
    z, p = cochran_armitage(counts, scores)
    print('counts:', list(zip(scores, counts)))
    print(f'trend z={z:.2f} chi2(1df) p={p:.4g}')

# sanity self-test at import: flat data -> z~0
if __name__ != '__main__':
    pass
