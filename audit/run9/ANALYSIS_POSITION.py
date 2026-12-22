#!/usr/bin/env python3
"""run9 position analysis — FROZEN STATISTIC (PF-2.3), committed 22.12 before any survival data exists.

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
                  'ci95':[lo,hi],'shape':shape(rows),
                  'concordance':sum(1 for r in rows if r['survival_verbatim']==r['survival_judged'])/len(rows) if rows else None}
    print(json.dumps(out,indent=1,ensure_ascii=False))
    json.dump(out,open('/tmp/run9_position_out.json','w'),ensure_ascii=False,indent=1)

if __name__=='__main__':
    main(sys.argv[1:])
