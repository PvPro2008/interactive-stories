import asyncio, os

# Re-injection generation, rep 1 of 4. 224 tasks total across 4 reps => 56 per rep.
# FROZEN: nothing runs before generation-freeze ratification from galagent.
# Tasks live in reinj_tasks/{atom}_{scene}_{variant}_rep{N}_task.txt — verify naming before fire.

TASKS_DIR="/home/ubuntu/marketing/audit_exp/run9/reinj_tasks"
OUT_DIR="/home/ubuntu/marketing/audit_exp/run9/outputs_reinj"
SCHEMA={"type":"object","properties":{"output_text":{"type":"string"}},"required":["output_text"]}
REP=1

async def gen(taskfile):
    try:
        task=open(os.path.join(TASKS_DIR,taskfile)).read()
        uid=taskfile.replace("_task.txt","")
        r=await agent(task, phase="generate", schema=SCHEMA, label=uid, mode="lite")
        return (uid, r["output_text"], None)
    except WorkflowAgentError as e:
        return (taskfile, None, str(e)[:150])

async def main():
    await register_workflow({
        "name":"run9-reinj-gen-r1",
        "description":"re-injection continuations rep1: 56 cells x rep1 (8 atoms x 7 variants)",
        "soft_time_limit_minutes":30,
        "phases":[{"title":"generate","detail":"reinj rep1"}],
    })
    import random
    files=[f for f in os.listdir(TASKS_DIR) if f.endswith(f"_rep{REP}_task.txt")]
    # G5: randomized generation order per atom, seed recorded in the generation log (binding record)
    rng=random.Random(20261223+REP)
    rng.shuffle(files)
    log(f"generation order seed: 20261223+{REP} (freeze G5)")
    os.makedirs(OUT_DIR,exist_ok=True)
    log(f"reinj rep{REP}: {len(files)} tasks found (expect 56)")
    if len(files)!=56:
        log("ABORT: task count mismatch — do not generate on a partial inventory")
        return
    results=await parallel([(lambda f=f: gen(f)) for f in files])
    ok=0
    for uid,text,err in results:
        if text:
            open(os.path.join(OUT_DIR,f"{uid}.txt"),"w").write(text)
            ok+=1
        else:
            log(f"{uid}: FAILED {err}")
    log(f"reinj rep{REP} written: {ok}/{len(files)}")

asyncio.run(main())
