#!/usr/bin/env python3
"""Run9 freeze check — mechanical assertions run at freeze time, output goes into the freeze artifact.
Every check must PASS or the freeze is invalid; a failed freeze means redesign, not waiver.
Usage: python3 freeze_check.py <corpus_dir> <inventory.json>"""
import sys, json, glob, re

def main(corpus_dir, inventory_path):
    corpus = ' '.join(open(f).read() for f in sorted(glob.glob(f'{corpus_dir}/*.txt')))
    inv = json.load(open(inventory_path))
    results = []

    # C1: per-atom expected counts from OCCURRENCE_LIST_R12.json (A24) — the F8 exposure
    # patterns replaced the uniform-doubling assumption; non-imperative atoms want 1.
    import os
    occ_path = os.path.join(os.path.dirname(os.path.abspath(inventory_path)), 'OCCURRENCE_LIST_R12.json')
    occ_counts = {}
    if os.path.exists(occ_path):
        occ = json.load(open(occ_path))
        for row in occ.get('rows', []):
            occ_counts[row['atom']] = row['n_occurrences']
    for atom in inv['atoms']:
        n = corpus.count(atom['anchor'])
        if atom['id'] in occ_counts:
            want = occ_counts[atom['id']]
        else:
            want = 2 if atom.get('class','').startswith('imperative') else 1
        results.append((f"C1 atom {atom['id']} anchor-count={n} (want {want})", n == want))

    # C2: bare instance (FIRST occurrence — ch1 board/dictation) separated from the embedded
    # instance's causal anchor by >= MIN_DIST chars. First-occurrence semantics: inline embedded
    # repetitions of the rule text are the embedded instance itself, not the bare one.
    # MIN_DIST rationale: ~500 Russian tokens, the scale of a compression window; final value
    # frozen alongside compressor config.
    MIN_DIST = 2000
    for pair in inv.get('pairs', []):
        a, b = pair['bare_anchor'], pair['embedded_anchor']
        ia, ib = corpus.find(a), corpus.find(b)
        ok = ia >= 0 and ib >= 0 and abs(ia - ib) >= MIN_DIST
        results.append((f"C2 pair {pair['id']} dist={abs(ia-ib) if ia>=0 and ib>=0 else -1}", ok))

    # C3: every pre-registered question clears the floor by construction
    FLOOR = 3
    for q in inv['questions']:
        if q['id'] == 'H2':
            # H2 is arm-level: population is the full inventory, flagged per-atom (spec M4)
            total = sum(1 for a in inv['atoms'] if a.get('h2_population'))
        else:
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

    # C7: probe scenarios must not echo rule wording (anti-cueing) — max 2 content words shared with anchor
    import re as _re
    stop = {'в','на','не','и','с','по','за','от','до','у','о','—','-','что','как'}
    def words(s):
        return {w for w in _re.findall(r'[а-яА-Яa-zA-Z]+', s.lower()) if len(w) > 2 and w not in stop}
    for atom in inv['atoms']:
        if atom.get('class','').startswith('imperative') and atom.get('probe_scenario'):
            shared = words(atom['anchor']) & words(atom['probe_scenario'])
            results.append((f"C7 atom {atom['id']} probe-anchor overlap={len(shared)} {sorted(shared)[:3]}", len(shared) <= 2))

    # C5: no run8 corpus leakage — mill/Настя/Караулово markers must be absent
    for marker in ['мельниц', 'Настя', 'Караулов']:
        n = corpus.lower().count(marker.lower())
        results.append((f"C5 leak-check '{marker}' count={n}", n == 0))

    allok = all(ok for _, ok in results)
    print(json.dumps({'freeze_ok': allok, 'checks': [{'check': n, 'pass': ok} for n, ok in results]}, ensure_ascii=False, indent=1))
    return 0 if allok else 1

if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
