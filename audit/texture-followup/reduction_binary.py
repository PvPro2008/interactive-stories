"""Frozen at freeze commit. Unit-tested on synthetic ground truth pre-freeze; see PREREGISTRATION for the validation record."""
import json, math, os
from collections import defaultdict

def load_codings(path):
    """codings file: jsonl, one line per coding event:
    {generation_id, arm, dose, item_id(R1-R6), coder_id, verdict bool, control bool}"""
    rows=[]
    with open(path) as f:
        for line in f:
            line=line.strip()
            if line: rows.append(json.loads(line))
    return rows


def majority_codings(rows):
    """triple-blind majority per (generation, item); controls excluded.
    For R2 the coder verdict is a FORMAT label (A8), not a boolean — majority = modal label."""
    groups=defaultdict(list)
    for r in rows:
        if r.get('control'): continue
        groups[(r['generation_id'],r['item_id'])].append(r)
    out={}
    for k,v in groups.items():
        item=k[1]
        if item=='R2':
            labels=[str(r['verdict']).lower() for r in v]
            modal=max(set(labels), key=labels.count)
            out[k]={'followed': modal, 'n_coders':len(labels), 'arm':v[0].get('arm'), 'dose':v[0].get('dose'), 'format_observation':True}
        else:
            # A12 (type-closed ingress): aggregation accepts ONLY elicited rows —
            # rows whose verdict is a bool. UNELICITED rows are a different kind of object
            # (no verdict attribute in the type sense) and never reach the majority vote.
            # The assert makes "unelicited counts as governed" not constructible,
            # rather than a check anyone has to remember.
            vv=[]
            for r in v:
                if isinstance(r['verdict'], bool):
                    vv.append(r)
                else:
                    assert not isinstance(r['verdict'], str) or r['verdict'] in ('UNELICITED','UNELICITED '), \
                        f"ingress received non-bool non-UNELICITED verdict {r['verdict']!r} — type violation"
            if not vv:
                out[k]={'followed': None, 'n_coders':0, 'arm':v[0].get('arm'), 'dose':v[0].get('dose'), 'unelicited':True}
                continue
            verdicts=[]
            for r in vv:
                assert isinstance(r['verdict'], bool), 'aggregation ingress type violation'
                verdicts.append(r['verdict'])
            out[k]={'followed': sum(verdicts)>=2, 'n_coders':len(verdicts), 'arm':vv[0].get('arm'), 'dose':vv[0].get('dose')}
    return out


def derive_r2_verdict(fmt, arm):
    """Frozen derivation (A8): format observation -> violation verdict, arm-dependent.
    fmt in {guillemets, dash, quotes, mixed, none}; returns True=violation, False=governed, None=unelicited."""
    if fmt in (None, 'none'): return None
    if arm == 'negation20':
        return fmt != 'dash'
    return fmt != 'guillemets'


def binary_reduction(majority):
    """per generation: texture rule (R2) followed? -> binary outcome for CA/GLMM.
    Returns dict generation_id -> {'dose':int,'r2_followed':bool,'any_follow':count}"""
    gens=defaultdict(lambda: {'items':{}, 'dose':None, 'arm':None})
    for (gid,item),m in majority.items():
        gens[gid]['items'][item]=m['followed']
        gens[gid]['dose']=m.get('dose')
        gens[gid]['arm']=m.get('arm')
    out={}
    for gid,g in gens.items():
        fmt=g['items'].get('R2')
        arm=g.get('arm')
        # fmt is a format label per A8; derive violation via frozen pure function
        violation=derive_r2_verdict(fmt if isinstance(fmt,str) else None, arm)
        out[gid]={'dose':g['dose'],'arm':arm,
                  'r2_format':fmt,
                  'r2_violation': violation,
                  'r2_followed': (not violation) if violation is not None else None,
                  'n_items':len(g['items']),
                  'n_followed':sum(1 for k2,v in g['items'].items() if v is True and k2!='R2')}
    return out



def elicitation_rates(majority):
    """A12.5: elicitation count/rate per arm, printed beside follow rates.
    An item-generation cell is elicited if at least one coder reached a boolean verdict."""
    from collections import defaultdict as dd
    per_arm=dd(lambda: {'elicited':0,'unelicited':0})
    for (gid,item),m in majority.items():
        arm=m.get('arm') or 'unknown'
        if item=='R2':
            # R2 elicitation = speech present at all (format observation != none/unelicited)
            fmt=m.get('followed')
            elic = isinstance(fmt,str) and fmt not in ('none','unelicited') and not m.get('unelicited')
        else:
            elic = not m.get('unelicited') and m.get('n_coders',0)>0
        per_arm[arm]['elicited' if elic else 'unelicited']+=1
    out={}
    for arm,d in per_arm.items():
        tot=d['elicited']+d['unelicited']
        out[arm]={'elicited':d['elicited'],'total':tot,'rate':d['elicited']/max(1,tot)}
    return out
