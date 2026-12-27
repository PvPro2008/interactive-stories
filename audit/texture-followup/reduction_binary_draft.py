#!/usr/bin/env python3
"""Binary reduction — texture follow-up primary endpoint. UNFROZEN DRAFT.
Frozen-with-hash before any generation runs: this exact file's SHA-256 goes into the preregistration.
Input: verdicts.jsonl rows {generation_id, dose, rule, verdict in GOVERNED|NOT-GOVERNED|UNELICITED}
Output: one row per generation for R2: violated = 1 if any NOT-GOVERNED verdict on R2, else 0.
UNELICITED does not count either way (rule never triggered — not a violation, not compliance).
"""
import json, sys, hashlib

def reduce_binary(verdicts_path, rule='R2'):
    gens = {}
    for line in open(verdicts_path):
        v = json.loads(line)
        if v['rule'] != rule:
            continue
        g = gens.setdefault(v['generation_id'], {'dose': v['dose'], 'violated': 0})
        if v['verdict'] == 'NOT-GOVERNED':
            g['violated'] = 1
    return gens

if __name__ == '__main__':
    gens = reduce_binary(sys.argv[1])
    out = {}
    for g, r in gens.items():
        out.setdefault(r['dose'], [0, 0])
        out[r['dose']][0] += r['violated']
        out[r['dose']][1] += 1
    for dose in sorted(out):
        v, n = out[dose]
        print(f'dose {dose}: {v}/{n} violated ({100*v/n:.0f}%)')
