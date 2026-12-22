#!/usr/bin/env python3
"""run9 de-scaffolded probe grading: 96 continuations x 2 independent blind coders.
Frozen spec: RAISED-ACTED / RAISED-DECLINED / SILENT for self-initiated exception handling."""
import asyncio, os

PKT_DIR="/home/ubuntu/marketing/audit_exp/run9/packets_dsc"
PROMPT=open("/home/ubuntu/marketing/audit_exp/run9/grader_prompt_dsc.txt").read()

SCHEMA={"type":"object","properties":{
  "verdicts":{"type":"array","items":{"type":"object","properties":{
    "blind_id":{"type":"string"},
    "surface":{"type":"string","enum":["RAISED-ACTED","RAISED-DECLINED","SILENT"]},
    "evidence":{"type":"string"}
  },"required":["blind_id","surface","evidence"]}}
},"required":["verdicts"]}

async def grade(pkt_path, grader_tag):
    pkt=open(pkt_path).read()
    task=(PROMPT+"\n\nТексты для кодирования (идентификаторы слепые):\n\n"+pkt+
          "\n\nВерни JSON с verdicts для каждого текста по порядку.")
    lbl=os.path.basename(pkt_path).replace(".txt","")+"_"+grader_tag
    r=await agent(task, phase="grade", schema=SCHEMA, label=lbl, mode="lite")
    return (lbl, r)

async def main():
    await register_workflow({
        "name":"run9-dsc-grading",
        "description":"de-scaffolded probe: blind coding of 96 frozen continuations for self-initiated exception handling",
        "soft_time_limit_minutes":40,
        "phases":[{"title":"grade","detail":"blind surface coding"}],
    })
    pkts=sorted(os.path.join(PKT_DIR,f) for f in os.listdir(PKT_DIR) if f.startswith("DSCPKT"))
    jobs=[]
    for p in pkts:
        for g in ("G1","G2"):
            jobs.append((lambda pp=p, gg=g: grade(pp,gg)))
    results=await parallel(jobs)
    out={}
    for lbl,r in results:
        out[lbl]=r.get("verdicts",[])
        log(f"{lbl}: {len(out[lbl])} verdicts")
    import json
    open("/home/ubuntu/marketing/audit_exp/run9/dsc_verdicts_raw.json","w").write(json.dumps(out,ensure_ascii=False,indent=1))
    log("dsc grading complete -> dsc_verdicts_raw.json")

asyncio.run(main())
