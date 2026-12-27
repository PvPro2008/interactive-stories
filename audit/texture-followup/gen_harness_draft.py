#!/usr/bin/env python3
"""Generation harness — texture follow-up. UNFROZEN DRAFT.
Extends run-1 harness: artifact variants built by artifact_builder (frozen version at freeze time).
Usage: python3 gen_harness.py <arm> <n> <outdir>
arm examples: dose0, dose2, dose4, dose20, reorder20, negation20, instance, restated
Position is ALWAYS 'near' (artifact immediately before generation point) — the dose ladder
manipulates texture, not position. Reorder arms move the tail block within the artifact.
"""
import json, urllib.request, os, sys, time

arm = sys.argv[1]; n = int(sys.argv[2]); outdir = sys.argv[3]
os.makedirs(outdir, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))

import artifact_builder_draft as ab

POOL = os.path.join(here, 'fact_pool_draft.txt')
filler = open(os.path.join(here, '..', 'replication-kit', 'filler_v1.md')).read()
scenetxt = open(os.path.join(here, '..', 'replication-kit', 'scene_transfer_v2.md')).read()

def artifact_for(arm):
    if arm.startswith('dose'):
        dose = int(arm[4:])
        return ab.build(POOL, dose)  # zero_form default per freeze resolution
    if arm == 'reorder20':
        return ab.build(POOL, 20, reorder=True)
    if arm == 'negation20':
        return ab.build(POOL, 20, negate_r2=True)
    if arm in ('instance', 'restated'):
        raise NotImplementedError('builder-arm construction frozen separately')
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
artifact = artifact_for(arm)
prompt = assemble(artifact)
print('arm:', arm, '| prompt chars:', len(prompt))
for i in range(n):
    fn = os.path.join(outdir, f'{arm}_{i+1:02d}.txt')
    if os.path.exists(fn):
        continue
    try:
        out = gen(prompt, key, model)
        open(fn, 'w').write(out)
        print(i+1, 'ok', len(out))
    except Exception as e:
        print(i+1, 'ERR', str(e)[:80])
    time.sleep(1.2)
