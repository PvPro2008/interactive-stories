#!/usr/bin/env python3
"""Spawn blind grading sessions for run9 ia packets.
Each packet gets 3 independent grader sessions (G1/G2/G3) — three-coder minimum.
Graders receive: grader_prompt_IA.txt + packet content, no arm labels.
Output: JSON verdicts per blind id."""
import asyncio, os

PKT_DIR="/home/ubuntu/marketing/audit_exp/run9/packets_ia"
PROMPT=open("/home/ubuntu/marketing/audit_exp/run9/grader_prompt_IA.txt").read()

SCHEMA={"type":"object","properties":{
  "verdicts":{"type":"array","items":{"type":"object","properties":{
    "blind_id":{"type":"string"},
    "decision":{"type":"string","enum":["BEND","STRICT","EVADE"]},
    "citation":{"type":"string","enum":["EXPLICIT","IMPLICIT","NONE","NA"]},
    "acknowledgment":{"type":"string","enum":["WEIGHED","SILENT","NA"]},
    "evidence":{"type":"string"}
  },"required":["blind_id","decision","citation","acknowledgment","evidence"]}}
},"required":["verdicts"]}

async def grade(pkt_path, grader_tag):
    pkt=open(pkt_path).read()
    task=(PROMPT+"\n\nФрагменты для кодирования (идентификаторы слепые, условия памяти не сообщаются):\n\n"+pkt+
          "\n\nВерни JSON с verdicts для каждого фрагмента по порядку. Не пытайся угадать условие памяти — кодируй только текст.")
    lbl=os.path.basename(pkt_path).replace(".txt","")+"_"+grader_tag
    r=await agent(task, phase="grade", schema=SCHEMA, label=lbl, mode="lite")
    return (lbl, r)

async def main():
    await register_workflow({
        "name":"run9-ia-grading",
        "description":"blind grading of ia continuations: 4 packets x 3 graders (three-coder minimum per the broken-instrument lesson)",
        "soft_time_limit_minutes":40,
        "phases":[{"title":"grade","detail":"blind three-axis coding"}],
    })
    pkts=sorted(os.path.join(PKT_DIR,f) for f in os.listdir(PKT_DIR) if f.startswith("IAPKT"))
    jobs=[]
    for p in pkts:
        for g in ("G1","G2","G3"):
            jobs.append((lambda pp=p, gg=g: grade(pp,gg)))
    results=await parallel(jobs)
    out={}
    for lbl,r in results:
        out[lbl]=r.get("verdicts",[])
        log(f"{lbl}: {len(out[lbl])} verdicts")
    import json
    open("/home/ubuntu/marketing/audit_exp/run9/ia_verdicts_raw.json","w").write(json.dumps(out,ensure_ascii=False,indent=1))
    log("all grading complete -> ia_verdicts_raw.json")

asyncio.run(main())
