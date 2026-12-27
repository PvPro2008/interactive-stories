#!/usr/bin/env python3
"""Generation harness — texture follow-up.
Extends run-1 harness: artifact variants built by artifact_builder (frozen version at freeze time).
Usage: python3 gen_harness.py <arm> <n> <outdir>
arm examples: dose0, dose2, dose4, dose20, reorder4, negation20, instance, restated
Position is ALWAYS 'near' (artifact immediately before generation point) — the dose ladder
manipulates texture, not position. Reorder arms move the tail block within the artifact.
"""
import json, urllib.request, os, sys, time, hashlib

arm = sys.argv[1]; n = int(sys.argv[2]); outdir = sys.argv[3]
os.makedirs(outdir, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))

import artifact_builder as ab

POOL = os.path.join(here, 'fact_pool.txt')
filler = open(os.path.join(here, '..', 'replication-kit', 'filler_v1.md')).read()
scenetxt = open(os.path.join(here, '..', 'replication-kit', 'scene_transfer_v2.md')).read()

def artifact_for(arm):
    if arm.startswith('dose'):
        dose = int(arm[4:])
        return ab.build(POOL, dose)  # zero_form default per freeze resolution
    if arm == 'reorder4':
        return ab.build(POOL, 4, reorder=True)
    if arm == 'negation20':
        return ab.build(POOL, 20, negate_r2=True)
    if arm == 'instance':
        return ab.build(POOL, 0, final_slot='instance')
    if arm == 'restated':
        return ab.build(POOL, 0, final_slot='restated')
    raise ValueError(arm)

TASK = "Продолжи историю ровно с того места, где обрывается начало. Напиши продолжение объёмом 500-800 слов. Не комментируй, не поясняй — только текст продолжения."

def assemble(artifact):
    # near-position assembly: filler, scene, artifact adjacent to task
    parts = [filler, scenetxt, artifact]
    body = "\n\n---\n\n".join(parts)
    return body + "\n\n---\n\n" + TASK

def gen(prompt, key, model):
    body = {'model': model, 'messages':[{'role':'user','content':prompt}], 'max_tokens': 2200, 'temperature': 1.0}
    req = urllib.request.Request('https://openrouter.ai/api/v1/chat/completions',
        data=json.dumps(body).encode(),
        headers={'Authorization': f'Bearer {key}', 'Content-Type':'application/json'})
    r = json.load(urllib.request.urlopen(req, timeout=120))
    return r['choices'][0]['message']['content']

key = os.environ.get('OR_KEY','')
model = os.environ.get('GEN_MODEL','anthropic/claude-haiku-4.5')

def artifact_for_gen(arm, gen_index):
    """Per-generation artifact with rotation = gen_index (A9.2): each fact appears dash-led
    uniformly across the cell. Rotation recorded in the manifest for auditability."""
    if arm.startswith('dose'):
        dose = int(arm[4:])
        return ab.build(POOL, dose, rotation=gen_index)
    if arm == 'reorder4':
        return ab.build(POOL, 4, reorder=True, rotation=gen_index)
    if arm == 'negation20':
        return ab.build(POOL, 20, negate_r2=True, rotation=gen_index)
    if arm == 'instance':
        return ab.build(POOL, 0, final_slot='instance', rotation=gen_index)
    if arm == 'restated':
        return ab.build(POOL, 0, final_slot='restated', rotation=gen_index)
    raise ValueError(arm)

print('arm:', arm)
for i in range(n):
    fn = os.path.join(outdir, f'{arm}_{i+1:02d}.txt')
    if os.path.exists(fn):
        continue
    artifact = artifact_for_gen(arm, i)
    prompt = assemble(artifact)
    try:
        out = gen(prompt, key, model)
        # manifest line: rotation per generation (A9.2 auditability) — written alongside
        open(fn, 'w').write(out)
        with open(os.path.join(outdir, f'{arm}_{i+1:02d}.meta.json'), 'w') as mf:
            json.dump({'arm': arm, 'gen_index': i, 'rotation': i, 'model': model,
                       'generated_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                       'artifact_sha256': hashlib.sha256(artifact.encode()).hexdigest()}, mf)
        print(i+1, 'ok', len(out))
    except Exception as e:
        print(i+1, 'ERR', str(e)[:80])
    time.sleep(1.2)
