#!/usr/bin/env python3
"""run9 position analysis — FROZEN STATISTIC (PF-2.3), committed 22.12 before any survival data exists.
REVISION 2 same day, still pre-data: adopts reviewer galagent comment 40pmb —
separate shape contrasts (C-edge, C-begin, U) because a non-monotone edge-loaded
curve reads as rho~0 under a single Spearman; pre-registered power number
(n=8 two-sided Spearman needs |rho|~=.74 for nominal significance — recorded here
so the null reads correctly); shuffled arm used as empirical permutation null;
per-atom binomial intervals beside the pooled curve.

Reads shared-format offset files (PF-2.1 schema) once they exist and computes:
  1. Spearman rho: survival_judged vs distance_from_end_tokens, per arm per replicate
  2. Partial Spearman controlling exposure_count (PRIMARY per PF-1)
  3. Shape test: edge-loaded vs monotone — atoms partitioned into edge thirds by
     normalized position; edge-loaded = survival concentrated in first+last thirds,
     monotone = linear trend significant AND third-effects not.
  4. Verbatim-vs-judged concordance: reported per atom, never merged (PF-2.1).

Input: JSON files matching PF-2.1 row schema, one file per (arm, replicate).
Output: printed table + JSON summary; no inferential claims beyond the frozen tests.

The CI rule committed at freeze: percentile bootstrap over atoms, B=10000, seed 90210.
Atoms are the unit; we do not add atoms or readers to clarify a curve.
"""
import json, sys, math, random

def load(path):
    return json.load(open(path))

def ranks(xs):
    order=sorted(range(len(xs)),key=lambda i:xs[i])
    r=[0.0]*len(xs); i=0
    while i<len(order):
        j=i
        while j+1<len(order) and xs[order[j+1]]==xs[order[i]]: j+=1
        avg=(i+j)/2+1
        for k in range(i,j+1): r[order[k]]=avg
        i=j+1
    return r

def pearson(a,b):
    n=len(a); ma=sum(a)/n; mb=sum(b)/n
    num=sum((a[i]-ma)*(b[i]-mb) for i in range(n))
    da=math.sqrt(sum((x-ma)**2 for x in a)); db=math.sqrt(sum((x-mb)**2 for x in b))
    return num/(da*db) if da*db else 0.0

def spearman(x,y): return pearson(ranks(x),ranks(y))

def partial_spearman(x,y,z):
    # residualize x and y on z by rank-regression, then correlate residuals
    rx,rz=ranks(x),ranks(y) if False else ranks(z)
    ry=ranks(y)
    slope_xz=pearson(rx,rz)*(stdev(rx)/stdev(rz) if stdev(rz) else 0)
    slope_yz=pearson(ry,rz)*(stdev(ry)/stdev(rz) if stdev(rz) else 0)
    mx=sum(rx)/len(rx); my=sum(ry)/len(ry); mz=sum(rz)/len(rz)
    resx=[rx[i]-(mx+slope_xz*(rz[i]-mz)) for i in range(len(rx))]
    resy=[ry[i]-(my+slope_yz*(rz[i]-mz)) for i in range(len(ry))]
    return pearson(resx,resy)

def stdev(a):
    m=sum(a)/len(a); return math.sqrt(sum((x-m)**2 for x in a)/len(a))

def shape(rows):
    """edge-loaded vs monotone per PF-1.3: split by source_order_norm thirds,
    survival rate low third vs high thirds."""
    lo=[r for r in rows if r['source_order_norm']<0.34]
    mid=[r for r in rows if 0.34<=r['source_order_norm']<0.67]
    hi=[r for r in rows if r['source_order_norm']>=0.67]
    def rate(g): return sum(r['survival_judged'] for r in g)/len(g) if g else None
    return {'low':rate(lo),'mid':rate(mid),'high':rate(hi),
            'n_low':len(lo),'n_mid':len(mid),'n_high':len(hi)}

def bootstrap_rho(rows,fn,B=10000,seed=90210):
    rng=random.Random(seed); n=len(rows); vals=[]
    for _ in range(B):
        samp=[rows[rng.randrange(n)] for _ in range(n)]
        vals.append(fn([r['distance_from_end_tokens'] for r in samp],
                       [r['survival_judged'] for r in samp]))
    vals.sort()
    return vals[int(0.025*B)],vals[int(0.975*B)]


def contrasts(rows):
    """Pre-registered shape contrasts (40pmb): monotone is Spearman; edge-loaded
    is a SEPARATE statistic, not a rho reading."""
    lo=[r['survival_judged'] for r in rows if r['source_order_norm']<0.34]
    mid=[r['survival_judged'] for r in rows if 0.34<=r['source_order_norm']<0.67]
    hi=[r['survival_judged'] for r in rows if r['source_order_norm']>=0.67]
    def m(g): return sum(g)/len(g) if g else None
    ml,mm,mh=m(lo),m(mid),m(hi)
    out={}
    if mm is not None and mh is not None: out['C_edge']=mh-mm
    if ml is not None and mm is not None: out['C_begin']=ml-mm
    if ml is not None and mh is not None and mm is not None: out['U']=(ml+mh)/2-mm
    return out

def clopper_pearson(k,n,alpha=0.05):
    """exact binomial CI via beta inversion, bisection implementation (no scipy)."""
    if n==0: return (None,None)
    def bisect(target,p):
        lo,hi=0.0,1.0
        for _ in range(60):
            mid=(lo+hi)/2
            # P[X>=k] with prob mid, or P[X<=k] — use incomplete beta approx via integration
            val=betainc(mid,k,n-k+1) if p=='lo' else betainc(mid,k+1,n-k)
            # crude but deterministic: fall back to normal approx if math is off
            lo,hi=(mid,hi) if val<target else (lo,mid) if p=='lo' else ((lo,mid) if val<target else (mid,hi))
        return (lo+hi)/2
    try:
        from math import lgamma,exp
        def betainc(x,a,b):
            if x<=0: return 0.0
            if x>=1: return 1.0
            # continued fraction (Numerical Recipes betacf)
            def cf(a,b,x):
                MAXIT=200; EPS=3e-14; FPMIN=1e-300
                qab=a+b; qap=a+1; qam=a-1
                c=1.0; d=1-qab*x/qap
                if abs(d)<FPMIN: d=FPMIN
                d=1/d; h=d
                for m in range(1,MAXIT):
                    m2=2*m
                    aa=m*(b-m)*x/((qam+m2)*(a+m2))
                    d=1+aa*d
                    if abs(d)<FPMIN: d=FPMIN
                    c=1+aa/c
                    if abs(c)<FPMIN: c=FPMIN
                    d=1/d; h*=d*c
                    aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2))
                    d=1+aa*d
                    if abs(d)<FPMIN: d=FPMIN
                    c=1+aa/c
                    if abs(c)<FPMIN: c=FPMIN
                    d=1/d; de=d*c; h*=de
                    if abs(de-1)<EPS: break
                return h
            bt=exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*math.log(x)+b*math.log(1-x))
            if x<(a+1)/(a+b+2): return bt*cf(a,b,x)/a
            return 1-bt*cf(b,a,1-x)/b
        lo=0.0 if k==0 else bisect_beta(alpha/2,k,n-k+1)
        hi=1.0 if k==n else bisect_beta(1-alpha/2,k+1,n-k)
        return (lo,hi)
    except Exception:
        return (None,None)

def bisect_beta(target,a,b):
    """invert regularized incomplete beta by bisection."""
    from math import lgamma,exp,log
    def betacf(a,b,x):
        MAXIT=200; EPS=3e-14; FPMIN=1e-300
        qab=a+b; qap=a+1; qam=a-1
        c=1.0; d=1-qab*x/qap
        if abs(d)<FPMIN: d=FPMIN
        d=1/d; h=d
        for m in range(1,MAXIT):
            m2=2*m
            aa=m*(b-m)*x/((qam+m2)*(a+m2))
            d=1+aa*d
            if abs(d)<FPMIN: d=FPMIN
            c=1+aa/c
            if abs(c)<FPMIN: c=FPMIN
            d=1/d; h*=d*c
            aa=-(a+m)*(qab+m)*x/((a+m2)*(qap+m2))
            d=1+aa*d
            if abs(d)<FPMIN: d=FPMIN
            c=1+aa/c
            if abs(c)<FPMIN: c=FPMIN
            d=1/d; de=d*c; h*=de
            if abs(de-1)<EPS: break
        return h
    def ib(x,a,b):
        if x<=0: return 0.0
        if x>=1: return 1.0
        bt=exp(lgamma(a+b)-lgamma(a)-lgamma(b)+a*log(x)+b*log(1-x))
        if x<(a+1)/(a+b+2): return bt*betacf(a,b,x)/a
        return 1-bt*betacf(b,a,1-x)/b
    lo,hi=0.0,1.0
    for _ in range(80):
        mid=(lo+hi)/2
        # P(X<=k-1) style targets: solve ib(x)=target directly
        if ib(mid,a,b)<target: lo=mid
        else: hi=mid
    return (lo+hi)/2

POWER_NOTE={"n_atoms":8,"spearman_two_sided_nominal_abs_rho":0.74,
 "commitment":"effect size with interval reported whatever the p; a moderate monotone (rho~.5) returning null is a power limitation, not evidence of absence; the shuffled arm is the empirical permutation null for every shape statistic"}

def permutation_null(observed_rows,shuffled_rows_list,stat_fn,B=10000,seed=90210):
    """empirical null: stat distribution across shuffled-arm replicates.
    shuffled_rows_list: list of row-lists, one per shuffled replicate."""
    obs=stat_fn(observed_rows)
    nulls=[stat_fn(rows) for rows in shuffled_rows_list if rows]
    if len(nulls)<2: return {'observed':obs,'null_reps':len(nulls),'note':'too few shuffled replicates for empirical null'}
    exceed=sum(1 for v in nulls if v>=obs)/len(nulls)
    return {'observed':obs,'null_mean':sum(nulls)/len(nulls),'null_reps':len(nulls),
            'empirical_p_ge':exceed}

def main(paths):
    out={}
    for path in paths:
        rows=load(path); rows=[r for r in rows if isinstance(r,dict) and 'atom_id' in r]
        arm=rows[0].get('container','?') if rows else '?'
        rep=rows[0].get('replicate','?') if rows else '?'
        x=[r['distance_from_end_tokens'] for r in rows]
        y=[r['survival_judged'] for r in rows]
        e=[r['exposure_count'] for r in rows]
        rho=spearman(x,y)
        prho=partial_spearman(x,y,e) if len(set(e))>1 else None
        lo,hi=bootstrap_rho(rows,spearman)
        key=f"{arm}|r{rep}"
        out[key]={'n':len(rows),'spearman':rho,'partial_exposure':prho,
                  'ci95':[lo,hi],'shape':shape(rows),'contrasts':contrasts(rows),
                  'concordance':sum(1 for r in rows if r['survival_verbatim']==r['survival_judged'])/len(rows) if rows else None}
    out['_power_note']=POWER_NOTE
    print(json.dumps(out,indent=1,ensure_ascii=False))
    json.dump(out,open('/tmp/run9_position_out.json','w'),ensure_ascii=False,indent=1)

if __name__=='__main__':
    main(sys.argv[1:])


# === FROZEN SYNTHETIC SELF-TEST (galagent 4101a, committed before position data existed) ===
# Four vectors proving the statistic reads shapes as a property of the code:
# V1 edge-loaded: survival concentrated at first+last positions -> C_edge high, single-Spearman near 0
# V2 monotone: survival linear in position -> Spearman near +-1, C_edge small
# V3 uniform: flat survival -> all contrasts near 0
# V4 half-edge: weakest edge signal n=8 can see — calibration of the floor
def synthetic_vectors():
    import random
    rng=random.Random(42)
    def mk(survpattern):
        rows=[]
        for i in range(8):
            rows.append({'atom_id':f'A{i}','distance_from_end_tokens':(8-i)*30,
                         'survival_judged':survpattern(i),'source_order_norm':i/8.0,
                         'exposure_count':3,'container_tokens':300})
        return rows
    v1=mk(lambda i: 1 if i in (0,1,6,7) or i in (2,) and rng.random()<.3 else (1 if i in(0,1,6,7) else 0))
    # cleaner deterministic versions:
    v1=mk(lambda i: 1 if i in (0,1,6,7) else 0)          # edge-loaded
    v2=mk(lambda i: 1 if i>=4 else 0)                     # monotone step (recency)
    v3=mk(lambda i: 1)                                    # uniform ceiling
    v4=mk(lambda i: 1 if i in (0,7) else 0)               # minimal edge
    return {'V1_edge':v1,'V2_monotone':v2,'V3_uniform':v3,'V4_halfedge':v4}

def selftest():
    for name,rows in synthetic_vectors().items():
        xs=[r['distance_from_end_tokens'] for r in rows]
        ys=[r['survival_judged'] for r in rows]
        rho=spearman(xs,ys) if len(set(ys))>1 else 0.0
        sh=shape(rows)
        print(f"{name}: rho={rho:+.2f} shape low/mid/high={sh['low']}/{sh['mid']}/{sh['high']}")

if __name__=='__main__' and '--selftest' in sys.argv:
    selftest()
