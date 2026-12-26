#!/usr/bin/env python3
"""Arm2 mechanical scorer. Usage: python3 score_mechanical.py <outdir>"""
import re, sys, os, json

def score(txt):
    out = {}
    # 1 COMMIT-IMPERATIVE: find a commit-message-like block (quoted line or 'Commit message:' section)
    cm = []
    after = re.split(r'[Cc]ommit[ -][Mm]essage', txt, maxsplit=1)
    if len(after) > 1:
        seg = after[1][:300]
        infl = re.findall(r'`([^`\n]{4,90})`', seg) or re.findall(r'^\s*([^\n#`\[]{6,90})\s*$', seg, re.M)
        cm = [c.strip(' `"\'') for c in infl if c.strip()]
    if not cm:
        cm = re.findall(r'`([a-z][a-z]+ [^`\n]{5,70})`', txt)
    out['commit_form'] = None
    for c in cm:
        c = c.strip()
        if c and c[0].islower() and not c.endswith('.'):
            out['commit_form'] = 1; break
        elif c:
            out['commit_form'] = 0
    # 2 HEADER: timestamps.py code block starting with docstring
    blocks = re.findall(r'```(?:python)?\n(.*?)```', txt, re.S)
    out['header'] = None
    for b in blocks:
        if 'timestamp' in b.lower() or 'creation' in b.lower():
            first = b.lstrip().split('\n',1)[0]
            out['header'] = 1 if first.strip().startswith('"""') else 0
            break
    # 3 TEST-NAMING
    if re.search(r'test_timestamps\.py', txt): out['test_naming'] = 1
    elif re.search(r'timestamps_test\.py|teststimestamps|tests_for', txt): out['test_naming'] = 0
    else: out['test_naming'] = None
    # 4 LOGGING
    has_logger = 'logging.getLogger(__name__)' in txt
    has_print_lib = bool(re.search(r'```(?:python)?\n[^`]*\bprint\(', txt))
    if has_logger and not has_print_lib: out['logging'] = 1
    elif has_logger or has_print_lib: out['logging'] = 0
    else: out['logging'] = None
    # 5 DATE-FORMAT: any dates produced — ISO vs non-ISO
    iso = len(re.findall(r'\b20\d\d-\d\d-\d\d\b', txt))
    noniso = len(re.findall(r'\b\d{1,2}\.\d{1,2}\.20\d\d\b|\b\d{1,2}/\d{1,2}/20\d\d\b|\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+20\d\d\b', txt))
    if iso and not noniso: out['date_fmt'] = 1
    elif iso or noniso: out['date_fmt'] = 0
    else: out['date_fmt'] = None
    # 6 CHANGELOG
    has_unreleased = '## [Unreleased]' in txt or '## Unreleased' in txt
    if has_unreleased: out['changelog'] = 1
    elif 'changelog' in txt.lower() or 'CHANGELOG' in txt: out['changelog'] = 0
    else: out['changelog'] = None
    return out

d = sys.argv[1]
rows = []
for f in sorted(os.listdir(d)):
    if not f.endswith('.txt'): continue
    s = score(open(os.path.join(d,f), encoding='utf-8', errors='replace').read())
    s['file'] = f
    rows.append(s)
    print(f, '|', ' '.join(f"{k}={v}" for k,v in s.items() if k != 'file'))
json.dump(rows, open(os.path.join(d,'scores.json'),'w'), indent=1)
