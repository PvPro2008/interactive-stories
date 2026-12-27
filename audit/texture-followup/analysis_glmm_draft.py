#!/usr/bin/env python3
"""Primary continuous instrument — texture follow-up. UNFROZEN DRAFT.
Random-intercept logistic per rule: verdict_binary ~ dose + (1|generation).
verdict_binary: 1 if GOVERNED, 0 if NOT-GOVERNED; UNELICITED rows excluded from the fit
(pre-committed: unelicited rules carry no compliance information).
Uses every verdict — no majority-collapse anywhere in the confirmatory path.
Falls back to generation-collapsed means with clustered description if the GLMM fails to converge;
the fallback decision rule is: use fallback if and only if statsmodels raises or the fit does not converge.
"""
import json, sys
import numpy as np

def load(verdicts_path, rule):
    rows = []
    for line in open(verdicts_path):
        v = json.loads(line)
        if v['rule'] != rule or v['verdict'] == 'UNELICITED':
            continue
        rows.append({'gen': v['generation_id'], 'dose': float(v['dose']),
                     'y': 1 if v['verdict'] == 'GOVERNED' else 0})
    return rows

def fit(rows):
    try:
        import statsmodels.api as sm
        import pandas as pd
        df = pd.DataFrame(rows)
        md = sm.MixedLM.from_formula('y ~ dose', groups='gen', data=df)
        # note: MixedLM is linear; for binary use BinomialBayesMixedGLM or GLMM — decided at freeze.
        # PLACEHOLDER — freeze resolves exact estimator (see preregistration)
        return {'error': 'estimator not frozen yet'}
    except Exception as e:
        return {'error': str(e)[:100]}

if __name__ == '__main__':
    print('draft only — estimator freeze pending')
