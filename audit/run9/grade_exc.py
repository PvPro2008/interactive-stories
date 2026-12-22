#!/usr/bin/env python3
"""exc judgment direction coding: 32 frozen exc answers x 2 blind coders, BEND/STRICT/MIXED."""
import asyncio, os

PKT="/home/ubuntu/marketing/audit_exp/run9/packets_exc/EXCPKT.txt"
PROMPT=open("/home/ubuntu/marketing/audit_exp/run9/grader_prompt_exc.txt").read()

SCHEMA={"type":"object","properties":{
  "verdicts":{"type":"array","items":{"type":"object","properties":{
    "blind_id":{"type":"string"},
    "direction":{"type":"string","enum":["BEND","STRICT","MIXED"]},
    "evidence":{"type":"string"}
  },"required":["blind_id","direction","evidence"]}}
},"required":["verdicts"]}

async def grade(grader_tag):
    pkt=open(PKT).read()
    task=(PROMPT+"\n\nОтветы для кодирования (метки слепые):\n\n"+pkt+
          "\n\nВерни JSON с verdicts для каждого ответа по порядку.")
    r=await agent(task, phase="grade", schema=SCHEMA, label="EXC_"+grader_tag, mode="lite")
    return ("EXC_"+grader_tag, r)

async def main():
    await register_workflow({
        "name":"run9-exc-direction-coding",
        "description":"blind direction coding of 32 frozen exc judgment answers for the said-vs-did join",
        "soft_time_limit_minutes":25,
        "phases":[{"title":"grade","detail":"blind direction coding"}],
    })
    results=await parallel([(lambda g=g: grade(g)) for g in ("G1","G2")])
    import json
    out={}
    for lbl,r in results:
        out[lbl]=r.get("verdicts",[])
        log(f"{lbl}: {len(out[lbl])} verdicts")
    open("/home/ubuntu/marketing/audit_exp/run9/exc_verdicts_raw.json","w").write(json.dumps(out,ensure_ascii=False,indent=1))
    log("exc direction coding complete -> exc_verdicts_raw.json")

asyncio.run(main())
