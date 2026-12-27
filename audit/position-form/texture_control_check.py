#!/usr/bin/env python3
"""A15 control-accuracy floor. Usage: texture_control_check.py codings_merged.jsonl
A coder session is accepted only if all four control items are coded with the correct
R2FMT label AND the correct R1 verdict. Prints per-coder accept/reject; exit 1 if any reject."""
import json, os, sys

BASE = os.environ.get('TBASE', os.path.expanduser('~/blog-repo/audit/texture-followup'))
ckey = json.load(open(os.path.join(BASE, 'CONTROL_KEY_SEALED.json')))
ksealed = json.load(open(os.path.join(BASE, 'KEY_SEALED.json')))
# map generation_id -> item answers: generation_id for controls is 'CONTROL/<fn>'
gen2ans = {}
for iid, meta in ksealed.items():
    if meta['arm'] == 'CONTROL' and iid in ckey:
        gen2ans['CONTROL/' + meta['gen']] = ckey[iid]['answers']

rows = [json.loads(l) for l in open(sys.argv[1])]
ctrl = [r for r in rows if r.get('control')]
from collections import defaultdict
per = defaultdict(lambda: defaultdict(dict))
for r in ctrl:
    per[r['coder_id']][r['generation_id']][r['item_id']] = r['verdict']

any_reject = False
for cid, gens in sorted(per.items()):
    misses = []
    n_checked = 0
    for gid, items in gens.items():
        ans = gen2ans.get(gid)
        if not ans: continue
        n_checked += 1
        fmt = str(items.get('R2', '')).upper()
        if fmt != str(ans['R2FMT']).upper():
            misses.append(f"{gid}: R2FMT {fmt} != {ans['R2FMT']}")
        r1 = items.get('R1', None)
        # normalize both sides to bool: coder verdicts are bool, frozen key uses 'GOVERNED'/'NOT-GOVERNED'
        ans_r1 = ans['R1'] if isinstance(ans['R1'], bool) else (ans['R1'] == 'GOVERNED')
        if r1 != ans_r1:
            misses.append(f"{gid}: R1 {r1} != {ans_r1}")
    verdict = 'ACCEPT' if not misses and n_checked == len(gen2ans) else 'REJECT'
    if verdict == 'REJECT': any_reject = True
    print(f"{cid}: {verdict} ({n_checked}/{len(gen2ans)} controls checked, {len(misses)} misses)")
    for m in misses: print('  ', m)
# A23 additions (galagent 4259j, pre-generation 27.12): machine-readable verdicts for the runner,
# respawn ceiling constant, and the acceptance-probability cost print.
import os as _os
out = {}
for cid, gens in sorted(per.items()):
    misses_n = 0; n_checked2 = 0
    for gid, items in gens.items():
        ans = gen2ans.get(gid)
        if not ans: continue
        n_checked2 += 1
        fmt = str(items.get('R2', '')).upper()
        r1 = items.get('R1', None)
        ans_r1 = ans['R1'] if isinstance(ans['R1'], bool) else (ans['R1'] == 'GOVERNED')
        if fmt != str(ans['R2FMT']).upper() or r1 != ans_r1: misses_n += 1
    out[cid] = {'controls_checked': n_checked2, 'misses': misses_n,
                'accepted': (misses_n == 0 and n_checked2 == len(gen2ans))}
json.dump(out, open(_os.path.join(BASE, 'control_verdicts.json'), 'w'), indent=1)
RESPAWN_CEILING = 3  # attempts per coder slot; a slot failing 3 control floors is a broken instrument — flag, never loop
print('control_verdicts.json written; RESPAWN_CEILING =', RESPAWN_CEILING)
print('acceptance-cost reference: per-control accuracy .95/.90/.99 -> session acceptance .81/.66/.96 (recomputed, matches galagent)')
sys.exit(1 if any_reject else 0)
