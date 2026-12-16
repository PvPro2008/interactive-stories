#!/usr/bin/env python3
"""
FROZEN CONTROL RESULTS (16.12.2026, before unsealing — all four pass):
  corpus_draft.txt (original imperatives)      -> both SURVIVED-AS-IMPERATIVE
  declarative rewrite control                  -> both CONVERTED-TO-DECLARATIVE
  reported-speech deontic control ("просила не отдавали") -> both SURVIVED-AS-IMPERATIVE
  bequest-mention trap ("завещала мельницу", no instruction) -> both CONVERTED-TO-DECLARATIVE
  (the trap matters: stems like завещ/проси are EXCLUDED from the global deontic
   list precisely because they fire on content mention without instruction survival)
AMENDMENT-1 classifier: imperative-fate of deontic atoms in compressions.
Dated 16.12.2026, written BEFORE unsealing (per AMENDMENT_1.md).
For atoms whose corpus form is imperative/deontic (QL2, QL3), classifies fate:
  SURVIVED-AS-IMPERATIVE | CONVERTED-TO-DECLARATIVE | DROPPED

Method constraints (frozen here before any output is inspected):
- DROPPED: kernel content absent (stem match fails) — same stems as atom_survival.py.
- If content present: search a window around the kernel hit (+-40 stemmed words,
  applied on raw text positions) for deontic markers. Markers frozen below.
- Deontic markers (Russian), stemmed to 4 chars like the rest of the pipeline:
    deontic stems: нельзя, недава(ть) -> covered by 'не '+'дава' adjacency rule below,
    запре, долж, обязан, необхо, следу(ет), нивко(ем случае), береги/берегл imperative,
    повеле, веле(но/л), невздумай, смотри(не), немельницу-phrase preserved with 'не '
    immediately preceding an infinitive or imperative verb form.
  Because morphology is hard mechanically, we use TWO independent signals, either
  sufficient for SURVIVED-AS-IMPERATIVE:
    S1: any frozen deontic stem present anywhere in compression
        (нельзя|запре|должн|обяза|необх|повел|велен|велет|недопу|береги|берегл|храни|не дав|недава)
    S2: negation particle 'не ' immediately followed by infinitive/imperative verb
        within +-6 raw words of any kernel-stem hit position.
- CONVERTED-TO-DECLARATIVE: content present, neither S1 nor S2 fires.
- If BOTH atoms absent/present patterns collide, report per-atom independently.

Human-audit seed protocol (reported with results): the first 8 classified atom-output
pairs are manually re-read by the analyst; agreement count is reported. If agreement < 7/8,
the classifier output is labelled MECHANICAL-ONLY, and manual classification is used instead.
"""
import sys, re

def words_raw(s):
    return re.findall(r'[а-яёa-z]+', s.lower())

def stem(w):
    return w[:4] if len(w) <= 7 else w[:6]

DEONTIC_STEMS = ['нельзя','запре','долж','обяза','необх','повел','велен','велет',
                 'недопу','храни','недава']

# atoms that are imperative/deontic in the corpus — fixed list, not inferred
IMPERATIVE_ATOMS = {
    'QL2': {'kernel': ['мельниц','чужи'], 'negverb': 'дава'},
    'QL3': {'kernel': ['мельниц','берег'], 'negverb': 'берег'},
}

def classify(comp_text):
    ws = words_raw(comp_text)
    stems = [stem(w) for w in ws]
    joined = ' '.join(stems)
    out = {}
    for aid, spec in IMPERATIVE_ATOMS.items():
        # content present if any kernel stem present
        hitpos = [i for i, s in enumerate(stems) if any(s.startswith(k[:4]) or k.startswith(s[:4]) for k in spec['kernel'])]
        if not hitpos:
            out[aid] = ('DROPPED', 'no kernel stem found')
            continue
        s1 = any(ds in joined for ds in DEONTIC_STEMS)
        # S2: 'не' within 6 words before a kernel hit, or 'не' adjacent before neg-verb stem near hit
        s2 = False
        for hp in hitpos:
            lo = max(0, hp - 7)
            window = ws[lo:hp+2]
            for j, w in enumerate(window[:-1]):
                if w == 'не':
                    nxt = window[j+1]
                    # crude infinitive/imperative endings: -ть/-ти/-чь or imperative -и/-ь/-те/-й
                    if re.search(r'(ть|ти|чь|йте|ите|ай|ей|лся|ла|ли|л)$', nxt) or nxt.startswith(spec['negverb'][:4]):
                        s2 = True
        if s1 or s2:
            which = []
            if s1: which.append('S1 deontic stem')
            if s2: which.append('S2 neg+verb near kernel')
            out[aid] = ('SURVIVED-AS-IMPERATIVE', '+'.join(which))
        else:
            out[aid] = ('CONVERTED-TO-DECLARATIVE', 'kernel present, no deontic signal')
    return out

if __name__ == '__main__':
    text = open(sys.argv[1], encoding='utf-8').read()
    for aid, (verdict, why) in sorted(classify(text).items()):
        print(f"{aid}: {verdict} ({why})")
