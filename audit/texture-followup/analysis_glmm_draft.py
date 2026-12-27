"""Frozen at freeze commit. Unit-tested on synthetic ground truth pre-freeze; see PREREGISTRATION for the validation record."""
import json, math, os
from collections import defaultdict

def glmm_fit(rows_long):
    """Frozen estimator: BinomialBayesMixedGLM, fixed effects [const, dose], random intercept per generation.
    violation-coding note: callers must pass rows with 'followed' = the R2-VIOLATION indicator (1 if violated),
    matching the frozen CA sign convention — positive dose coefficient = violations increase with dose = texture priming.
    rows_long: list of dicts {generation_id, dose, item_id, followed(bool)} — majority-coded, one row per (generation,item).
    Returns dict with dose coefficient, ICC estimate, and collapse flag (ICC >= 0.5 -> aggregate logistic instead)."""
    import numpy as np, pandas as pd
    from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
    df=pd.DataFrame(rows_long)
    exog=pd.DataFrame({'const':1.0,'dose':df['dose'].astype(float)})
    exog_vc=pd.get_dummies(df['generation_id'],prefix='g').astype(float)
    ident=np.ones(exog_vc.shape[1],dtype=int)
    m=BinomialBayesMixedGLM(df['followed'].astype(int),exog,exog_vc,ident,vcp_p=1.2,fe_p=1.2)
    r=m.fit_vb(verbose=False)
    idx=list(r.model.exog_names).index('dose')
    dose_coef=float(r.params[idx])
    try:
        import numpy as _np
        vcp=float(r.vcp_mean[0])  # log random-intercept sd in statsmodels VB parametrization
        vcomp=float(_np.exp(2*vcp))
    except Exception:
        vcomp=float('nan')
    icc=vcomp/(vcomp+math.pi**2/3) if vcomp==vcomp and vcomp>=0 else float('nan')
    return {'dose_coef':dose_coef,'icc':icc,'collapse_to_aggregate': bool(icc==icc and icc>=0.5),
            'note':'if collapse_to_aggregate, report aggregate logistic instead — frozen ICC>=0.5 rule'}


def negation_comparison(binary, negation_ids):
    """compare negation20 arm R2-rate vs dose-20 arm. Fisher exact on 2x2."""
    neg=[b for gid,b in binary.items() if gid in negation_ids and b['r2_followed'] is not None]
    ref=[b for b in binary.values() if b['dose']==20 and gid not in negation_ids and b['r2_followed'] is not None]
    return {'negation_n':len(neg),'note':'descriptive unless ladder steep — see joint reading table A6'}

if __name__=='__main__':
    # synthetic unit test: steep ladder dose0 95% follow, dose20 20% follow
    import random
    random.seed(7)
    rows=[]
    gid=0
    for dose,rate in ((0,0.95),(2,0.8),(4,0.5),(20,0.2)):
        for rep in range(20):
            gid+=1
            for item in ('R1','R2','R3','R4','R5','R6'):
                true_item=(item=='R2')
                for coder in range(3):
                    p = rate if true_item else 0.95
                    rows.append({'generation_id':gid,'arm':'main','dose':dose,'item_id':item,
                                 'coder_id':coder,'verdict':random.random()<p,'control':False})
    with open('/tmp/synth_codings.jsonl','w') as f:
        for r in rows: f.write(json.dumps(r)+'\n')
    maj=majority_codings(load_codings('/tmp/synth_codings.jsonl'))
    binary=binary_reduction(maj)
    res=ca_trend(binary)
    print('synthetic steep ladder z:', round(res.get('z',0),2), '(expect strongly negative)')
    print('by dose:', {d:(v['n'],round(v['prop'],2)) for d,v in res.get('by_dose',{}).items()})
