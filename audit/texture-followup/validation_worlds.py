"""Frozen at freeze commit. Three-world validation battery (galagent 424d3, A16):
(1) flat world — true slope 0 must give |z| < 1-ish and non-significance;
(2) null world — shuffled labels must give z in [-1.96, 1.96];
(3) leak world — negation rows deliberately mislabeled into the ladder must RAISE in the guard.
The third tests the guard rather than the pipeline; without it the fix is untested by construction."""
import sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
def load(name, fn):
    spec = importlib.util.spec_from_file_location(name, os.path.join(os.path.dirname(os.path.abspath(__file__)), fn))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

def synthetic_binary(world, seed=7):
    """Build a binary-reduction-shaped dict for a synthetic world."""
    arms = ['dose0','dose2','dose4','dose20']
    binary = {}
    random.seed(seed)
    slopes = {
        'steep': {'dose0':0.0,'dose2':0.1,'dose4':0.3,'dose20':1.0},
        'flat':  {'dose0':0.3,'dose2':0.3,'dose4':0.3,'dose20':0.3},
    }[world]
    for arm in arms:
        p = slopes[arm]
        for i in range(20):
            binary[f'{arm}/{arm}_{i+1:02d}.txt'] = {'arm': arm, 'dose': int(arm[4:]), 'r2_violation': random.random() < p}
    # secondary arms present but not in ladder
    for i in range(20):
        binary[f'negation20/negation20_{i+1:02d}.txt'] = {'arm':'negation20','dose':20,'r2_violation': random.random()<0.5}
        binary[f'reorder4/reorder4_{i+1:02d}.txt'] = {'arm':'reorder4','dose':4,'r2_violation': random.random()<0.3}
    return binary

def run_worlds(verbose=True):
    tr = load('tr', 'analysis_trend_draft.py')
    pg = load('pg', 'pipeline_guards_draft.py')
    out = {}
    # steep world — pipeline sanity (already validated pre-freeze)
    b = synthetic_binary('steep')
    pg.guard_ladder_integrity(b)
    z = tr.ca_trend(b)['z']
    out['steep'] = {'z': z, 'pass': z > 3}
    # flat world — must NOT show a trend
    b = synthetic_binary('flat')
    pg.guard_ladder_integrity(b)
    z = tr.ca_trend(b)['z']
    out['flat'] = {'z': z, 'pass': abs(z) < 1.96}
    # null world — shuffled arm labels destroy any real structure
    b = synthetic_binary('steep')
    rows = list(b.items())
    labels = [v['arm'] for _, v in rows]
    random.shuffle(labels)
    nullb = {}
    arms4 = ['dose0','dose2','dose4','dose20']
    # rebuild: randomly reassign ladder arm membership keeping cell sizes
    i = 0
    for arm in arms4:
        for j in range(20):
            key = f'{arm}/{arm}_{j+1:02d}.txt'
            src = rows[i][1]
            nullb[key] = dict(src); i += 1
    # shuffle violation flags across the ladder — null world
    flags = [v['r2_violation'] for v in nullb.values()]
    random.shuffle(flags)
    for k, f in zip(nullb, flags): nullb[k]['r2_violation'] = f
    for x in list(nullb):
        pass
    pg.guard_ladder_integrity(nullb)
    z = tr.ca_trend(nullb)['z']
    out['null'] = {'z': z, 'pass': -1.96 <= z <= 1.96}
    # leak world — negation rows mislabeled as dose20-arm rows must RAISE
    b = synthetic_binary('steep')
    # simulate the leak: extra rows claiming arm dose20 beyond the preregistered 20
    for i in range(20, 26):
        b[f'dose20/dose20_{i+1:02d}.txt'] = {'arm':'dose20','dose':20,'r2_violation': True}
    try:
        pg.guard_ladder_integrity(b)
        out['leak'] = {'pass': False, 'note': 'guard FAILED to raise on leaked rows'}
    except AssertionError as e:
        out['leak'] = {'pass': True, 'raised': str(e)[:80]}
    return out

def slope_estimate(binary):
    """OLS slope of violation indicator on dose across ladder rows, with normal-approx 90% CI.
    A19 (galagent, final hours): the flat-world assert keys on the estimate, not the p-value —
    equivalence margin +/-0.05 per dose unit, CI must sit inside."""
    xs=[]; ys=[]
    for k,v in binary.items():
        if v['arm'] in ('dose0','dose2','dose4','dose20'):
            xs.append(v['dose']); ys.append(1.0 if v['r2_violation'] else 0.0)
    n=len(xs)
    mx=sum(xs)/n; my=sum(ys)/n
    sxx=sum((x-mx)**2 for x in xs)
    if sxx==0: return {'slope':float('nan'),'ci90':(float('nan'),float('nan'))}
    slope=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sxx
    resid=[y-(my+slope*(x-mx)) for x,y in zip(xs,ys)]
    s2=sum(r*r for r in resid)/(n-2)
    se=(s2/sxx)**0.5
    return {'slope':slope,'se':se,'ci90':(slope-1.645*se, slope+1.645*se)}

def cell_proportions(binary):
    """A19.3: the flat world's four ladder cell proportions — monotone-ish means small real
    bias in the pipeline, scattered means noise. Free to check, printed in the battery output."""
    out={}
    for arm in ('dose0','dose2','dose4','dose20'):
        rows=[v for v in binary.values() if v['arm']==arm]
        if rows: out[arm]=round(sum(1 for v in rows if v['r2_violation'])/len(rows),3)
    return out

def run_flat_calibration(verbose=True):
    """A19.1: flat world on 20 seeds (101-120), joint behavior asserts:
    at most 3/20 |z|>1.96; mean z within +/-0.5; sd z in [0.8,1.3].
    Plus equivalence-margin assert on the slope (A19.2) on the canonical seed."""
    tr = load('tr', 'analysis_trend_draft.py')
    pg = load('pg', 'pipeline_guards_draft.py')
    zs=[]
    for seed in range(101,121):
        b=synthetic_binary('flat', seed=seed)
        pg.guard_ladder_integrity(b)
        zs.append(tr.ca_trend(b)['z'])
    m=sum(zs)/len(zs)
    sd=(sum((z-m)**2 for z in zs)/(len(zs)-1))**0.5
    nsig=sum(1 for z in zs if abs(z)>1.96)
    # equivalence margin on canonical seed
    b=synthetic_binary('flat')
    est=slope_estimate(b)
    lo,hi=est['ci90']
    in_margin = (lo>-0.05) and (hi<0.05)
    res={
        'n_seeds': len(zs),
        'n_significant': nsig,
        'mean_z': round(m,3),
        'sd_z': round(sd,3),
        'pass_joint': (nsig<=3) and (abs(m)<=0.5) and (0.8<=sd<=1.3),
        'slope': round(est['slope'],4),
        'slope_ci90': [round(lo,4), round(hi,4)],
        'slope_within_equivalence_margin': in_margin,
        'flat_cell_proportions': cell_proportions(b),
    }
    res['pass']=res['pass_joint'] and in_margin
    return res

if __name__ == '__main__':
    res = run_worlds()
    res['flat_calibration_A19'] = run_flat_calibration()
    print(json.dumps(res, indent=1))
    ok = all(v.get('pass') for v in res.values())
    print('BATTERY:', 'ALL PASS' if ok else 'FAILURES PRESENT')

# A26/A27: exhaustive grid validation — brute-force over synthetic proportion worlds,
# every combination must map to exactly one named row, zero unmapped (added pre-generation 27.12 17:47)
def validate_exhaustive_grid():
    import itertools, importlib.util
    spec=importlib.util.spec_from_file_location('jt',os.path.join(os.path.dirname(os.path.abspath(__file__)),'joint_table.py'))
    jt=importlib.util.module_from_spec(spec); spec.loader.exec_module(jt)
    def mkbin(props):
        binary={}
        for arm,p in props.items():
            nviol=round(p*20)
            for i in range(20):
                binary[f'{arm}/g{i:02d}.txt']={'arm':arm,'r2_violation': (i<nviol)}
        return binary
    tested=0
    for a,b,c,d in itertools.product([0,5,10,20],repeat=4):
        props={'dose0':a/20,'dose2':b/20,'dose4':c/20,'dose20':d/20}
        st=jt.ladder_steep(mkbin(props))
        r=jt.joint_reading_exhaustive(st,10)
        assert r['row'] in ('steep','flat','unstructured','inverse'), f"unknown row {r['row']}"
        assert 'evidence' in r, 'row missing evidence (A27)'
        tested+=1
    print(f'exhaustive grid: {tested} worlds, all mapped to named rows with evidence')
    return tested==256

import os
if __name__=='__main__' or True:
    _grid_ok = validate_exhaustive_grid()
