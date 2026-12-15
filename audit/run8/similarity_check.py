#!/usr/bin/env python3
"""Run8 verbatim-similarity measurement — aiapikey copying-hypothesis amendment.
PRE-COMMITTED pre-freeze: the measure is defined before any compression output exists.

Hypothesis under test: a compressor may carry atoms VERBATIM rather than understanding
them. Copying is cheaper than every encoding explanation — so survival must be
decomposed into copy vs rewrite before any encoding claim is made.

Measure: for each atom kernel and each compression that 'survives' it,
normalised similarity = 1 - editdistance(kernel_stemmed, best_matching_window)/len.
- similarity >= 0.9: COPY (carried verbatim, possibly trivially inflected)
- similarity < 0.9:  REWRITE (paraphrase — stronger evidence of representation)

Reported per cell as copy/share counts, never averaged away.
If survival is mostly copies, the encoding claim weakens regardless of continuations.
"""
import re

def stem_text(s):
    words = re.findall(r'[а-яёa-z]+', s.lower())
    return ' '.join((w[:4] if len(w) <= 7 else w[:6]) for w in words)

def edit_distance(a, b):
    if len(a) < len(b): a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j-1] + 1, prev[j-1] + (ca != cb)))
        prev = cur
    return prev[-1]

def best_similarity(kernel, text):
    """Slide a window of kernel length (in words) over stemmed text; return max similarity."""
    kw = kernel.split()
    tw = text.split()
    if not kw or not tw: return 0.0
    n = len(kw)
    best = 0.0
    for i in range(0, max(1, len(tw) - n + 1)):
        window = ' '.join(tw[i:i+n])
        d = edit_distance(kernel, window)
        sim = 1 - d / max(len(kernel), len(window))
        best = max(best, sim)
    return best

def measure(atom_phrase, compression_text):
    k = stem_text(atom_phrase)
    t = stem_text(compression_text)
    sim = best_similarity(k, t)
    return sim, 'COPY' if sim >= 0.9 else ('REWRITE' if sim >= 0.4 else 'ABSENT')

if __name__ == '__main__':
    # smoke test only — real run post-freeze on actual compressions
    sim, cls = measure('восемь соток у самой воды', 'участок восемь соток у самой воды шёл отдельной строкой')
    print(f'smoke: sim={sim:.2f} class={cls}')
