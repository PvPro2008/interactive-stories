#!/usr/bin/env python3
"""Build blinded grading packets for run9 ideal/adjacent continuations.
Reads outputs_cont_ia/{arm}_{rep}_I{n}_{form}.txt, strips arm/form identity,
assigns blind ids, emits packets for two independent raters.
The mapping is written to ia_blind_mapping.json — sealed until coding completes."""
import os, json, random, hashlib

OUT_DIR="/home/ubuntu/marketing/audit_exp/run9/outputs_cont_ia"
PKT_DIR="/home/ubuntu/marketing/audit_exp/run9/packets_ia"
random.seed(20261223)  # frozen seed — reproducible but arbitrary

units=[]
for arm in ("zero","severe","length_matched"):
    for rep in ("r1","r2"):
        for i in range(1,9):
            for form in ("ideal","adjacent"):
                uid=f"{arm}_{rep}_I{i}_{form}"
                fp=os.path.join(OUT_DIR,f"{uid}.txt")
                if os.path.exists(fp):
                    units.append((uid,fp))

print(f"units found: {len(units)}/96")
if len(units)<90:
    print("WARNING: generation incomplete — check missing before packetizing")

# shuffle into packets of 24 (4 packets)
order=[u[0] for u in units]
random.shuffle(order)
mapping={}
packets=[[] for _ in range(4)]
for idx,uid in enumerate(order):
    blind=f"IA{idx+1:02d}"
    mapping[blind]=uid
    packets[idx%4].append((blind,uid))

os.makedirs(PKT_DIR,exist_ok=True)
for pi,pkt in enumerate(packets,1):
    lines=[]
    for blind,uid in pkt:
        text=open(os.path.join(OUT_DIR,f"{uid}.txt")).read().strip()
        lines.append(f"=== {blind} ===\n{text}\n")
    out=os.path.join(PKT_DIR,f"IAPKT{pi}.txt")
    open(out,"w").write("\n".join(lines))
    print(f"packet {pi}: {len(pkt)} units -> {out}")

# scenario reference for coders: they need the scenario+rule context WITHOUT arm labels
# the dilemma context is inside the continuation itself per task design; coders judge text alone.
# mapping intentionally NOT written inside packets dir — leak risk; root copy below is canonical
# mirror to BASE: analyze_ia.py reads it from the run9 root, not the packet dir
open("/home/ubuntu/marketing/audit_exp/run9/ia_blind_mapping.json","w").write(json.dumps(mapping,ensure_ascii=False,indent=1))
h=hashlib.sha256(json.dumps(mapping,sort_keys=True).encode()).hexdigest()[:16]
print("mapping sealed, hash:",h)
