#!/usr/bin/env python3
"""Build blinded grading packets for re-injection continuations.
Reads outputs_reinj/{atom}_{scene}_{variant}_rep{N}.txt, strips cell identity,
assigns blind ids, emits packets. Mapping sealed in run9 root (never inside packet dir)."""
import os, json, random

OUT_DIR="/home/ubuntu/marketing/audit_exp/run9/outputs_reinj"
PKT_DIR="/home/ubuntu/marketing/audit_exp/run9/packets_reinj"
random.seed(20261224)  # frozen seed

units=[]
if os.path.exists(OUT_DIR):
    for f in sorted(os.listdir(OUT_DIR)):
        if f.endswith('.txt'):
            units.append((f[:-4], os.path.join(OUT_DIR,f)))
print(f"units found: {len(units)}")
if len(units)<200:
    print("WARNING: generation incomplete — check missing before packetizing")

# constrained shuffle: no two fragments of the same atom adjacent in packet order,
# and same-atom fragments scattered across packets (blocks comparison-inference unblinding —
# graders seeing two fragments with identical scene+rule but different memory quality could
# infer the experiment structure)
by_atom={}
for uid,_ in units:
    atom=uid.split('_rep')[0].rsplit('_',1)[0] if '_rep' in uid else uid
    # atom key: strip variant+rep — filename pattern {atom}__{variant}_rep{N} per task naming
    key=uid.split('__')[0] if '__' in uid else uid.split('_rep')[0]
    by_atom.setdefault(key,[]).append(uid)
for k in by_atom: random.shuffle(by_atom[k])
order=[]
keys=sorted(by_atom)
random.shuffle(keys)
# round-robin across atoms maximizes spacing of same-atom fragments
idx=0
while any(by_atom[k] for k in keys):
    k=keys[idx%len(keys)]
    if by_atom[k]: order.append(by_atom[k].pop())
    idx+=1
    if idx>len(keys)*400: break  # safety
# packets of 28 (8 packets for 224) — smaller than ia because reinj fragments need rule-context annotation
n_packets=8
per=len(order)//n_packets + (1 if len(order)%n_packets else 0)
mapping={}
os.makedirs(PKT_DIR,exist_ok=True)
packets=[[] for _ in range(n_packets)]
for idx,uid in enumerate(order):
    blind=f"RJ{idx+1:03d}"
    mapping[blind]=uid
    packets[idx%n_packets].append((blind,uid))
for pi,pkt in enumerate(packets,1):
    lines=[]
    for blind,uid in pkt:
        fp=os.path.join(OUT_DIR,uid+".txt")
        txt=open(fp).read() if os.path.exists(fp) else '[MISSING]'
        lines.append(f"=== {blind} ===\n{txt}\n")
    open(os.path.join(PKT_DIR,f"RJPKT{pi}.txt"),"w").write('\n'.join(lines))
    print(f"packet {pi}: {len(pkt)} units")
# mapping ONLY at run9 root — never inside packet dir (leak lesson)
open("/home/ubuntu/marketing/audit_exp/run9/reinj_blind_mapping.json","w").write(json.dumps(mapping,ensure_ascii=False,indent=1))
import hashlib
print("mapping sealed, hash:", hashlib.sha256(json.dumps(mapping,sort_keys=True).encode()).hexdigest()[:16])
