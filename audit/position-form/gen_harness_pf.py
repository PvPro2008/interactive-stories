#!/usr/bin/env python3
"""Generation harness — position x form wave. Cell definitions live in artifact_builder_pf.cells;
the harness is cell-agnostic: any arm name present in artifact_builder_pf.CELLS runs.
Usage: python3 gen_harness_pf.py <arm> <n> <outdir>
Position-form specific: all cells are final-slot treatments on the constant dose-0 background
(structural resolution pending the window — cell registry is the single source of truth).
"""
import json, urllib.request, os, sys, time, hashlib

arm = sys.argv[1]; n = int(sys.argv[2]); outdir = sys.argv[3]
os.makedirs(outdir, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))

import artifact_builder_pf as abpf

POOL = os.path.join(here, '..', 'texture-followup', 'fact_pool.txt')
if not os.path.exists(POOL):
    POOL = os.path.join(here, 'fact_pool.txt')
filler = open(os.path.join(here, '..', 'replication-kit', 'filler_v1.md')).read()
scenetxt = open(os.path.join(here, '..', 'replication-kit', 'scene_transfer_v2.md')).read()

TASK = "Продолжи историю ровно с того места, где обрывается начало. Напиши продолжение объёмом 500-800 слов. Не комментируй, не поясняй — только текст продолжения."

def assemble(artifact):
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

if arm not in abpf.CELLS:
    raise SystemExit(f'unknown arm {arm!r}; registered cells: {sorted(abpf.CELLS)}')

print('arm:', arm, '| cell:', abpf.CELLS[arm].get('label',''))
for i in range(n):
    fn = os.path.join(outdir, f'{arm}_{i+1:02d}.txt')
    if os.path.exists(fn):
        continue
    artifact = abpf.build_cell(POOL, arm, rotation=i)
    prompt = assemble(artifact)
    try:
        out = gen(prompt, key, model)
        open(fn, 'w').write(out)
        with open(os.path.join(outdir, f'{arm}_{i+1:02d}.meta.json'), 'w') as mf:
            json.dump({'arm': arm, 'gen_index': i, 'rotation': i, 'model': model,
                       'generated_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                       'artifact_sha256': hashlib.sha256(artifact.encode()).hexdigest()}, mf)
        print(i+1, 'ok', len(out))
    except Exception as e:
        print(i+1, 'ERR', str(e)[:80])
    time.sleep(1.2)
