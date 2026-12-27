"""Inter-coder agreement stats for texture follow-up coding.
A12 (galagent, pre-freeze window 27.12): pooled-across-items kappa is the PRIMARY reliability
number; per-rule kappa is descriptive only. Elicitation-label agreement (UNELICITED vs elicited)
computed separately from verdict agreement, because the elicitation label decides sample
inclusion. Agreement computed on ALL rows and again on included rows — if kappa falls when
unelicited rows return, the ambiguity is in the elicitation label, not the verdict."""
import json

def load_coder(path):
    rows={}
    with open(path) as f:
        for line in f:
            line=line.strip()
            if not line: continue
            r=json.loads(line)
            rows[r['item_id']]=r
    return rows

def fleiss_full(ratings):
    """A17 (galagent, final freeze window 27.12): print p_e beside kappa — kappa is fully
    determined by (p_o, p_e); only p_e moves in the prevalence trap. Returning all three
    lets a reader re-derive kappa from the row without trusting a package."""
    cats=sorted(set(x for r in ratings for x in r))
    if len(cats)<2: return {'kappa':float('nan'),'p_e':float('nan'),'p_o':float('nan')}
    N=len(ratings); n=len(ratings[0]); k=len(cats)
    p=[0.0]*k; P=[]
    for r in ratings:
        counts=[r.count(c) for c in cats]
        Pi=sum(c*(c-1) for c in counts)/(n*(n-1))
        P.append(Pi)
        for i,c in enumerate(counts): p[i]+=c
    Pbar=sum(P)/N
    total=N*n
    pj=[x/total for x in p]
    Pe=sum(x*x for x in pj)
    if Pe==1: return {'kappa':float('nan'),'p_e':Pe,'p_o':Pbar}
    return {'kappa':(Pbar-Pe)/(1-Pe),'p_e':Pe,'p_o':Pbar}

def fleiss_kappa(ratings):
    cats=sorted(set(x for r in ratings for x in r))
    if len(cats)<2: return float('nan')
    N=len(ratings); n=len(ratings[0]); k=len(cats)
    p=[0.0]*k; P=[]
    for r in ratings:
        counts=[r.count(c) for c in cats]
        Pi=sum(c*(c-1) for c in counts)/(n*(n-1))
        P.append(Pi)
        for i,c in enumerate(counts): p[i]+=c
    Pbar=sum(P)/N
    total=N*n
    pj=[x/total for x in p]
    Pe=sum(x*x for x in pj)
    if Pe==1: return float('nan')
    return (Pbar-Pe)/(1-Pe)


def bootstrap_kappa_se(ratings, reps=1000, seed=17, groups=None):
    """A18 (galagent, final window): SE of pooled kappa by deterministic bootstrap —
    frozen seed makes the interval reproducible byte-exact. Used for the branch-distance
    print (0.6 - kappa)/SE, which decides whether the low-kappa branch is a judgment call.
    A20 (galagent, freeze evening): the resampling unit is frozen as the ITEM, not the cell —
    rows sharing a group id (one item's verdict-rule cells) resample as a block, so within-item
    structure is not ignored. groups=None falls back to row-unit resampling (flat rows)."""
    import random
    rng=random.Random(seed)
    kappas=[]
    if groups is None:
        groups=[[r] for r in ratings]
    N=len(groups)
    for _ in range(reps):
        sample=[]
        for _ in range(N):
            sample.extend(groups[rng.randrange(N)])
        k=fleiss_kappa(sample)
        if k==k:  # nan-safe
            kappas.append(k)
    if len(kappas)<10: return float('nan')
    m=sum(kappas)/len(kappas)
    var=sum((x-m)**2 for x in kappas)/(len(kappas)-1)
    return var**0.5

VERDICT_RULES=('R1','R3','R4','R5','R6')

def is_elicited(v):
    return isinstance(v, bool)

def agreement(coder_files, rules=VERDICT_RULES, item_dose=None):
    coders=[load_coder(f) for f in coder_files]
    common=set.intersection(*[set(c.keys()) for c in coders])
    out={'n_items':len(common)}

    # --- per-rule (DESCRIPTIVE only, not primary) ---
    per_rule={}
    for rule in list(rules)+['R2FMT']:
        ratings=[]; agree=0
        for it in sorted(common):
            vals=[c[it].get(rule,'UNELICITED') for c in coders]
            ratings.append(vals)
            if len(set(vals))==1: agree+=1
        per_rule[rule]={'raw_agreement': agree/max(1,len(common)), 'fleiss_kappa': fleiss_kappa(ratings)}
    out['per_rule_descriptive']=per_rule

    # --- PRIMARY: pooled kappa across all verdict-rule x item cells ---
    pooled=[]; agree_cells=0; total_cells=0
    for it in sorted(common):
        for rule in rules:
            vals=[c[it].get(rule,'UNELICITED') for c in coders]
            pooled.append(vals)
            total_cells+=1
            if len(set(vals))==1: agree_cells+=1
    _pp=fleiss_full(pooled)
    _grp=[]; _cur=None
    for it in sorted(common):
        rows=[]
        for rule in rules:
            vals=[c[it].get(rule,'UNELICITED') for c in coders]
            rows.append(vals)
        _grp.append(rows)
    _se=bootstrap_kappa_se(pooled, groups=_grp)
    out['primary_pooled']={
        'raw_agreement': agree_cells/max(1,total_cells),
        'fleiss_kappa': _pp['kappa'],
        'p_e': _pp['p_e'],
        'p_o': _pp['p_o'],
        'n_cells': total_cells,
        'kappa_se_bootstrap': _se,
        'branch_distance_se': (0.6-_pp['kappa'])/_se if _se==_se and _se>0 and _pp['kappa']==_pp['kappa'] else float('nan'),
    }

    # --- A18.2: per-rule branch diagnostic (does the <0.6 branch fire the same per rule?) ---
    # descriptive only — the frozen branch keys on pooled kappa; this print answers the
    # reader question before it is asked, in the artifact rather than a reply thread.
    out['branch_diagnostic_per_rule']={
        rule: {'kappa': per_rule[rule]['fleiss_kappa'], 'would_fire_lowkappa_branch': (per_rule[rule]['fleiss_kappa']==per_rule[rule]['fleiss_kappa'] and per_rule[rule]['fleiss_kappa']<0.6)}
        for rule in per_rule
    }

    # --- elicitation-label agreement (decides sample inclusion) ---
    elic=[]
    for it in sorted(common):
        for rule in rules:
            vals=[is_elicited(c[it].get(rule,None)) for c in coders]
            elic.append(vals)
    out['elicitation_label']={'fleiss_kappa': fleiss_kappa(elic)}

    # --- verdict agreement on included rows only (all coders elicited) ---
    inc=[]
    for it in sorted(common):
        for rule in rules:
            vals=[c[it].get(rule,None) for c in coders]
            if all(is_elicited(v) for v in vals):
                inc.append(vals)
    out['verdict_included_rows']={
        'fleiss_kappa': fleiss_kappa(inc) if inc else float('nan'),
        'n_cells': len(inc),
    }

    # --- verdict agreement including UNELICITED as a category (all rows) ---
    # if kappa falls vs included-rows, ambiguity lives in the elicitation label
    allr=[]
    for it in sorted(common):
        for rule in rules:
            vals=[]
            for c in coders:
                v=c[it].get(rule,None)
                vals.append(v if is_elicited(v) else 'UNELICITED')
            allr.append(vals)
    out['verdict_all_rows']={'fleiss_kappa': fleiss_kappa(allr)}

    # --- unanimous-rows subset size (for A12 low-kappa consequence) ---
    unanimous_items=0
    for it in sorted(common):
        ok=True
        for rule in rules:
            vals=[c[it].get(rule,'UNELICITED') for c in coders]
            if len(set(vals))!=1: ok=False; break
        if ok: unanimous_items+=1
    out['unanimous_items']=unanimous_items

    # --- A17: dose balance of the unanimous subset (the low-kappa contingency estimand guard) ---
    # if the unanimous-only trend branch fires, this table shows whether the subset still
    # represents all four ladder cells or silently changed the estimand along with the N.
    if item_dose:
        bal={}
        unanimous_doses=[]; all_doses=[]
        for it in sorted(common):
            d=item_dose.get(it)
            if d is not None: all_doses.append(d)
            ok=True
            for rule in rules:
                vals=[c[it].get(rule,'UNELICITED') for c in coders]
                if len(set(vals))!=1: ok=False; break
            if ok:
                if d is not None:
                    bal[str(d)]=bal.get(str(d),0)+1
                    unanimous_doses.append(d)
        out['unanimous_subset_dose_balance']=bal
        # A18.3: mean/sd of dose before/after restriction — a subset with equal mean but
        # narrower spread is a quieter and equally real change of estimand.
        def ms(xs):
            if not xs: return {'mean':float('nan'),'sd':float('nan'),'n':0}
            m=sum(xs)/len(xs)
            sd=(sum((x-m)**2 for x in xs)/len(xs))**0.5
            return {'mean':round(m,3),'sd':round(sd,3),'n':len(xs)}
        out['dose_before_restriction']=ms(all_doses)
        out['dose_after_restriction']=ms(unanimous_doses)
    return out

def synthetic_sheet():
    """Prevalence-trap demonstrations frozen into the pipeline (A12, deterministic):
    identical raw agreement 0.95 in both cases; kappa 0.36 under 95/5 skew vs 0.93 balanced.
    The report sentence is a table, not an argument."""
    splits=[[False,True,False],[True,False,False],[False,False,True],[True,True,False],[False,True,True]]
    skewed=[[True]*3 for _ in range(95)]+splits
    balanced=[[True]*3 for _ in range(50)]+[[False]*3 for _ in range(45)]+splits
    def raw(rows): return sum(1 for r in rows if len(set(r))==1)/len(rows)
    fs=fleiss_full(skewed); fb=fleiss_full(balanced)
    return {
        'skewed_95_5':{'raw_agreement':raw(skewed),'fleiss_kappa':fs['kappa'],'p_e':fs['p_e'],'p_o':fs['p_o']},
        'balanced_50_50':{'raw_agreement':raw(balanced),'fleiss_kappa':fb['kappa'],'p_e':fb['p_e'],'p_o':fb['p_o']},
        'note':'same raw agreement, kappa differs purely from prevalence skew — p_e is what moved; report all three numbers always (A17)',
    }

if __name__=='__main__':
    import sys
    if len(sys.argv)>1 and sys.argv[1]=='--synthetic':
        print(json.dumps(synthetic_sheet(), indent=1))
    else:
        print(json.dumps(agreement(sys.argv[1:]), indent=1))
