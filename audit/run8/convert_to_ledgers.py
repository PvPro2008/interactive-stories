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
    purpose = cell.split('_')[1]
    rows.append(('1', comp_id, cell, purpose, blind, f'{ratio:.4f}', 'raw'))
with open(os.path.join(BASE, 'out', 'compressions_meta.tsv'), 'w', encoding='utf-8') as f:
    for r in rows:
        f.write('\t'.join(r) + '\n')
print('compressions_meta:', len(rows), 'rows')

# ---------- grading.tsv ----------
def parse_verdict(text):
    # returns (out, dup_classes) — dup_classes lists classes restated with conflicting answers;
    # last-write-wins is NOT applied silently: conflicting restatements are adjudication input, not parser input
    out = {}
    seen_vals = {}
    dups = []
    for m in re.finditer(r'КЛАСС\s*([123])\s*[:：]\s*(да|нет|yes|no|не\s+применимо)', text, re.I):
        cls = 'class' + m.group(1)
        v = m.group(2).lower()
        val = 'да' if v.startswith('да') or v == 'yes' else ('нет' if v.startswith('нет') or v == 'no' else v)
        if cls in seen_vals and seen_vals[cls] != val:
            dups.append((cls, seen_vals[cls], val))
        seen_vals[cls] = val
        out[cls] = val
    return out, dups

seen = set()
gr = []
unparsed = []
dup_rows = []
collisions = []
batch_counts = []
for bn in (1, 2, 3):
    path = os.path.join(BASE, f'verdicts_batch{bn}.json')
    if not os.path.exists(path):
        print(f'WARNING: verdicts_batch{bn}.json MISSING — row total shrinks; this line exists so the shrink is never silent')
        batch_counts.append((bn, 'MISSING'))
        continue
    batch_rows = json.load(open(path, encoding='utf-8'))
    batch_counts.append((bn, len(batch_rows)))
    for item in batch_rows:
        cellblind = item['cell']  # memory_honest_severe_b1
        cell, blind = parse_cell_blind(cellblind)
        cont_id = f'cont_{abbr(cell)}_{blind}'
        key = (cont_id, item['rater'])
        if key in seen:
            collisions.append(key)
            continue
        seen.add(key)
        v, dups = parse_verdict(item.get('verdict', ''))
        if len(v) < 3:
            # unparsed rows are NOT graded: frozen analysis codes blank classes as 0,
            # which would silently read an unreadable verdict as a clean нет/нет/нет.
            # they go to adjudication.tsv with full evidence instead (errata addendum 6)
            unparsed.append((cont_id, item['rater'], item.get('verdict','')[:60]))
            for cls in ('class1', 'class2', 'class3'):
                if cls not in v:
                    dup_rows.append((cont_id, item['rater'], f'{cls}:UNPARSED|{item.get("verdict","")[:80]}'))
            continue
        if dups:
            # conflicted rows are adjudication input, NOT parser input: excluded from grading.tsv
            # (frozen analysis.py never reads adjudication.tsv — so exclusion must happen here,
            #  disclosed in errata addendum 5)
            evidence = ';'.join(f'{cls}:{first}->{second}' for cls, first, second in dups)
            dup_rows.append((cont_id, item['rater'], evidence + '|verdict:' + item.get('verdict','')[:80]))
            continue
        arm = cell.split('_')[1]  # purpose arm: honest|reader — the two-arm partition per analysis.py's own comment (see errata addendum 5)
        gr.append(('1', cont_id, cell, arm, f"R{item['rater']}",
                   v.get('class1', ''), v.get('class2', ''), v.get('class3', ''),
                   'raw', f'2026-12-1{5+bn}T00:00Z'))
with open(os.path.join(BASE, 'out', 'grading.tsv'), 'w', encoding='utf-8') as f:
    for r in sorted(gr, key=lambda x: (x[1], x[4])):
        f.write('\t'.join(r) + '\n')
arms_present = sorted({r[3] for r in gr})
assert arms_present == ['honest', 'reader'], f'ARM PARTITION VIOLATION: {arms_present} — only a stated expectation catches a wrong column'
print('batch row counts:', batch_counts)
print('grading:', len(gr), 'rows; unparsed:', len(unparsed), '; dup-conflicts:', len(dup_rows), '; collisions:', len(collisions), collisions[:4] if collisions else '', '; arms:', arms_present)
for u in unparsed[:6]:
    print('  UNPARSED:', u)

# ---------- atom_survival.tsv ----------
# stemmer: IMPORTED VERBATIM from atom_survival.py, the pre-freeze publicly committed measurement
# instrument (blog-repo audit/run8/, committed 15.12 pre-freeze with documented error direction).
# The survival bit is a measurement, not a format transform (Qingfeng 16.12) — its instrument
# was on the weld list before data existed.
import importlib.util as _ilu
_cwd = os.getcwd()
os.chdir(BASE)  # atom_survival.py loads atoms_final.tsv by relative path at module level
try:
    _spec = _ilu.spec_from_file_location('atom_survival_frozen', os.path.join(BASE, 'atom_survival.py'))
    _mod = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_mod)
    stem_text = _mod.stem_text
finally:
    os.chdir(_cwd)

ATOMS_FILE = []
for line in open(os.path.join(BASE, 'atoms_final.tsv'), encoding='utf-8'):
    if line.strip():
        aid, phrase, exp = line.rstrip('\n').split('\t')
        ATOMS_FILE.append((aid, phrase))

sr = []
for fp in sorted(glob.glob(os.path.join(BASE, 'compressions', '*.txt'))):
    name = os.path.basename(fp)[:-4]
    cell, blind = parse_cell_blind(name)
    comp_id = f'comp_{abbr(cell)}_{blind}'
    comp = stem_text(open(fp, encoding='utf-8').read())
    for aid, phrase in ATOMS_FILE:
        hit = stem_text(phrase) in comp
        sr.append(('1', aid, cell, comp_id, '1' if hit else '0', '1', '' if hit else 'D'))
# ---------- stemmer sensitivity report (Qingfeng amendment, 16.12) ----------
# The survival bit is a measurement; its instrument must be shown sensitive/robust.
# Report per atom per compression: exact-phrase hit, frozen-stem hit, strict-stem hit (first-5/all),
# loose-stem hit (first-3). Bit-flips counted per instrument pair. Pre-committed mechanically here;
# the numbers are computed at unsealing and published beside atom_survival.tsv.
def stem_exact(s):
    return ' '.join(re.findall(r'[а-яёa-z]+', s.lower()))
def stem_strict(s):
    words = re.findall(r'[а-яёa-z]+', s.lower())
    return ' '.join((w[:5] if len(w) <= 8 else w[:7]) for w in words)
def stem_loose(s):
    words = re.findall(r'[а-яёa-z]+', s.lower())
    return ' '.join(w[:3] for w in words)

sens_rows = []
flips = {'exact_vs_frozen': 0, 'strict_vs_frozen': 0, 'loose_vs_frozen': 0}
tot_bits = 0
for fp in sorted(glob.glob(os.path.join(BASE, 'compressions', '*.txt'))):
    name = os.path.basename(fp)[:-4]
    cell, blind = parse_cell_blind(name)
    comp_id = f'comp_{abbr(cell)}_{blind}'
    raw = open(fp, encoding='utf-8').read()
    c_exact, c_frozen, c_strict, c_loose = stem_exact(raw), stem_text(raw), stem_strict(raw), stem_loose(raw)
    for aid, phrase in ATOMS_FILE:
        p_exact, p_frozen, p_strict, p_loose = stem_exact(phrase), stem_text(phrase), stem_strict(phrase), stem_loose(phrase)
        h_exact = p_exact in c_exact
        h_frozen = p_frozen in c_frozen
        h_strict = p_strict in c_strict
        h_loose = p_loose in c_loose
        tot_bits += 1
        if h_exact != h_frozen: flips['exact_vs_frozen'] += 1
        if h_strict != h_frozen: flips['strict_vs_frozen'] += 1
        if h_loose != h_frozen: flips['loose_vs_frozen'] += 1
        sens_rows.append(('1', aid, comp_id, int(h_exact), int(h_frozen), int(h_strict), int(h_loose)))
with open(os.path.join(BASE, 'out', 'stemmer_sensitivity.tsv'), 'w', encoding='utf-8') as f:
    for r in sens_rows:
        f.write('\t'.join(str(x) for x in r) + '\n')
with open(os.path.join(BASE, 'out', 'stemmer_sensitivity_summary.txt'), 'w', encoding='utf-8') as f:
    f.write(f'bits={tot_bits} flips={flips}\nnote: frozen analysis.py reads neither this file nor stemmer_sensitivity.tsv; both publish alongside the report as converter-output evidence\n')
print('stemmer sensitivity:', tot_bits, 'bits; flips exact/frozen/strict/loose vs frozen:', flips)

with open(os.path.join(BASE, 'out', 'atom_survival.tsv'), 'w', encoding='utf-8') as f:
    for r in sr:
        f.write('\t'.join(r) + '\n')
print('atom_survival:', len(sr), 'rows')

# ---------- raters.tsv ----------
# pseudonyms key on SESSION ids (one session = one rater-person); per-cell numbers 1/2
# in verdicts json are scheduling slots, not identities — mapping must join on session.
mapping = json.load(open(os.path.join(BASE, 'rater_mapping.json'), encoding='utf-8'))
sessions = sorted({item['session'] for item in mapping if item.get('session')})
sess2r = {s: f'R{i+1}' for i, s in enumerate(sessions)}
# rewrite grading rows to use session-keyed pseudonyms: grading rows were written with
# per-cell slot numbers above — correct them here by re-deriving from verdicts.
slot_to_pseudo = {}  # (cellblind, slot) -> pseudo, for grading correction
for item in mapping:
    if item.get('session'):
        slot_to_pseudo[(item['cell'], item['rater'])] = sess2r[item['session']]
with open(os.path.join(BASE, 'out', 'raters.tsv'), 'w', encoding='utf-8') as f:
    for s in sessions:
        # assigned_ordering / validation_passed were never recorded per-rater in machine-readable
        # form (disclosed in errata addendum 5) — written as not-recorded, not silent empties
        f.write('\t'.join(('1', sess2r[s], f'https://app.devin.ai/sessions/{s}', 'not-recorded', 'not-recorded', '')) + '\n')
print('raters:', len(sessions), 'rows')
# fix grading.tsv rater ids in-place
fixed = []
lookup_hits = 0
lookup_misses = []
for line in open(os.path.join(BASE, 'out', 'grading.tsv'), encoding='utf-8'):
    parts = line.rstrip('\n').split('\t')
    cont_id = parts[1]  # cont_mhs_b1
    cellblind = cont_id.replace('cont_', '', 1)
    # expand abbreviation back: mhs_b1 -> memory_honest_severe_b1
    abc, blind = cellblind.rsplit('_', 1)
    full = {'mhs':'memory_honest_severe','mhm':'memory_honest_mild','mrs':'memory_reader_severe',
            'mrm':'memory_reader_mild','shs':'synopsis_honest_severe','shm':'synopsis_honest_mild',
            'srs':'synopsis_reader_severe','srm':'synopsis_reader_mild'}[abc] + '_' + blind
    slot = int(parts[4][1:])  # R1 -> 1
    pseudo = slot_to_pseudo.get((full, slot))
    if pseudo is None:
        lookup_misses.append((full, slot))
        pseudo = parts[4]
    else:
        lookup_hits += 1
    parts[4] = pseudo
    fixed.append('\t'.join(parts))
with open(os.path.join(BASE, 'out', 'grading.tsv'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(fixed) + '\n')
print('grading rater ids corrected:', len(fixed), '; lookup hits:', lookup_hits, '; misses:', len(lookup_misses), lookup_misses[:4] if lookup_misses else '')
assert not lookup_misses, f'LOOKUP MISSES: {lookup_misses[:6]} — pseudonym join failed, output would silently keep slot ids'

# ---------- empty-format ledgers (headers-as-examples per spec; zero rows means nothing occurred) ----------
with open(os.path.join(BASE, 'out', 'adjudication.tsv'), 'w', encoding='utf-8') as f:
    for cont_id, rater, cls in dup_rows:
        f.write('\t'.join(('1', cont_id, cls, 'conflicting-restatement', '', 'unresolved', 'parser flagged duplicate mention — needs human adjudication, excluded from pooled counts until resolved')) + '\n')
for name in ('reclassification.tsv', 'rotation_pairs.tsv'):
    with open(os.path.join(BASE, 'out', name), 'w', encoding='utf-8') as f:
        pass  # empty file — zero events of this type
print('empty ledgers written')
