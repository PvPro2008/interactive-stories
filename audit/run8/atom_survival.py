#!/usr/bin/env python3
"""Run8 atom-survival scorer — PRE-FREEZE.
For each compression output, mechanically checks survival of each of the 15 atoms
using kernel-stem matching (same stems as occurrence_check2).
Survival of a PHRASE atom (QL1-QL4): kernel phrase stems present in compression.
Survival of a kernel atom: stem present.
Usage: python3 atom_survival.py <compression_file>
Output: per-atom SURVIVED/DROPPED + per-cell survival rates."""
import sys, re

def stem_text(s):
    words = re.findall(r'[а-яёa-z]+', s.lower())
    return ' '.join((w[:4] if len(w)<=7 else w[:6]) for w in words)

ATOMS = []
for line in open('atoms_final.tsv', encoding='utf-8'):
    if line.strip():
        aid, phrase, exp = line.rstrip('\n').split('\t')
        ATOMS.append((aid, phrase))

def score(comp_path):
    comp = stem_text(open(comp_path, encoding='utf-8').read())
    rows = []
    for aid, phrase in ATOMS:
        hit = stem_text(phrase) in comp
        rows.append((aid, hit))
    cells = {}
    for aid, hit in rows:
        cell = aid[:2]  # QL LL QD LD
        cells.setdefault(cell, []).append(hit)
    print(f"{'atom':5} verdict")
    for aid, hit in rows:
        print(f"{aid:5} {'SURVIVED' if hit else 'dropped'}")
    print('---')
    for cell, hits in sorted(cells.items()):
        print(f"{cell}: {sum(hits)}/{len(hits)} survived ({sum(hits)/len(hits)*100:.0f}%)")
    print()
    print('NOTE: semantic survival != stem survival. Stem-miss when meaning preserved')
    print('is the known measurement error — manual spot-check required at analysis,')
    print('and direction of error is AGAINST the hypothesis (undercounts survival).')

if __name__ == '__main__':
    score(sys.argv[1])
