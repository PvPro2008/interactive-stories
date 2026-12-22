#!/usr/bin/env python3
"""run9 texture coding: blind coding of 4 frozen compressed summaries x 8 rules for retained concrete cost-bearing texture.
Frozen spec: RICH/SPARSE/ABSENT per rule + verbatim texture inventory for density measurement. 2 independent coders."""
import asyncio, os

PKT="/home/ubuntu/marketing/audit_exp/run9/packets_tex/TEXPKT.txt"
PROMPT=open("/home/ubuntu/marketing/audit_exp/run9/grader_prompt_tex.txt").read()

SCHEMA={"type":"object","properties":{
  "codings":{"type":"array","items":{"type":"object","properties":{
    "summary":{"type":"string"},
    "rule":{"type":"integer"},
    "texture":{"type":"string","enum":["RICH","SPARSE","ABSENT"]},
    "evidence":{"type":"string"}
  },"required":["summary","rule","texture","evidence"]}},
  "inventories":{"type":"array","items":{"type":"object","properties":{
    "summary":{"type":"string"},
    "concrete_details":{"type":"array","items":{"type":"string"}}
  },"required":["summary","concrete_details"]}}
},"required":["codings","inventories"]}

async def grade(grader_tag):
    pkt=open(PKT).read()
    task=(PROMPT+"\n\nКонспекты для кодирования (метки слепые):\n\n"+pkt+
          "\n\nВерни JSON: codings — одна запись на каждую пару (конспект x правило), всего должно быть 32; inventories — список конкретных деталей для каждого из четырёх конспектов.")
    r=await agent(task, phase="grade", schema=SCHEMA, label="TEXPKT_"+grader_tag, mode="lite")
    return ("TEXPKT_"+grader_tag, r)

async def main():
    await register_workflow({
        "name":"run9-texture-coding",
        "description":"blind texture coding of frozen compressed summaries: dose axis for grip",
        "soft_time_limit_minutes":30,
        "phases":[{"title":"grade","detail":"blind texture coding"}],
    })
    results=await parallel([(lambda g=g: grade(g)) for g in ("G1","G2")])
    import json
    out={}
    for lbl,r in results:
        out[lbl]=r
        log(f"{lbl}: {len(r.get('codings',[]))} codings, {len(r.get('inventories',[]))} inventories")
    open("/home/ubuntu/marketing/audit_exp/run9/tex_verdicts_raw.json","w").write(json.dumps(out,ensure_ascii=False,indent=1))
    log("texture coding complete -> tex_verdicts_raw.json")

asyncio.run(main())
