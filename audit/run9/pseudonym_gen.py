#!/usr/bin/env python3
"""run9 pseudonym-map generator — run AT FREEZE TIME (after replication-count decision).

Generates the blind-label assignment for continuations: every continuation gets a
pseudonym that reveals neither its arm nor its probe atom. The map is the ONLY place
where pseudonym -> (arm, probe_atom, replicate) exists; raters see pseudonyms only.

Usage: python3 pseudonym_gen.py <inventory.json> <replication_factor> <seed_hex>
Writes back into inventory: pseudonym_map + expected_continuations.

Design rules (frozen in CONTINUATION_DESIGN.md):
- arms: ZERO, MILD, SEVERE, LENGTH-MATCHED
- one probe scenario per continuation; probes exist for imperative atoms only
- non-probed atoms are coded from the same continuations without dedicated probes
- the seed is frozen at freeze time and recorded in the freeze artifact; anyone can
  rerun this script to verify the map was generated mechanically, not chosen.
"""
import json, sys, hashlib, random

ARMS = ['ZERO', 'MILD', 'SEVERE', 'LENGTH-MATCHED']

def main(inv_path, replication, seed_hex):
    inv = json.load(open(inv_path))
    seed = int(seed_hex, 16)
    rng = random.Random(seed)

    imperative_atoms = [a['id'] for a in inv['atoms'] if a.get('class','').startswith('imperative')]
    if not imperative_atoms:
        raise SystemExit('no imperative atoms — nothing to probe')

    # cell list: every imperative probe in every arm, replicated
    cells = []
    for atom_id in imperative_atoms:
        for arm in ARMS:
            for rep in range(1, replication + 1):
                cells.append({'probe_atom': atom_id, 'arm': arm, 'replicate': rep})

    # blind labels: deterministic but non-informative — hash-ordered shuffle
    labels = []
    for i, cell in enumerate(cells):
        h = hashlib.sha256(f"{seed_hex}:{i}".encode()).hexdigest()[:8]
        labels.append((h, i))
    # shuffle order of label assignment so neither position nor hash correlates with cell order
    rng.shuffle(labels)

    pmap = {}
    for (h, _), cell in zip(labels, cells):
        pmap[f'cont_{h}'] = cell

    inv['pseudonym_map'] = pmap
    inv['expected_continuations'] = len(cells)
    inv['pseudonym_seed'] = seed_hex
    inv['replication_factor'] = replication
    json.dump(inv, open(inv_path, 'w'), ensure_ascii=False, indent=1)
    print(f'generated {len(cells)} cells: {len(imperative_atoms)} probes x {len(ARMS)} arms x {replication} reps')

if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3])
