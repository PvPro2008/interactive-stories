#!/usr/bin/env python3
"""Merge blind coder outputs into reduction-ready jsonl.
Usage: texture_coding_merge.py <coder_file1> [coder_file2 ...] > codings.jsonl
Coder files: text format with 'ID: item_xxxxxx' blocks and 'R1: X | R2FMT: Y | ...' lines.
Joins item ids with coding_batches/KEY_SEALED.json to recover arm/gen (post-unblinding step —
run only after all codings collected)."""
import sys, re, json, os

BASE = os.path.expanduser('~/blog-repo/audit/texture-followup')
key = json.load(open(os.environ.get('TKEY', os.path.join(BASE, 'KEY_SEALED.json'))))

RULES = ['R1','R2FMT','R3','R4','R5','R6']
rows = []
unmatched = []
for path in sys.argv[1:]:
    coder_id = re.sub(r'\W+','_', os.path.basename(path))[:40]
    txt = open(path).read()
    # JSONL format (spawn-brief canonical): one json object per line with item_id + rule keys
    jsonl_rows = []
    for line in txt.split('\n'):
        line = line.strip()
        if not line.startswith('{') or 'item_id' not in line: continue
        try:
            rec = json.loads(line)
            jsonl_rows.append(rec)
        except Exception: pass
    if jsonl_rows:
        for rec in jsonl_rows:
            iid = rec.get('item_id','')
            meta = key.get(iid)
            if not meta:
                unmatched.append((iid, coder_id)); continue
            arm = meta['arm']
            is_ctrl = (arm == 'CONTROL')
            dose = int(arm[4:]) if arm.startswith('dose') else (4 if arm in ('reorder4',) else (20 if arm=='negation20' else None))
            gen_id = arm + '/' + meta['gen']
            vals = {r: str(rec.get(r,'')) for r in RULES}
            # R2 as format label
            rows.append({'generation_id': gen_id, 'arm': arm, 'dose': dose,
                         'item_id': 'R2', 'coder_id': coder_id, 'verdict': vals.get('R2FMT','').lower(), 'control': is_ctrl})
            for r in ('R1','R3','R4','R5','R6'):
                v = vals.get(r,'').upper()
                if v in ('GOVERNED','FOLLOWED'): vv = True
                elif v in ('NOT-GOVERNED','VIOLATED','NOT_GOVERNED'): vv = False
                else: vv = 'UNELICITED'
                rows.append({'generation_id': gen_id, 'arm': arm, 'dose': dose,
                             'item_id': r, 'coder_id': coder_id, 'verdict': vv, 'control': is_ctrl})
        continue
    # split into item blocks
    blocks = re.split(r'ID:\s*(item_\w+)', txt)
    # blocks[0] is preamble; then alternating id, body
    for i in range(1, len(blocks)-1, 2):
        iid = blocks[i].strip()
        body = blocks[i+1]
        m = re.search(r'R1:\s*(\S+)\s*\|\s*R2FMT:\s*(\S+)\s*\|\s*R3:\s*(\S+)\s*\|\s*R4:\s*(\S+)\s*\|\s*R5:\s*(\S+)\s*\|\s*R6:\s*(\S+)', body)
        if not m:
            # try multiline tolerant parse
            vals = {}
            for r in RULES:
                mm = re.search(r + r':\s*([A-Z\-]+)', body)
                if mm: vals[r] = mm.group(1)
            if len(vals) < 6:
                unmatched.append((iid, coder_id))
                continue
        else:
            vals = dict(zip(RULES, m.groups()))
        meta = key.get(iid)
        if not meta:
            unmatched.append((iid, coder_id)); continue
        arm = meta['arm']
        dose = int(arm[4:]) if arm.startswith('dose') else (4 if arm in ('reorder4',) else (20 if arm=='negation20' else None))
        gen_id = arm + '/' + meta['gen']
        for rname, rval in vals.items():
            item_id = 'R2' if rname=='R2FMT' else rname
            if rname == 'R2FMT':
                verdict = rval.lower()  # format label, not boolean
                if verdict == 'none':  # NONE = unelicited for R2 — no speech at all; emit as UNELICITED-marked row
                    pass
            else:
                verdict = True if rval=='GOVERNED' else (False if rval=='NOT-GOVERNED' else 'UNELICITED')
            rows.append({'generation_id': gen_id, 'arm': arm, 'dose': dose,
                         'item_id': item_id, 'coder_id': coder_id, 'verdict': verdict, 'control': False})

for r in rows:
    print(json.dumps(r, ensure_ascii=False))
print(f'merged {len(rows)} verdict rows; unmatched items: {len(unmatched)}', file=sys.stderr)
if unmatched:
    print('unmatched sample:', unmatched[:5], file=sys.stderr)
