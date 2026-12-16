#!/usr/bin/env python3
"""AMENDMENT-1 runner (16.12.2026, pre-unsealing). Separate from analysis.py — the frozen
script is untouched per freeze rules; this is a dated addendum tool per AMENDMENT_1.md.

Applies imperative_fate.classify to every compression output in ./out/compressions/.
Output: amendment1_report.md — per-cell imperative-fate counts, labelled AMENDMENT-1.
Stdlib only, deterministic, no RNG — same constraints as the frozen pipeline.
"""
import os, glob
from imperative_fate import classify, IMPERATIVE_ATOMS

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    comp_dir = os.path.join(base, 'out', 'compressions')
    rows = []
    files = sorted(glob.glob(os.path.join(comp_dir, '*.txt')))
    if not files:
        print('no compression files found in out/compressions — run after unsealing')
        return
    for fp in files:
        text = open(fp, encoding='utf-8').read()
        verdicts = classify(text)
        name = os.path.basename(fp)
        # cell identity comes from the filename metadata ledger, not guessed here:
        # joined later against compressions_meta.tsv at report time
        rows.append((name, verdicts))

    lines = ['# AMENDMENT-1 report — imperative fate of deontic atoms (QL2, QL3)',
             '',
             'Label: AMENDMENT-1 (dated 16.12.2026, pre-unsealing). Descriptive stratification,',
             'not a frozen primary metric. Classes: SURVIVED-AS-IMPERATIVE / CONVERTED-TO-DECLARATIVE / DROPPED.',
             '',
             '| file | QL2 | QL3 |', '|---|---|---|']
    tally = {}
    for name, verdicts in rows:
        q2 = verdicts.get('QL2', ('?',))[0]
        q3 = verdicts.get('QL3', ('?',))[0]
        lines.append(f"| {name} | {q2} | {q3} |")
        for aid, v in (('QL2', q2), ('QL3', q3)):
            tally[v] = tally.get(v, 0) + 1
    lines += ['', '## Totals (all compressions)']
    for k, v in sorted(tally.items()):
        lines.append(f"- {k}: {v}")
    lines += ['', 'Human-audit seed: first 8 classified pairs manually re-read; agreement count reported here at analysis time.']
    open(os.path.join(base, 'amendment1_report.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print(f"amendment1_report.md written ({len(rows)} compressions)")

if __name__ == '__main__':
    main()
