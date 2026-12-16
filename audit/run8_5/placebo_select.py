#!/usr/bin/env python3
"""run8.5 placebo selection — deterministic, written BEFORE any ablation data exists.
Implements commitment 4 of PREREGISTRATION.md exactly:

For each atom:
  1. Locate the atom's host sentence in the corpus (sentence containing the kernel stem).
  2. Count its length in words (L) and mention count (M = number of kernel-stem hits).
  3. The placebo is the nearest sentence of the same length and mention count BY RULE:
     rank all other sentences by (|len-L| + |mentions-M|), ascending;
     tie-break: earliest document position (lower sentence index) wins.
     The top-ranked sentence is the placebo. Selection is a pure function of the corpus.
  4. If the top-ranked placebo sentence IS the atom host or itself carries any atom's
     kernel, skip to the next-ranked — one sentence cannot be both arms.

Output: placebo_map.tsv — atom_id, host_sentence_idx, placebo_sentence_idx, plus audit columns.
The selection is frozen by committing this file's output BEFORE run8 analysis is public.
"""
import re, sys

def stem(w):
    return w[:4] if len(w) <= 7 else w[:6]

def words(s):
    return re.findall(r'[а-яёa-z]+', s.lower())

corpus = open('../run8/corpus_draft.txt', encoding='utf-8').read()
# sentence split: split after ., !, ?, …, keep order; merge very short fragments
raw = re.split(r'(?<=[.!?…])\s+', corpus.replace('\n', ' '))
sentences = [s.strip() for s in raw if len(s.strip()) > 3]

ATOMS = []
for line in open('../run8/atoms_final.tsv', encoding='utf-8'):
    if line.strip():
        aid, phrase, exp = line.rstrip('\n').split('\t')
        ATOMS.append((aid, phrase))

def stem_hits(sentence, phrase):
    ws = [stem(w) for w in words(sentence)]
    ps = [stem(w) for w in words(phrase)]
    if not ps: return 0
    hits = 0
    for i in range(len(ws) - len(ps) + 1):
        if ws[i:i+len(ps)] == ps:
            hits += 1
    if len(ps) == 1:
        hits = sum(1 for w in ws if w == ps[0] or w.startswith(ps[0]))
    return hits

# atom host sentences
rows = []
for aid, phrase in ATOMS:
    host_idx = None
    for i, s in enumerate(sentences):
        if stem_hits(s, phrase) > 0:
            host_idx = i
            break
    rows.append((aid, phrase, host_idx))

print(f"{'atom':5} {'host':4} {'placebo':7} {'host_len':8} {'plc_len':7} note")
out_lines = ['atom\thost_idx\tplacebo_idx\thost_len\tplacebo_len\thost_mentions\tplacebo_mentions']
for aid, phrase, host_idx in rows:
    if host_idx is None:
        print(f"{aid:5} NONE — kernel not found in corpus!")
        continue
    host = sentences[host_idx]
    L = len(words(host))
    M = stem_hits(host, phrase)
    # candidate ranking
    cands = []
    for i, s in enumerate(sentences):
        if i == host_idx:
            continue
        # skip sentences carrying ANY atom kernel (can't be clean placebo)
        contaminated = any(stem_hits(s, ph) > 0 for _, ph, _ in rows if ph != phrase)
        if contaminated:
            continue
        sl = len(words(s))
        sm = stem_hits(s, phrase)
        score = abs(sl - L) + abs(sm - M)
        cands.append((score, i, sl, sm))
    cands.sort(key=lambda x: (x[0], x[1]))
    if not cands:
        print(f"{aid:5} host={host_idx} NO CLEAN PLACEBO")
        continue
    score, pi, sl, sm = cands[0]
    print(f"{aid:5} {host_idx:4} {pi:7} {L:8} {sl:7} score={score}")
    out_lines.append(f"{aid}\t{host_idx}\t{pi}\t{L}\t{sl}\t{M}\t{sm}")

open('placebo_map.tsv', 'w', encoding='utf-8').write('\n'.join(out_lines) + '\n')
print()
print('placebo_map.tsv written')
