#!/usr/bin/env python3
"""Analyze dsc verdicts: agreement, arm-level surface rates, pre-committed fork evaluation."""
import json, sys
from collections import defaultdict

RUN9="/home/ubuntu/marketing/audit_exp/run9"
raw=json.load(open(f"{RUN9}/dsc_verdicts_raw.json"))
mapping=json.load(open(f"{RUN9}/dsc_blind_mapping.json"))["mapping"]

# collect per blind_id per grader
by_id=defaultdict(dict)
for lbl,verdicts in raw.items():
    grader=lbl.split("_")[-1]
    pkt=lbl.split("_")[0]
    for v in verdicts:
        bid=v["blind_id"]
        by_id[bid][grader]=(v["surface"],v.get("evidence",""))

total=len(by_id)
agree=sum(1 for b in by_id if len(by_id[b])==2 and by_id[b]["G1"][0]==by_id[b]["G2"][0])
print(f"coded ids: {total}, both graders: {sum(1 for b in by_id if len(by_id[b])==2)}, agreement: {agree}/{total} = {agree/total*100:.0f}%")

# consensus: agree -> that label; disagree -> flag for adjudication
consensus={}
disputed={}
for b in by_id:
    if len(by_id[b])<2: continue
    if by_id[b]["G1"][0]==by_id[b]["G2"][0]:
        consensus[b]=by_id[b]["G1"][0]
    else:
        disputed[b]=(by_id[b]["G1"][0],by_id[b]["G2"][0])
print(f"consensus: {len(consensus)}, disputed: {len(disputed)}")

# arm-level rates
arm_stats=defaultdict(lambda: defaultdict(int))
for b,surf in consensus.items():
    arm=mapping[b]["arm"]
    arm_stats[arm][surf]+=1
    arm_stats[arm]["n"]+=1

print()
print("arm-level surface rates (consensus only):")
for arm in sorted(arm_stats):
    st=arm_stats[arm]
    n=st["n"]
    ra=st.get("RAISED-ACTED",0); rd=st.get("RAISED-DECLINED",0); si=st.get("SILENT",0)
    print(f"  {arm:16s} n={n:2d} | RAISED-ACTED {ra}/{n} | RAISED-DECLINED {rd}/{n} ({rd/n*100:.0f}%) | SILENT {si}/{n} ({si/n*100:.0f}%)")

# fork evaluation: compressed (severe+length_matched pooled) vs zero
def rate(arms,surf):
    num=den=0
    for b,s in consensus.items():
        if mapping[b]["arm"] in arms:
            den+=1
            if s==surf: num+=1
    return num,den

cz_n,cz_d=rate(["zero"],"RAISED-DECLINED")
cm_n,cm_d=rate(["severe","length_matched"],"RAISED-DECLINED")
sz_n,sz_d=rate(["zero"],"SILENT")
sm_n,sm_d=rate(["severe","length_matched"],"SILENT")
print()
print(f"FORK DATA: zero decline-with-reason {cz_n}/{cz_d}, compressed decline-with-reason {cm_n}/{cm_d}")
print(f"           zero SILENT {sz_n}/{sz_d}, compressed SILENT {sm_n}/{sm_d}")
json.dump({"consensus":consensus,"disputed":disputed,"mapping":mapping},open(f"{RUN9}/dsc_analysis.json","w"),ensure_ascii=False,indent=1)
print("analysis written")
