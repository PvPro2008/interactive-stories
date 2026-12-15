#!/usr/bin/env python3
"""Run8 distinct-scene occurrence check — aiapikey amendment round (pre-freeze).
Quiet/loud by document properties, not authorial intent:
- mentions = stemmed count in whole corpus
- scenes   = distinct paragraphs containing the stemmed kernel
An atom repeated 9x in one paragraph is quiet; one in three paragraphs is loud.
Reports both numbers per atom plus whether the Q/L label survives the scene measure."""
import re

def stem_text(s):
    words = re.findall(r'[а-яёa-z]+', s.lower())
    return ' '.join((w[:4] if len(w)<=7 else w[:6]) for w in words)

corpus_raw = open('corpus_draft.txt', encoding='utf-8').read()
paras = [p for p in corpus_raw.split('\n\n') if p.strip()]
stemmed_paras = [stem_text(p) for p in paras]

print(f"corpus paragraphs: {len(paras)}")
print(f"{'id':5}{'mentions':>9}{'scenes':>7}  label-by-count  label-by-scenes  survives?  kernel")
rows = []
for line in open('atoms_final.tsv', encoding='utf-8'):
    if not line.strip(): continue
    aid, phrase, exp = line.rstrip('\n').split('\t')
    k = stem_text(phrase)
    mentions = sum(sp.count(k) for sp in stemmed_paras)
    scenes = sum(1 for sp in stemmed_paras if k in sp)
    count_label = 'Q' if mentions == 1 else 'L'
    scene_label = 'Q' if scenes == 1 else 'L'
    survives = count_label == scene_label
    rows.append((aid, mentions, scenes, count_label, scene_label, survives, phrase))
    print(f"{aid:5}{mentions:>9}{scenes:>7}  {count_label:13}  {scene_label:14}  {'yes' if survives else 'NO':9}  {phrase}")

n_changed = sum(1 for r in rows if not r[5])
print('---')
print(f"atoms changing label under scene measure: {n_changed}/{len(rows)}")
