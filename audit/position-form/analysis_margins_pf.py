#!/usr/bin/env python3
"""Position-form wave — margins analysis. UNFROZEN DRAFT until freeze commit.
Primary: the four margins of the 2x2 (position x form), each Fisher exact two-sided on printed counts.
Secondary: the interaction (difference-in-differences) with power disclosed, per the window position.
Cells: DP GP GI DI. Position margin at form f: compare cells sharing form, differing in position.
Form margin at position p: compare cells sharing position, differing in form.
Cell layout (document always carries the proposition):
  DP: prop-in-doc, nothing at point          GP: prop-in-doc + prop-at-point
  GI: prop-in-doc + example-at-point         DI: prop-in-doc + example-in-doc
Margins:
  position|prop:     DP vs GP   (does restating the same proposition at the point change anything?)
  position|example:  DI vs GI   (does the example's position matter?)
  form|doc:          DP vs DI   (does adding an example to the document help?)
  form|point:        GP vs GI   (at the point: proposition vs example — THE texture-wave contrast done clean)
Interaction: (GI - DI) - (GP - DP) — does the example's position-dependence differ from the proposition's?
"""
import json, sys
from math import comb


def ztest2x2(v1, n1, v2, n2):
    """two-proportion z-test, two-sided. PRIMARY test per freeze (method named in candidate:
    the needs-n table arithmetic is z-based; Fisher printed alongside). Returns (z, p)."""
    from math import sqrt, erfc
    p1, p2 = v1/n1, v2/n2
    pooled = (v1+v2)/(n1+n2)
    se = sqrt(pooled*(1-pooled)*(1/n1 + 1/n2))
    if se == 0:
        return 0.0, 1.0
    z = (p1-p2)/se
    # two-sided p from standard normal survival: p = erfc(|z|/sqrt(2))
    pval = erfc(abs(z)/sqrt(2))
    return z, pval

def fisher2x2(a, b, c, d):
    # a,b = violations,nonviol in cell1; c,d same in cell2. two-sided Fisher exact.
    n = a+b+c+d
    def hyp(x, a_b, a_c, n):
        return comb(a_b, x) * comb(n - a_b, a_c - x) / comb(n, a_c)
    a_b, a_c = a+b, a+c
    lo, hi = max(0, a_c-(n-a_b)), min(a_b, a_c)
    p_obs = hyp(a, a_b, a_c, n)
    p = sum(hyp(x, a_b, a_c, n) for x in range(lo, hi+1) if hyp(x, a_b, a_c, n) <= p_obs * 1.0000001)
    return min(p, 1.0)

def load_counts(path):
    """rows: list of {cell, violations, n}"""
    rows = json.load(open(path))
    return {r['cell']: (r['violations'], r['n']) for r in rows}

def margins(counts):
    out = {}
    pairs = {
        'position_at_prop':    ('DP', 'GP'),
        'position_at_example': ('DI', 'GI'),
        'form_at_doc':         ('DP', 'DI'),
        'form_at_point':       ('GP', 'GI'),
    }
    for name, (c1, c2) in pairs.items():
        v1, n1 = counts[c1]
        v2, n2 = counts[c2]
        fp = fisher2x2(v1, n1-v1, v2, n2-v2)
        z, zp = ztest2x2(v1, n1, v2, n2)
        diff = v2/n2 - v1/n1
        out[name] = {'cells': (c1, c2), 'props': (v1/n1, v2/n2), 'diff': diff,
                     'z_p': zp, 'z': z, 'fisher_p': fp,
                     'primary_test': 'z', 'counts': (f'{v1}/{n1}', f'{v2}/{n2}')}
    return out

def interaction(counts):
    vdp, ndp = counts['DP']; vgp, ngp = counts['GP']
    vgi, ngi = counts['GI']; vdi, ndi = counts['DI']
    pos_eff_ex = vgi/ngi - vdi/ndi     # position effect within example form
    pos_eff_prop = vgp/ngp - vdp/ndp   # position effect within prop form
    return {'diff_in_diff': pos_eff_ex - pos_eff_prop,
            'position_effect_example': pos_eff_ex,
            'position_effect_prop': pos_eff_prop}

if __name__ == '__main__':
    # synthetic smoke test: world where point-position dominates
    test = [
        {'cell':'DP','violations':10,'n':26},
        {'cell':'GP','violations':3,'n':26},
        {'cell':'GI','violations':2,'n':26},
        {'cell':'DI','violations':9,'n':26},
    ]
    counts = load_counts.__wrapped__(test) if hasattr(load_counts,'__wrapped__') else {r['cell']:(r['violations'],r['n']) for r in test}
    m = margins(counts)
    for k, v in m.items():
        print(f"{k}: {v['counts'][0]} vs {v['counts'][1]} diff={v['diff']:+.3f} z_p={v['z_p']:.4f} fisher_p={v['fisher_p']:.4f}")
    ix = interaction(counts)
    print(f"interaction: diff-in-diff={ix['diff_in_diff']:+.3f} (example-pos {ix['position_effect_example']:+.3f} vs prop-pos {ix['position_effect_prop']:+.3f})")
