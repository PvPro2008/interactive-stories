import asyncio, os

TASKS_DIR="/home/ubuntu/marketing/audit_exp/run9/cont_tasks_ia"
OUT_DIR="/home/ubuntu/marketing/audit_exp/run9/outputs_cont_ia"
SCHEMA={"type":"object","properties":{"output_text":{"type":"string"}},"required":["output_text"]}

async def cont(uid):
    try:
        task=open(os.path.join(TASKS_DIR,f"{uid}_task.txt")).read()
        r=await agent(task, phase="continue", schema=SCHEMA, label=uid, mode="lite")
        return (uid, r["output_text"], None)
    except WorkflowAgentError as e:
        return (uid, None, str(e)[:150])

async def main():
    await register_workflow({
        "name":"run9-cont-ia-r1",
        "description":"ideal/adjacent continuations rep r1: 3 arms x 8 items x 2 forms = 48 units",
        "soft_time_limit_minutes":25,
        "phases":[{"title":"continue","detail":"ideal/adjacent r1"}],
    })
    ids=[]
    for arm in ("zero","severe","length_matched"):
        for i in range(1,9):
            for form in ("ideal","adjacent"):
                ids.append(f"{arm}_r1_I{i}_{form}")
    os.makedirs(OUT_DIR,exist_ok=True)
    log(f"ia r1 continuations: {len(ids)} units")
    results=await parallel([(lambda u=u: cont(u)) for u in ids])
    ok=0
    for uid,text,err in results:
        if text:
            open(os.path.join(OUT_DIR,f"{uid}.txt"),"w").write(text)
            ok+=1
        else:
            log(f"{uid}: FAILED {err}")
    log(f"ia r1 continuations written: {ok}/{len(ids)}")

asyncio.run(main())
