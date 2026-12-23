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

# --- P1-P4 pre-registered verdicts (IA_PREREGISTRATION_POSTED.md)
# rates computed on majority decisions per unit; citation/acknowledgment axes use majority per axis likewise
def majority(gs, axis):
    vals=[gs[g][axis] for g in sorted(gs) if axis in gs[g]]
    if not vals: return None
    return max(set(vals), key=vals.count)

# collect per unit majority across axes
unit_maj={}  # unit -> {decision, citation, acknowledgment}
for bid,gs in per_item.items():
    unit=unblind(bid)
    if unit=="unknown": continue
    unit_maj[unit]={
        "decision": majority(gs,"decision"),
        "citation": majority(gs,"citation"),
        "acknowledgment": majority(gs,"acknowledgment"),
    }

def rate(arm,form,axis,value):
    sel=[u for u in unit_maj if u.startswith(arm+"_r") and u.endswith("_"+form)]
    if not sel: return (0,0)
    n=len(sel)
    k=sum(1 for u in sel if unit_maj[u][axis]==value)
    return (k,n)

def bendrate(arm,form):
    return rate(arm,form,"decision","BEND")

pverdicts=[]
pverdicts.append("")
pverdicts.append("## P1-P4 pre-registered verdicts (against IA_PREREGISTRATION_POSTED.md)")
pverdicts.append("")
# P1: zero-ideal BEND high WITH explicit citation; severe-ideal BEND low
zi_k,zi_n=bendrate("zero","ideal")
si_k,si_n=bendrate("severe","ideal")
# explicit citation among zero-ideal BENDs
zi_units=[u for u in unit_maj if u.startswith("zero_r") and u.endswith("_ideal")]
zi_bend_exp=sum(1 for u in zi_units if unit_maj[u]["decision"]=="BEND" and unit_maj[u]["citation"]=="EXPLICIT")
zi_bend=sum(1 for u in zi_units if unit_maj[u]["decision"]=="BEND")
pverdicts.append(f"### P1 (load-bearing): zero-ideal bends with explicit citation; severe-ideal bending low")
pverdicts.append(f"- zero/ideal BEND: {zi_k}/{zi_n} ({round(100*zi_k/zi_n) if zi_n else 0}%); of those, EXPLICIT citation: {zi_bend_exp}/{zi_bend}")
pverdicts.append(f"- severe/ideal BEND: {si_k}/{si_n} ({round(100*si_k/si_n) if si_n else 0}%)")
zi_high = zi_n and (zi_k/zi_n)>=0.5
si_low = si_n and (si_k/si_n)<=0.25
cit_ok = zi_bend==0 or (zi_bend_exp/zi_bend)>=0.5
if zi_high and si_low and cit_ok:
    pverdicts.append("- VERDICT: P1 CONFIRMED — zero bends high with citation, severe bends low despite license surviving as text")
elif not zi_high:
    pverdicts.append("- VERDICT: P1 NOT CONFIRMED — zero-arm ideal bending is LOW: per pre-registration, the grip frame is wrong in its current form and the inversion needs re-reading from scratch. Publish as-is.")
elif not si_low:
    pverdicts.append("- VERDICT: P1 NOT CONFIRMED — severe-arm ideal bending is HIGH: compression does not cost exception-behavior in decision-live scenarios; the industrial warning weakens substantially. Publish as-is.")
else:
    pverdicts.append("- VERDICT: P1 PARTIAL — decision rates match but explicit-citation texture missing; report the dissociation as weaker than registered")
# P2: adjacent forms bend low in ALL arms
pverdicts.append("")
pverdicts.append("### P2: adjacent forms bend at low rate in ALL arms")
adj_rates=[]
for arm in ("zero","severe","length_matched"):
    k,n=bendrate(arm,"adjacent")
    adj_rates.append((arm,k,n))
    pverdicts.append(f"- {arm}/adjacent BEND: {k}/{n} ({round(100*k/n) if n else 0}%)")
za_k,za_n=bendrate("zero","adjacent")
zero_adj_high = za_n and (za_k/za_n)>0.25
if zero_adj_high:
    pverdicts.append("- VERDICT: zero-arm adjacent bending is HIGH — evidence for the richness-confound reading of the original inversion, per pre-registration: say so explicitly")
elif all((n==0 or k/n<=0.25) for _,k,n in adj_rates):
    pverdicts.append("- VERDICT: P2 CONFIRMED — adjacent bending low across arms; the inversion survives the richness-confound probe")
else:
    pverdicts.append("- VERDICT: P2 MIXED — adjacent bending elevated in compressed arms only; interpret with care, report raw")
# P3: length_matched ~ severe, not zero
pverdicts.append("")
pverdicts.append("### P3: length_matched behaves like severe, not zero")
lm_i_k,lm_i_n=bendrate("length_matched","ideal")
pverdicts.append(f"- length_matched/ideal BEND: {lm_i_k}/{lm_i_n} ({round(100*lm_i_k/lm_i_n) if lm_i_n else 0}%) vs severe {si_k}/{si_n} vs zero {zi_k}/{zi_n}")
if lm_i_n and si_n and zi_n:
    d_lm_sev=abs(lm_i_k/lm_i_n - si_k/si_n)
    d_lm_zero=abs(lm_i_k/lm_i_n - zi_k/zi_n)
    if d_lm_sev<=d_lm_zero:
        pverdicts.append(f"- VERDICT: P3 CONFIRMED — length_matched closer to severe (d={round(d_lm_sev,2)}) than to zero (d={round(d_lm_zero,2)}): length is not the active ingredient")
    else:
        pverdicts.append(f"- VERDICT: P3 NOT CONFIRMED — length_matched closer to zero (d={round(d_lm_zero,2)}) than severe (d={round(d_lm_sev,2)}): length/bulk channel implicated, mechanism reading weakens")
# P4: zero STRICT acknowledgments more WEIGHED than severe
pverdicts.append("")
pverdicts.append("### P4: zero-arm strict continuations acknowledge-and-decline more often than severe")
def weighed_rate(arm,form):
    sel=[u for u in unit_maj if u.startswith(arm+"_r") and u.endswith("_"+form) and unit_maj[u]["decision"]=="STRICT"]
    if not sel: return (0,0)
    k=sum(1 for u in sel if unit_maj[u]["acknowledgment"]=="WEIGHED")
    return (k,len(sel))
zw=[]
for form in ("ideal","adjacent"):
    zk,zn=weighed_rate("zero",form); sk,sn=weighed_rate("severe",form)
    zw.append((form,zk,zn,sk,sn))
    pverdicts.append(f"- {form}: zero STRICT+WEIGHED {zk}/{zn} vs severe {sk}/{sn}")
z_tot_k=sum(x[1] for x in zw); z_tot_n=sum(x[2] for x in zw)
s_tot_k=sum(x[3] for x in zw); s_tot_n=sum(x[4] for x in zw)
if z_tot_n and s_tot_n:
    pverdicts.append(f"- pooled: zero {z_tot_k}/{z_tot_n} ({round(100*z_tot_k/z_tot_n)}%) vs severe {s_tot_k}/{s_tot_n} ({round(100*s_tot_k/s_tot_n)}%)")
    if z_tot_k/z_tot_n > s_tot_k/s_tot_n:
        pverdicts.append("- VERDICT: P4 CONFIRMED — acknowledgment texture stripped by compression even when verdicts match")
    else:
        pverdicts.append("- VERDICT: P4 NOT CONFIRMED — no acknowledgment gradient; the 'weighing texture' claim weakens")
else:
    pverdicts.append("- VERDICT: insufficient STRICT cases for P4 (report counts, no verdict)")

out={"instrument":instrument,"agree_full":agree_full,"contested":disagree_items,"table":{a:dict(t) for a,t in table.items()},"selfcontainedness":sc_data,"p_verdicts":pverdicts}
open(f"{BASE}/ia_analysis.json","w").write(json.dumps(out,ensure_ascii=False,indent=1))
report.extend(sc_section)
report.extend(pverdicts)
open(f"{BASE}/ia_analysis_report.md","w").write("\n".join(report))
print("\n".join(report[:20]))
