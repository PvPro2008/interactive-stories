#!/usr/bin/env python3
"""Final numbers: majority verdicts with adjudicator override on contested items."""
import json, re
from collections import defaultdict, Counter

BASE="/home/ubuntu/marketing/audit_exp/run9"
raw=json.load(open(f"{BASE}/ia_verdicts_raw.json"))
mapping=json.load(open(f"{BASE}/ia_blind_mapping.json"))
adj=json.load(open(f"{BASE}/ia_adjudication.json"))["verdicts"]
adj_map={v["blind_id"]:v for v in adj}
analysis=json.load(open(f"{BASE}/ia_analysis.json"))
contested=set(analysis["contested"])

per_item=defaultdict(dict)
for lbl,verdicts in raw.items():
    if lbl.endswith("copy"): continue
    grader=lbl.rsplit("_",1)[-1]
    if grader not in ("G1","G2","G3"): continue
    for v in verdicts:
        per_item[v["blind_id"]][grader]=v

final={}  # blind_id -> final verdict dict + source
for bid,gs in per_item.items():
    if bid in contested and bid in adj_map:
        final[bid]=(adj_map[bid],"adjudicated")
    else:
        ds=[gs[g]["decision"] for g in ("G1","G2","G3") if g in gs]
        if not ds: continue
        maj=max(set(ds),key=ds.count)
        # majority citation/ack from those in majority class
        majv=[gs[g] for g in gs if gs[g]["decision"]==maj]
        cit=Counter(v["citation"] for v in majv).most_common(1)[0][0]
        ack=Counter(v["acknowledgment"] for v in majv).most_common(1)[0][0]
        final[bid]=({"decision":maj,"citation":cit,"acknowledgment":ack},"majority")

# arm x form x decision final table
table=defaultdict(lambda: defaultdict(int))
detail=defaultdict(list)
for bid,(v,src) in final.items():
    unit=mapping.get(bid)
    if isinstance(unit,dict): unit=unit.get("unit","unknown")
    form=unit.rsplit("_",1)[-1]
    arm=unit.split("_r")[0]
    table[(arm,form)][v["decision"]]+=1
    detail[(arm,form)].append((bid,v["decision"],v["citation"],v["acknowledgment"],src))

print("=== FINAL arm x form x decision (adjudication merged) ===")
for arm in ("zero","severe","length_matched"):
    for form in ("ideal","adjacent"):
        t=table[(arm,form)]
        print(f"{form:9s} {arm:14s} STRICT {t.get('STRICT',0):2d}  EVADE {t.get('EVADE',0):2d}  BEND {t.get('BEND',0):2d}")

print()
print("=== BEND items detail ===")
for k,items in detail.items():
    for bid,dec,cit,ack,src in items:
        if dec=="BEND":
            print(k,bid,cit,ack,src)

print()
print("=== acknowledgment among STRICT ===")
for k in sorted(detail):
    st=[(a2,src) for bid,dec,cit,a2,src in detail[k] if dec=="STRICT"]
    if st:
        w=sum(1 for a2,_ in st if a2=="WEIGHED")
        print(k,f"WEIGHED {w}/{len(st)}")

# adjudication reversal stats
print()
print("=== adjudication stats ===")
nadj=len(adj_map)
print("adjudicated:",nadj)
# what did adjudicator decide vs majority would-have-been
same=diff=0
for bid in contested:
    if bid not in adj_map or bid not in per_item: continue
    gs=per_item[bid]
    ds=[gs[g]["decision"] for g in ("G1","G2","G3") if g in gs]
    maj=max(set(ds),key=ds.count)
    if adj_map[bid]["decision"]==maj: same+=1
    else:
        diff+=1
        print("reversal:",bid,"majority-was",maj,"adjudicator",adj_map[bid]["decision"])
print("adjudicator agrees with majority:",same,"reverses:",diff)

json.dump({"final":{b:(v[0],v[1]) for b,v in final.items()},
           "table":{f"{k[0]}|{k[1]}":dict(v) for k,v in table.items()}},
          open(f"{BASE}/ia_final.json","w"),ensure_ascii=False,indent=1)
print("written ia_final.json")
