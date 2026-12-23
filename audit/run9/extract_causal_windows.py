#!/usr/bin/env python3
"""Mechanical extraction of causal-agent coding windows from the frozen run9 corpus.
Per CAUSAL_AGENT_CODING_SPEC v1: all sentences mentioning the rule, its rationale, or its violation;
whole sentences only; up to 400 chars context; overlapping windows merge. Reproducible byte-for-byte."""
import re, json, os

BASE='/home/ubuntu/blog-repo/audit/run9'
# rule-name aliases fixed at freeze — do not edit after ratification
# v2 (galagent amendment A2): explicit split — rule-name aliases vs mechanism tokens.
# Extraction is mechanical over the UNION of both lists; no semantic triggers.
RULES={
 'soltmaut':         {'aliases':[r'Солтмаут'],                     'mechanism':[r'гаван[ьи]', r'днищ']},
 'zapadnye_vorota':  {'aliases':[r'[Зз]ападны[ех] ворот'],         'mechanism':[r'отмель']},
 'bratya_pilts':     {'aliases':[r'Пилц', r'Гонец'],               'mechanism':[r'кредит', r'долг']},
 'pechat_soveta':    {'aliases':[r'печат[ьи]'],                    'mechanism':[r'арест', r'спор']},
 'yuzhnaya_vesovnya':{'aliases':[r'весовн'],                       'mechanism':[r'коромысл', r'подпил']},
 'fonari':           {'aliases':[r'фонар[ьиыя]'],                  'mechanism':[r'гасн', r'погас']},
 'karandash':        {'aliases':[r'карандаш', r'манифест'],        'mechanism':[r'подпис']},
 'ekipazhi':         {'aliases':[r'экипаж'],                       'mechanism':[r'вражд', r'драк']},
}

def sentences(text):
    # split on sentence-final punctuation followed by whitespace+capital or newline; keep whole sentences
    parts=re.split(r'(?<=[.!?…])\s+', text.replace('\n',' '))
    return [p.strip() for p in parts if p.strip()]

corpus=''
for ch in range(1,6):
    fp=os.path.join(BASE,f'corpus_draft_ch{ch}.txt')
    corpus+=open(fp,encoding='utf-8').read()+' '

sents=sentences(corpus)
out={}
for rule,spec in RULES.items():
    pats=spec['aliases']+spec['mechanism']
    hits=[]
    for i,s in enumerate(sents):
        if any(re.search(a,s) for a in pats):
            hits.append(i)
    # merge neighboring hits with context window of ±1 sentence (whole-sentence rule; 400-char cap approximated by sentence count to stay mechanical)
    chosen=set()
    for i in hits:
        for j in (i-1,i,i+1):
            if 0<=j<len(sents): chosen.add(j)
    window=' '.join(sents[j] for j in sorted(chosen))
    out[rule]={'aliases':spec['aliases'],'mechanism_tokens':spec['mechanism'],'hit_sentences':len(hits),'window_chars':len(window),'window':window}
    print(f"{rule}: {len(hits)} hits, window {len(window)} chars")

open('/home/ubuntu/marketing/audit_exp/run9/causal_windows.json','w').write(json.dumps(out,ensure_ascii=False,indent=1))
print('written causal_windows.json')
