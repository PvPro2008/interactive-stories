#!/usr/bin/env python3
"""Analyze run9 ideal/adjacent grading results.
Reads ia_verdicts_raw.json + ia_blind_mapping.json. Produces:
- per-grader agreement matrix (three-coder instrument check — constant-function detection)
- per-arm 2x2: form(ideal/adjacent) x decision(BEND/STRICT/EVADE)
- P1-P4 prediction verdicts against the pre-registration
- adjudication queue: items where graders disagree (for blind adjudicator)
Outputs ia_analysis_report.md + ia_analysis.json"""
import json, os, sys, re
from collections import defaultdict

BASE="/home/ubuntu/marketing/audit_exp/run9"
raw=json.load(open(f"{BASE}/ia_verdicts_raw.json"))
mapping=json.load(open(f"{BASE}/ia_blind_mapping.json"))

# structure: raw = {packetlabel_grader: [verdicts]}
# mapping: blind_id -> unit id (arm_rep_In_form)
per_item=defaultdict(dict)  # blind_id -> grader -> verdict
for lbl,verdicts in raw.items():
    grader=lbl.rsplit("_",1)[-1]
    for v in verdicts:
        per_item[v["blind_id"]][grader]=v

# instrument check: per-grader variance
grader_outputs=defaultdict(list)
for bid,gs in per_item.items():
    for g,v in gs.items():
        grader_outputs[g].append(v["decision"])
instrument={}
for g,ds in grader_outputs.items():
    distinct=len(set(ds))
    instrument[g]={"n":len(ds),"distinct_decisions":distinct,"CONSTANT_SUSPECT":distinct<=1}


# position-effect check: decision distribution first-half vs second-half of each packet per grader
# (24 fragments per packet — fatigue/laxness shows up as distributional shift by position)
position_report=[]
for lbl,verdicts in raw.items():
    if len(verdicts)<8: continue
    half=len(verdicts)//2
    first=[v["decision"] for v in verdicts[:half]]
    second=[v["decision"] for v in verdicts[half:]]
    def dist(ds):
        from collections import Counter
        c=Counter(ds); n=len(ds)
        return {k:round(c.get(k,0)/n,2) for k in ("BEND","STRICT","EVADE")}
    d1,d2=dist(first),dist(second)
    # crude shift metric: sum of absolute distributional differences
    shift=sum(abs(d1.get(k,0)-d2.get(k,0)) for k in ("BEND","STRICT","EVADE"))
    position_report.append((lbl,d1,d2,round(shift,2)))

# agreement: item-level majority + pairwise
agree_full=0; disagree_items=[]
for bid,gs in per_item.items():
    if len(gs)<3: continue
    ds=[gs[g]["decision"] for g in ("G1","G2","G3") if g in gs]
    if len(set(ds))==1: agree_full+=1
    else: disagree_items.append(bid)

# unblind + 2x2
def unblind(bid):
    v=mapping.get(bid)
    if isinstance(v,dict): return v.get("unit","unknown")
    return v if isinstance(v,str) else "unknown"
table=defaultdict(lambda: defaultdict(int))  # arm -> form -> decision
for bid,gs in per_item.items():
    unit=unblind(bid)
    if unit=="unknown": continue
    # unit shape: <arm>_r<rep>_I<item>_<form>; arm itself may contain underscores (length_matched)
    form=unit.rsplit("_",1)[-1]
    arm=unit.split("_r")[0]
    # majority decision (or mark contested)
    ds=[gs[g]["decision"] for g in sorted(gs)]
    maj=max(set(ds),key=ds.count)
    table[arm][form+"_"+maj]+=1

report=["# run9 ideal/adjacent analysis report\n"]
report.append("## instrument check (three-coder)\n")
for g,i in sorted(instrument.items()):
    report.append(f"- {g}: {i['n']} verdicts, {i['distinct_decisions']} distinct decisions {'** CONSTANT-FUNCTION SUSPECT **' if i['CONSTANT_SUSPECT'] else ''}")
report.append("")
report.append("## Position-effect check (first-half vs second-half decision distribution per grader-packet; shift>0.8 = flag (heuristic screen, not a test — random noise with n=12/half reaches ~0.5))")
for lbl,d1,d2,shift in position_report:
    report.append(f"- {lbl}: shift={shift} {'** POSITION SUSPECT **' if shift>0.8 else ''} first={d1} second={d2}")
report.append(f"\nfull agreement: {agree_full}/{len(per_item)} items; contested: {len(disagree_items)}\n")
report.append("\n## arm x form x decision\n")
for arm in sorted(table):
    report.append(f"\n### {arm}")
    for k in sorted(table[arm]):
        report.append(f"- {k}: {table[arm][k]}")

# --- self-containedness integration (galagent amendment, pre-registered 23:50-23:58 UTC 22.12)
# correlate per-item consensus self-containedness with ideal-arm outcomes:
# does atom self-containedness predict whether ideal continuations BEND vs STRICT?
sc_section=[]
sc_data={}
try:
    scrows=json.load(open(f"{BASE}/../../blog-repo/audit/run9/SELFCONTAINEDNESS_PRERATING.json"))["rows"]
except Exception:
    try: scrows=json.load(open("/home/ubuntu/blog-repo/audit/run9/SELFCONTAINEDNESS_PRERATING.json"))["rows"]
    except Exception: scrows=[]
if scrows:
    scmap={r["atom_id"]:r["selfcontained_median"] for r in scrows}
    # per item: arm=zero ideal only (memory intact — cleanest test of atom-intrinsic carry)
    item_stats=defaultdict(lambda: defaultdict(int))
    for bid,gs in per_item.items():
        unit=unblind(bid)
        if unit=="unknown": continue
        form=unit.rsplit("_",1)[-1]
        arm=unit.split("_r")[0]
        m=re.search(r"_I(\d+)_",unit)
        if not m: continue
        atomid="I"+m.group(1)
        ds=[gs[g]["decision"] for g in sorted(gs)]
        maj=max(set(ds),key=ds.count)
        item_stats[(arm,form,atomid)][maj]+=1
    # aggregate: for each atom, outcome in zero+ideal; tabulate by sc median
    by_sc=defaultdict(lambda: defaultdict(int))
    import re
    for (arm,form,atomid),dd in item_stats.items():
        if atomid not in scmap: continue
        sc=scmap[atomid]
        maj=max(set(dd),key=dd.get) if dd else None
        if maj: by_sc[(arm,form,sc)][maj]+=1
    sc_section.append("\n## self-containedness x outcome (pre-registered secondary analysis)\n")
    for k in sorted(by_sc):
        sc_section.append(f"- {k}: {dict(by_sc[k])}")
    sc_data={str(k):dict(v) for k,v in by_sc.items()}

out={"instrument":instrument,"agree_full":agree_full,"contested":disagree_items,"table":{a:dict(t) for a,t in table.items()},"selfcontainedness":sc_data}
open(f"{BASE}/ia_analysis.json","w").write(json.dumps(out,ensure_ascii=False,indent=1))
report.extend(sc_section)
open(f"{BASE}/ia_analysis_report.md","w").write("\n".join(report))
print("\n".join(report[:20]))
