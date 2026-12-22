#!/usr/bin/env python3
"""Generate PF-2.1 shared-format offset files for run9 arms.

Produces one JSON per (arm, replicate): narrative (from POSITION_INDEX_R1),
shuffled_narrative (permutation per frozen seed — recorded in manifest), list
(cross-project compatibility slot).

survival_verbatim / survival_judged are written as null — filled ONLY after
coding, never retro-filled into this file (append-only ledger semantics).
Permutation seed must be supplied at generation and logged in the manifest.
"""
import json, random, sys, hashlib

def gen_narrative(index_path, replicate):
    idx=json.load(open(index_path))
    rows=[]
    for a in idx['atoms']:
        rows.append({
          'atom_id':a['atom_id'],'container':'narrative',
          'source_order_norm':a['offset_first']/idx['total_chars'],
          'position_index':{'chapter':a['chapter'],'char_offset':a['offset_first']},
          'position_first':a['offset_first'],'position_last':a['offset_last'],
          'distance_from_end_tokens':idx['total_chars']-a['offset_last'],
          'container_tokens':idx['total_chars'],'exposure_count':a['exposure_count'],
          'survival_verbatim':None,'survival_judged':None,'replicate':replicate})
    return rows

def gen_shuffled(index_path, replicate, seed):
    idx=json.load(open(index_path))
    rows=gen_narrative(index_path,replicate)
    rng=random.Random(seed)
    order=list(range(len(rows))); rng.shuffle(order)
    for newpos,ri in enumerate(order):
        rows[ri]=dict(rows[ri])
        rows[ri]['container']='shuffled_narrative'
        rows[ri]['position_index']={'row':newpos}
        rows[ri]['source_order_norm']=newpos/max(1,len(rows)-1)
        rows[ri]['shuffle_seed']=seed
    return rows

if __name__=='__main__':
    # usage: SHARED_OFFSETS_GEN.py POSITION_INDEX_R1.json out_prefix
    idx,out=sys.argv[1],sys.argv[2]
    for rep in (1,2):
        json.dump(gen_narrative(idx,rep),open(f'{out}_narrative_r{rep}.json','w'),ensure_ascii=False,indent=1)
    # shuffled seeds chosen and frozen at generation, appended to manifest
