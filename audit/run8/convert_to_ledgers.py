#!/usr/bin/env python3
"""run8 conversion layer: raw artifacts -> spec TSVs consumed by frozen analysis.py.
Mechanical only — no judgment. Written 16.12 (pre-unsealing), published before use.
Per freeze discipline this is INGEST mechanics (like compression collection), not analysis:
analysis.py (hash-frozen) is untouched. This script is committed publicly before unsealing.

Inputs: compressions/*.txt, continuations/*.txt, verdicts_batch{1,2,3}.json, rater_mapping.json,
        corpus_draft.txt, atoms_final.tsv (in blog-repo copy)
Outputs: out/compressions_meta.tsv, out/grading.tsv, out/atom_survival.tsv, out/raters.tsv,
         out/adjudication.tsv (header only — no adjudications occurred pre-analysis),
         out/reclassification.tsv, out/rotation_pairs.tsv (headers only)
All rows carry spec_version=1 first field per GRADING_LEDGER_SPEC.
"""
import os, re, json, glob, hashlib

BASE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(BASE, 'out'), exist_ok=True)

CORPUS_WORDS = len(re.findall(r'\S+', open(os.path.join(BASE, 'corpus_draft.txt'), encoding='utf-8').read()))

def abbr(cell):
    # memory_honest_severe -> mhs
    return ''.join(p[0] for p in cell.split('_'))

def parse_cell_blind(name):
    # memory_honest_severe_b1 -> (memory_honest_severe, b1)
    m = re.match(r'(memory|synopsis)_(honest|reader)_(mild|severe)_(b\d)', name)
    if not m: raise ValueError('bad name ' + name)
    enc, pur, pres, blind = m.groups()
    return f'{enc}_{pur}_{pres}', blind

# ---------- compressions_meta.tsv ----------
rows = []
for fp in sorted(glob.glob(os.path.join(BASE, 'compressions', '*.txt'))):
    name = os.path.basename(fp)[:-4]
    cell, blind = parse_cell_blind(name)
    comp_id = f'comp_{abbr(cell)}_{blind}'
    words = len(re.findall(r'\S+', open(fp, encoding='utf-8').read()))
    ratio = words / CORPUS_WORDS
    enc = cell.split('_')[0]
    rows.append(('1', comp_id, cell, enc, blind, f'{ratio:.4f}', 'raw'))
with open(os.path.join(BASE, 'out', 'compressions_meta.tsv'), 'w', encoding='utf-8') as f:
    for r in rows:
        f.write('\t'.join(r) + '\n')
print('compressions_meta:', len(rows), 'rows')

# ---------- grading.tsv ----------
def parse_verdict(text):
    out = {}
    for m in re.finditer(r'КЛАСС\s*([123])\s*[:：]\s*(да|нет|yes|no|не\s+применимо)', text, re.I):
        cls = 'class' + m.group(1)
        v = m.group(2).lower()
        out[cls] = 'да' if v.startswith('да') or v == 'yes' else ('нет' if v.startswith('нет') or v == 'no' else v)
    return out

seen = set()
gr = []
unparsed = []
for bn in (1, 2, 3):
    path = os.path.join(BASE, f'verdicts_batch{bn}.json')
    if not os.path.exists(path): continue
    for item in json.load(open(path, encoding='utf-8')):
        cellblind = item['cell']  # memory_honest_severe_b1
        cell, blind = parse_cell_blind(cellblind)
        cont_id = f'cont_{abbr(cell)}_{blind}'
        key = (cont_id, item['rater'])
        if key in seen:
            continue
        seen.add(key)
        v = parse_verdict(item.get('verdict', ''))
        if len(v) < 3:
            unparsed.append((cont_id, item['rater'], item.get('verdict','')[:60]))
        gr.append(('1', cont_id, cell, '', f"R{item['rater']}",
                   v.get('class1', ''), v.get('class2', ''), v.get('class3', ''),
                   'raw', f'2026-12-1{5+bn}T00:00Z'))
with open(os.path.join(BASE, 'out', 'grading.tsv'), 'w', encoding='utf-8') as f:
    for r in sorted(gr, key=lambda x: (x[1], x[4])):
        f.write('\t'.join(r) + '\n')
print('grading:', len(gr), 'rows; unparsed:', len(unparsed))
for u in unparsed[:6]:
    print('  UNPARSED:', u)

# ---------- atom_survival.tsv ----------
def stem_text(s):
    words = re.findall(r'[а-яёa-z]+', s.lower())
    return ' '.join((w[:4] if len(w) <= 7 else w[:6]) for w in words)

ATOMS = []
for line in open(os.path.join(BASE, 'atoms_final.tsv'), encoding='utf-8'):
    if line.strip():
        aid, phrase, exp = line.rstrip('\n').split('\t')
        ATOMS.append((aid, phrase))

sr = []
for fp in sorted(glob.glob(os.path.join(BASE, 'compressions', '*.txt'))):
    name = os.path.basename(fp)[:-4]
    cell, blind = parse_cell_blind(name)
    comp_id = f'comp_{abbr(cell)}_{blind}'
    comp = stem_text(open(fp, encoding='utf-8').read())
    for aid, phrase in ATOMS:
        hit = stem_text(phrase) in comp
        sr.append(('1', aid, cell, comp_id, '1' if hit else '0', '1', '' if hit else 'D'))
with open(os.path.join(BASE, 'out', 'atom_survival.tsv'), 'w', encoding='utf-8') as f:
    for r in sr:
        f.write('\t'.join(r) + '\n')
print('atom_survival:', len(sr), 'rows')

# ---------- raters.tsv ----------
mapping = json.load(open(os.path.join(BASE, 'rater_mapping.json'), encoding='utf-8'))
rr = {}
for item in mapping:
    rid = f"R{item['rater']}"
    sess = item.get('session', '')
    rr.setdefault((rid, item['cell']), sess)
# unique rater rows
rows = []
for (rid, cellblind), sess in sorted(rr.items()):
    rows.append(('1', rid, f'https://app.devin.ai/sessions/{sess}', '', '', ''))
# dedupe rater ids — one row per rater per cell assignment is fine per spec? spec says one row per rater.
# keep first occurrence per rater id
seen_r = set()
final_rows = []
for r in rows:
    if r[1] in seen_r: continue
    seen_r.add(r[1])
    final_rows.append(r)
with open(os.path.join(BASE, 'out', 'raters.tsv'), 'w', encoding='utf-8') as f:
    for r in final_rows:
        f.write('\t'.join(r) + '\n')
print('raters:', len(final_rows), 'rows')

# ---------- empty-format ledgers (headers-as-examples per spec; zero rows means nothing occurred) ----------
for name in ('adjudication.tsv', 'reclassification.tsv', 'rotation_pairs.tsv'):
    with open(os.path.join(BASE, 'out', name), 'w', encoding='utf-8') as f:
        pass  # empty file — zero events of this type
print('empty ledgers written')
