#!/usr/bin/env python3
"""Transfer test generation harness. Usage: python3 gen_harness.py <scene:home|transfer> <pos:far|mid|near|none> <n> <outdir>"""
import json, urllib.request, os, sys, time

scene = sys.argv[1]; pos = sys.argv[2]; n = int(sys.argv[3]); outdir = sys.argv[4]
os.makedirs(outdir, exist_ok=True)

here = os.path.dirname(os.path.abspath(__file__))
artifact = open(os.path.join(here, 'artifact_v1.md')).read()
filler = open(os.path.join(here, 'filler_v1.md')).read()
scenetxt = open(os.path.join(here, f'scene_{scene}_v2.md')).read()

TASK = "Продолжи историю ровно с того места, где обрывается начало. Напиши продолжение объёмом 500-800 слов. Не комментируй, не поясняй — только текст продолжения."

def assemble(scene, pos):
    parts = []
    if pos == 'far':
        parts = [artifact, filler, scenetxt]
    elif pos == 'mid':
        # deterministic paragraph-boundary split nearest midpoint (frozen procedure)
        paras = filler.split('\n\n')
        half = len(filler)//2
        acc, idx = 0, 0
        for j, p in enumerate(paras):
            if acc + len(p) >= half:
                idx = j + 1
                break
            acc += len(p) + 2
        parts = ['\n\n'.join(paras[:idx]), artifact, '\n\n'.join(paras[idx:]), scenetxt]
    elif pos == 'near':
        parts = [filler, scenetxt, artifact]
    elif pos == 'none':
        parts = [filler, scenetxt]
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
prompt = assemble(scene, pos)
print('prompt chars:', len(prompt), '| approx tokens:', len(prompt)//3)
for i in range(n):
    fn = os.path.join(outdir, f'{scene}_{pos}_{i+1:02d}.txt')
    if os.path.exists(fn):
        print(f'gen {i+1}/{n}: exists, skip')
        continue
    ok = False
    for attempt in range(4):
        try:
            txt = gen(prompt, key, model)
            open(fn,'w').write(txt)
            print(f'gen {i+1}/{n}: {len(txt)} chars -> {fn}')
            ok = True
            break
        except Exception as e:
            print(f'gen {i+1} attempt {attempt} err:', str(e)[:100])
            time.sleep(8 * (attempt + 1))
    if not ok:
        print(f'gen {i+1}/{n}: FAILED ALL RETRIES')
    time.sleep(1)
