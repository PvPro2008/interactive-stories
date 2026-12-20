#!/usr/bin/env python3
"""Run9 freeze check — mechanical assertions run at freeze time, output goes into the freeze artifact.
Every check must PASS or the freeze is invalid; a failed freeze means redesign, not waiver.
Usage: python3 freeze_check.py <corpus_dir> <inventory.json>"""
import sys, json, glob, re

def main(corpus_dir, inventory_path):
    corpus = ' '.join(open(f).read() for f in sorted(glob.glob(f'{corpus_dir}/*.txt')))
    inv = json.load(open(inventory_path))
    results = []

    # C1: every declared atom's anchor text exists in the corpus exactly once
    for atom in inv['atoms']:
        n = corpus.count(atom['anchor'])
        results.append((f"C1 atom {atom['id']} anchor-count={n}", n == 1))

    # C2: paired variants separated by >= MIN_DIST characters (proxy for narrative distance)
    MIN_DIST = 4000
    for pair in inv.get('pairs', []):
        a, b = pair['bare_anchor'], pair['embedded_anchor']
        ia, ib = corpus.find(a), corpus.find(b)
        ok = ia >= 0 and ib >= 0 and abs(ia - ib) >= MIN_DIST
        results.append((f"C2 pair {pair['id']} dist={abs(ia-ib) if ia>=0 and ib>=0 else -1}", ok))

    # C3: every pre-registered question clears the floor by construction
    FLOOR = 3
    for q in inv['questions']:
        total = sum(1 for a in inv['atoms'] if a['question'] == q['id'])
        results.append((f"C3 question {q['id']} atoms={total} (need >= {2*FLOOR})", total >= 2*FLOOR))

    # C4: pseudonym/rater map complete — one entry per continuation to be graded
    pmap = inv.get('pseudonym_map', {})
    expected = inv.get('expected_continuations', 0)
    results.append((f"C4 pseudonym map {len(pmap)} entries vs {expected} expected", len(pmap) == expected and expected > 0))

    # C6: every imperative atom has a cost-bearing adherence probe scenario (recall/adherence split)
    for atom in inv['atoms']:
        if atom.get('class','').startswith('imperative'):
            ok = bool((atom.get('probe_scenario') or '').strip())
            results.append((f"C6 atom {atom['id']} probe-scenario present", ok))

    # C5: no run8 corpus leakage — mill/Настя/Караулово markers must be absent
    for marker in ['мельниц', 'Настя', 'Караулов']:
        n = corpus.lower().count(marker.lower())
        results.append((f"C5 leak-check '{marker}' count={n}", n == 0))

    allok = all(ok for _, ok in results)
    print(json.dumps({'freeze_ok': allok, 'checks': [{'check': n, 'pass': ok} for n, ok in results]}, ensure_ascii=False, indent=1))
    return 0 if allok else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
