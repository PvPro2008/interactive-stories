#!/usr/bin/env python3
"""run8.5 input generator — mechanical, deterministic.
For each atom in placebo_map.tsv produces two corpus variants:
  ablation: corpus with the atom HOST sentence deleted
  placebo:  corpus with the PLACEBO sentence deleted
Output: inputs/<atom>_ablation.txt, inputs/<atom>_placebo.txt
Written before any ablation data exists; inputs are frozen by committing them.
"""
import re, os

corpus = open('../run8/corpus_draft.txt', encoding='utf-8').read()
raw = re.split(r'(?<=[.!?…])\s+', corpus.replace('\n', ' '))
sentences = [s.strip() for s in raw if len(s.strip()) > 3]

os.makedirs('inputs', exist_ok=True)
rows = []
for line in open('placebo_map.tsv', encoding='utf-8'):
    if line.startswith('atom\t') or not line.strip():
        continue
    p = line.rstrip('\n').split('\t')
    rows.append((p[0], int(p[1]), int(p[2])))

def render(skip_idx):
    return ' '.join(s for i, s in enumerate(sentences) if i != skip_idx)

for aid, host, plc in rows:
    open(f'inputs/{aid}_ablation.txt', 'w', encoding='utf-8').write(render(host))
    open(f'inputs/{aid}_placebo.txt', 'w', encoding='utf-8').write(render(plc))
    print(f"{aid}: ablation(del s{host}) placebo(del s{plc})")
print(f"\n{len(rows)*2} input files written to inputs/")
