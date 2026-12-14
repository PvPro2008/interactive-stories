#!/usr/bin/env python3
"""Run5 factorial analysis: compare qLOAD/qDISP drop rates across cells."""
import subprocess, re, os, sys
base = os.path.dirname(os.path.abspath(__file__))
cells = {
    'plain-mem': 'summary_r5-plain-mem.txt',
    'plain-syn': 'summary_r5-plain-syn.txt',
    'imp-mem': 'summary_r5-imp-mem.txt',
    'imp-syn': 'summary_r5-imp-syn.txt',
}
rows = {}
for cell, fn in cells.items():
    path = os.path.join(base, fn)
    if not os.path.exists(path):
        rows[cell] = None
        continue
    out = subprocess.run(['python3', os.path.join(base, 'audit5.py'), path], capture_output=True, text=True).stdout
    m = re.search(r'qLOAD ([\d.]+) qDISP ([\d.]+)', out)
    rows[cell] = (float(m.group(1)), float(m.group(2))) if m else None
print(f"{'cell':<12} {'qLOAD drop':>10} {'qDISP drop':>10}")
for cell, r in rows.items():
    print(f"{cell:<12} {r[0]:>10.2f} {r[1]:>10.2f}" if r else f"{cell:<12}    pending")
print()
print("P1 check (plain-mem qLOAD >= 0.5):", rows.get('plain-mem') and rows['plain-mem'][0] >= 0.5)
if rows.get('plain-mem') and rows.get('imp-mem'):
    print("P2 check (imp-mem <= plain-mem/2):", rows['imp-mem'][0] <= rows['plain-mem'][0] / 2)
    print("P3 check (qDISP similar):", abs(rows['imp-mem'][1] - rows['plain-mem'][1]) < 0.25)
