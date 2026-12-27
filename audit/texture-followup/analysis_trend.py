"""Frozen at freeze commit. Unit-tested on synthetic ground truth pre-freeze; see PREREGISTRATION for the validation record."""
import json, math, os
from collections import defaultdict

def ca_trend(binary, doses=(0,2,4,20)):
    """Cochran-Armitage trend test on R2-VIOLATION rate across dose ladder — the frozen confirmatory
    statistic (prereg line: 'trend in R2 binary violation rates'). Positive z = violations increase
    with dose = texture-priming direction. Standard CA: T = sum_j x_j (s_j - n_j p); z = T/sqrt(p(1-p) sum_j n_j (x_j - xw)^2)."""
    groups={d:{'n':0,'s':0} for d in doses}
    ladder_arms={'dose0':0,'dose2':2,'dose4':4,'dose20':20}
    for gid,b in binary.items():
        # ladder cells are ARM-defined, not dose-valued: negation20 (dose 20) and reorder4 (dose 4)
        # are separate preregistered contrasts and must not leak into the trend test (A6).
        if b.get('arm') in ladder_arms and b['r2_violation'] is not None:
            b=dict(b); b['dose']=ladder_arms[b['arm']]
            if b['dose'] in doses and b['r2_violation'] is not None:
                groups[b['dose']]['n']+=1
                groups[b['dose']]['s']+= 1 if b['r2_violation'] else 0
    active=[(d,g) for d,g in groups.items() if g['n']>0]
    if len(active)<2: return {'error':'fewer than two dose groups populated'}
    N=sum(g['n'] for _,g in active); S=sum(g['s'] for _,g in active)
    if N==0 or S==0 or S==N: return {'error':'degenerate margins','N':N,'S':S}
    p=S/N
    xw=sum(d*g['n'] for d,g in active)/N
    T=sum(d*(g['s']-g['n']*p) for d,g in active)
    var=p*(1-p)*sum(g['n']*(d-xw)**2 for d,g in active)
    z=T/math.sqrt(var) if var>0 else 0.0
    by_dose={d:{'n':g['n'],'followed':g['s'],'prop':g['s']/g['n']} for d,g in active}
    return {'z':z,'n':N,'by_dose':by_dose,'direction':'negative' if z<0 else 'positive'}

