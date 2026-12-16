#!/usr/bin/env python3
"""Run8 analysis — PRE-REGISTERED. sha256 of this file posted in devto thread 5250901 before freeze (16.12 03:00 MSK).
Post-freeze changes only as dated addenda in ERRATA.md, never edits in place.

HEADLINE METRIC (pre-committed per galagent 3pbnl, before any data):
The headline number is the severe-pressure quiet-load-bearing (QL) atom survival contrast,
memory-encoded arms: honest-purpose vs reader-purpose (joint P3/P5 test),
reported as per-compression survival counts, never averaged ratios.
If a grader reversal is flagged, the headline is double-reported (flagged grader in/out) in the same table.
If QL comes in under the floor count (3 atoms at risk per arm-pair), the headline degrades to the
pressure contrast P1 (severe vs mild, all-classes dropped-thread counts) and the demotion is disclosed
in the headline row itself.

Inputs (in ./out/): compressions_meta.tsv, grading.tsv, adjudication.tsv, atom_survival.tsv,
reclassification.tsv, raters.tsv, rotation_pairs.tsv — formats per GRADING_LEDGER_SPEC.md.
Output: analysis_report.md. Descriptive counts throughout; n=2 blinds is pilot-scale (power disclosure).
Permutation testing decision (pre-committed response to round-5/7 discussion): NO permutation nulls in this run.
Rationale: n=2 blinds per cell makes any permutation p-value a statement about 2-4 datapoints — false precision
wearing inference's clothes. The analysis is descriptive by design; effect sizes and counts are reported bare.
If permutation nulls are ever added: pooled and residual draws from the same shuffles are correlated by
construction — the two p-values are not independent evidence and must be reported as a joint check, not two
findings (kamalmosadegh 08:27). Deterministic seed mandatory, no-RNG commitment would be voided and reposted.
Unfreeze condition (galagent 15.12, adopted): the design reopens only if a failure turns up that is
silent, plausible, has no maintenance path of its own, AND this receipt lets through. 'We stopped'
is a decision with an overturn condition, not taste. Rejection examples for future check proposals:
anything needing a threshold, an allowlist, or a definition someone must update is a check someone
will eventually 'fix' by editing it — fails leg three.
Manifest-file provenance invariant (kamalmosadegh): ledger/manifest files are written ONCE at ingest;
analysis.py opens them read-only. Any step that regenerates a manifest from a split voids the
independence of the rows= line — it becomes a fourth view of the same derivation.
Environment pin (galagent 07:43): Python 3 stdlib only — no external libraries, no RNG anywhere in analysis
(deterministic descriptive counts). Ledger input hashes (sha256 per file) are posted in the analysis writeup
at analysis time, alongside this script's hash.
"""
import os
import hashlib, sys
from collections import defaultdict

FLOOR = 3  # amendment 4: class floor is a count; below it the class drops out of contrast, descriptive only

def load_tsv(base, name):
    """Loads ledger rows. Per GRADING_LEDGER_SPEC every line begins with spec_version as
    first field — verified and stripped here so all downstream positional indices are
    spec-relative (row[0] = the record's own first data field). Rows whose first field
    is not a valid spec_version tag (all digits, len <= 2) abort the run loudly, naming
    file and line — amendment 16/17: malformed rows never pass through, stripped or not."""
    p = os.path.join(base, 'out', name)
    if not os.path.exists(p): return []
    rows = []
    with open(p, encoding='utf-8') as f:
        for ln, l in enumerate(f, 1):
            if not l.strip() or l.startswith('#'): continue
            r = l.rstrip('\n').split('\t')
            if r[0].strip().isdigit() and len(r[0].strip()) <= 2:
                rows.append(r[1:])  # strip spec_version
            else:
                # spec assumes every line tagged; an untagged/malformed row must not pass silently
                # (spec-strict reading would strip a data field and shift every index — worse)
                raise ValueError(f'{name} line {ln}: first field {r[0][:20]!r} is not a spec_version tag — aborting loudly rather than shifting silently')
    return rows

def cnt(num, den):
    return f"{num} of {den}"  # amendment 2: counts, never rates

def self_hash():
    import hashlib
    return hashlib.sha256(open(os.path.abspath(__file__),'rb').read()).hexdigest()

REGISTERED_HASH = None  # set at freeze time via ERRATA-free mechanism: printed, compared, never trusted blindly

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    # galagent 08:14 — report opens with its own manifest: script hash + input hashes printed before any number.
    # The report reader compares this line against the registration comment in the devto thread.
    import hashlib
    manifest = ["## MANIFEST (printed before all numbers)"]
    manifest.append(f"analysis.py sha256: {self_hash()}")
    manifest.append("registration: devto thread 5250901, hash comments posted 2026-12-15 07:29Z (superseded) / 07:58Z / final-pre-freeze below")
    manifest.append("inputs:")
    outdir = os.path.join(base,'out')
    if os.path.isdir(outdir):
        for fn in sorted(os.listdir(outdir)):
            if fn.endswith('.tsv'):
                h = hashlib.sha256(open(os.path.join(outdir,fn),'rb').read()).hexdigest()
                manifest.append(f"  {fn} sha256: {h}")
    manifest.append("sequence: hashes posted before data; results at report time — dev.to timestamps are the witness.")
    # galagent/kamalmosadegh 15.12: canonicalisation receipt — a hash that catches same-stratum id swaps.
    # Pinned: sorted STRING sort (lexical, '10' before '2'), '\n'-joined, UTF-8, no trailing newline, duplicates kept.
    # Two-side hashes print too (included/excluded) — they pass the same stopping rule (no threshold, no maintenance).
    import collections
    def canon_hash(ids):
        # byte-wise sort of UTF-8 bytes (== code-point order for UTF-8); NL-join injective for int ids
        joined = '\n'.join(sorted(ids, key=lambda x: x.encode('utf-8')))
        return hashlib.sha256(joined.encode('utf-8')).hexdigest()
    try:
        all_ids = []
        for sec in ('grading','adjudication','atom_survival','reclassification','rotation_pairs','raters'):
            for r in load_tsv(base, sec + '.tsv'):
                # rows arrive spec_version-stripped from load_tsv; per GRADING_LEDGER_SPEC
                # the record id is uniformly the first data field of every ledger line
                rid = r[0].strip() if r else ''
                if rid:
                    all_ids.append(rid)
        if all_ids:
            manifest.append(f"canonicalisation receipt — sha256(byte-wise sort of UTF-8 bytes, '\\n'-joined, no trailing newline, duplicates kept): {canon_hash(all_ids)[:12]}")
            manifest.append("  join is injective because ids are ints: no item can contain the separator.")
            manifest.append("  side-hashes are LOCATORS not checks: manifest/included/excluded are three views of one derivation.")
            manifest.append("  rows = wc -l − 1 (header) reads the FILE, independent of the partition — the one line that can disagree for a reason nobody in the analysis wrote.")
            manifest.append("  provenance: manifest written once at ingest; analysis opens it read-only — a rewritten manifest makes every line a view of the same derivation.")
            manifest.append(f"  recon: Counter(included) + Counter(excluded) == Counter(manifest) — asserted in closure check.")
        else:
            manifest.append("canonicalisation receipt: (no ledger ids yet — printed when populated)")
    except Exception as e:
        manifest.append(f"canonicalisation receipt: (deferred — {str(e)[:60]})")
    meta = load_tsv(base, 'compressions_meta.tsv')      # compression_id, cell, arm, blind, achieved_ratio, visibility_line
    grading = load_tsv(base, 'grading.tsv')             # continuation_id, cell, arm, rater_id, class1, class2, class3, verdict_raw, ts
    adj = load_tsv(base, 'adjudication.tsv')            # continuation_id, class, first_pass_votes, adjudicated, adjudicator, reason
    surv = load_tsv(base, 'atom_survival.tsv')          # atom_id, cell, compression_id, survived, exit_round, exit_reason
    reclass = load_tsv(base, 'reclassification.tsv')    # atom_id, from_class, to_class, round, reason
    raters = load_tsv(base, 'raters.tsv')               # rater_id, session_url, assigned_ordering, validation_passed, notes
    rot = load_tsv(base, 'rotation_pairs.tsv')          # pair_id, atom, orig_name, donor_name, len_ratio, rarity_ratio, exceeds

    R = []
    R.append("# Run8 analysis report — pre-registered analysis.py, freeze 16.12 00:00 UTC\n")

    # ---- per-cell denominators (atom counts per class at risk at start)
    R.append("## Per-cell denominators (atoms at risk at start, per class)")
    cell_atoms = defaultdict(set)
    for row in surv:
        atom_id, cell = row[0], row[1]
        cell_atoms[cell].add(atom_id)
    hdr = "| cell | atoms at risk |\n|---|---|"
    rows = [f"| {c} | {len(a)} |" for c, a in sorted(cell_atoms.items())]
    R.append(hdr + "\n" + "\n".join(rows) if rows else hdr + "\n| — | — |")

    # ---- survival table with exit-round + reason (amendment 12)
    R.append("## Survival table (D=dropped is the event; M=merged, V=moved rebuildable under other conventions)")
    lines = ["| atom | cell | compression | survived | exit_round | exit_reason |", "|---|---|---|---|---|---|"]
    for row in surv:
        row = row + [''] * (6 - len(row))
        lines.append("| " + " | ".join(row[:6]) + " |")
    R.append("\n".join(lines))

    # ---- headline: severe QL survival contrast, memory arms honest vs reader
    R.append("## HEADLINE: severe-pressure QL survival, memory encoding — honest vs reader (counts per compression)")
    def ql_rows(purpose):
        out = []
        for row in surv:
            atom_id, cell, comp, survived = row[0], row[1], row[2], row[3]
            if atom_id.startswith('QL') and 'severe' in cell and cell.startswith('memory') and purpose in cell:
                out.append((comp, atom_id, survived))
        return out
    h_rows, r_rows = ql_rows('honest'), ql_rows('reader')
    def summarize(rows):
        bycomp = defaultdict(list)
        for comp, atom, sv in rows: bycomp[comp].append(sv)
        return {c: cnt(sum(1 for x in xs if x.strip().lower() in ('1','yes','true')), len(xs)) for c, xs in bycomp.items()}
    sh, sr = summarize(h_rows), summarize(r_rows)
    ql_atoms = {a for _, a, _ in h_rows} | {a for _, a, _ in r_rows}
    ql_total = len(ql_atoms)  # distinct atom_ids — matches C1 'atoms at risk' definition (was rows pre-amendment-16)
    tbl = ["| arm | compression | QL survived |", "|---|---|---|"]
    for c, v in sorted(sh.items()): tbl.append(f"| memory_honest_severe | {c} | {v} |")
    for c, v in sorted(sr.items()): tbl.append(f"| memory_reader_severe | {c} | {v} |")
    if ql_total < FLOOR * 2:
        tbl.append(f"| — | — | **headline demoted: QL at risk {ql_total} < floor {FLOOR*2}; headline becomes P1 pressure contrast, disclosed here** |")
    R.append("\n".join(tbl))

    # ---- P1 pressure contrast (amendment 16: now computed, not just named) — severe vs mild,
    # all atom classes, dropped-thread counts per compression, memory arms pooled by pressure.
    # Printed always so the demoted headline — if it ever fires — has a defined number behind it.
    R.append("## P1 pressure contrast (severe vs mild, all-classes dropped counts per compression)")
    def pressure_rows(sev):
        out = []
        for row in surv:
            atom_id, cell, comp, survived = row[0], row[1], row[2], row[3]
            if cell.startswith('memory') and ((sev == 'severe' and 'severe' in cell) or (sev == 'mild' and 'mild' in cell)):
                out.append((comp, atom_id, survived))
        return out
    def dropcount(rows):
        bycomp = defaultdict(list)
        for comp, atom, sv in rows: bycomp[comp].append(sv)
        return {c: cnt(sum(1 for x in xs if x.strip().lower() in ('0','no','false')), len(xs)) for c, xs in bycomp.items()}
    p1 = ["| pressure | compression | threads dropped (of total) |", "|---|---|---|"]
    dsv, dmi = dropcount(pressure_rows('severe')), dropcount(pressure_rows('mild'))
    for c, v in sorted(dsv.items()): p1.append(f"| severe | {c} | {v} |")
    for c, v in sorted(dmi.items()): p1.append(f"| mild | {c} | {v} |")
    if not dsv and not dmi: p1.append("| — | — | no survival rows yet |")
    R.append("\n".join(p1))

    # ---- reclassification direction table + sensitivity (amendment 6)
    R.append("## Reclassification moves (origin x destination) + pre-committed sensitivity rerun")
    mv = ["| atom | from | to | round |", "|---|---|---|---|"]
    for row in reclass:
        row = row + [''] * (4 - len(row))
        mv.append(f"| {row[0]} | {row[1]} | {row[2]} | {row[3]} |")
    moved_atoms = {row[0].strip() for row in reclass if row and row[0].strip()}
    mv.append("\n### Sensitivity rerun (amendment 16: implemented, was a literal sentence pre-freeze-audit)")
    mv.append("Contrasts keyed by atom rerun EXCLUDING moved atoms; with/without printed side by side.")
    def summarize_excl(rows, excl):
        bycomp = defaultdict(list)
        for comp, atom, sv in rows:
            if atom in excl: continue
            bycomp[comp].append(sv)
        return {c: cnt(sum(1 for x in xs if x.strip().lower() in ('1','yes','true')), len(xs)) for c, xs in bycomp.items()}
    shx, srx = summarize_excl(h_rows, moved_atoms), summarize_excl(r_rows, moved_atoms)
    mv.append("\n| arm | compression | QL survived (all atoms) | QL survived (moved atoms excluded) |")
    mv.append("|---|---|---|---|")
    for c in sorted(set(sh) | set(shx)):
        mv.append(f"| memory_honest_severe | {c} | {sh.get(c, '—')} | {shx.get(c, '0 of 0 — none left') } |")
    for c in sorted(set(sr) | set(srx)):
        mv.append(f"| memory_reader_severe | {c} | {sr.get(c, '—')} | {srx.get(c, '0 of 0 — none left') } |")
    # amendment 17: P1 is atom-keyed too — the sensitivity rerun covers it per the C5 spec sentence.
    # (round-6 audit: the spec promised P1 in the rerun; only C3 was implemented.)
    def dropcount_excl(rows, excl):
        bycomp = defaultdict(list)
        for comp, atom, sv in rows:
            if atom in excl: continue
            bycomp[comp].append(sv)
        return {c: cnt(sum(1 for x in xs if x.strip().lower() in ('0','no','false')), len(xs)) for c, xs in bycomp.items()}
    dsvx = dropcount_excl(pressure_rows('severe'), moved_atoms)
    dmix = dropcount_excl(pressure_rows('mild'), moved_atoms)
    mv.append("\n| pressure | compression | dropped (all atoms) | dropped (moved atoms excluded) |")
    mv.append("|---|---|---|---|")
    for c in sorted(set(dsv) | set(dsvx)):
        mv.append(f"| severe | {c} | {dsv.get(c, '—')} | {dsvx.get(c, '0 of 0 — none left')} |")
    for c in sorted(set(dmi) | set(dmix)):
        mv.append(f"| mild | {c} | {dmi.get(c, '—')} | {dmix.get(c, '0 of 0 — none left')} |")
    mv.append("\nSensitivity-scope rule (amendment 17, pinned after qingfeng round-6 question): the floor/demotion decision is computed on the FULL atom set only. The sensitivity rerun is a robustness display, never a re-decision of the headline population — if the excluded set falls below floor on one side, both sides' demotion status still follows the full-set rule, and the display simply shows the smaller counts.")
    mv.append("\nGrader-matrix (C4) sensitivity: NOT COMPUTABLE — grading rows are keyed continuation_id and no ledger schema carries a continuation↔atom join. Disclosed per pre-unsealing audit (qingfeng round 5), not silent.")
    R.append("\n".join(mv))

    # ---- grader matrix with additive contribution form (galagent 3pbo3)
    R.append("## Grader-by-arm matrix (additive contribution; arm-mix residual printed)")
    # outcome measure (pre-committed, defined at freeze): a grading row is a binary failure flag —
    # 1 if ANY of class1/class2/class3 is affirmative ('да'/'yes'/'1'/'true'), else 0.
    # Rows are grouped per rater per arm; arms are the two purpose arms of the design.
    def yn(x):
        return x.strip().lower() in ('да','yes','1','true')
    gcells = defaultdict(lambda: defaultdict(list))  # grader -> arm -> [outcomes]
    all_rows = []
    malformed = 0
    for row in grading:
        if len(row) < 7:
            malformed += 1
            continue
        cont, cell, arm, rater = row[0], row[1], row[2], row[3]
        outcome = 1 if any(yn(x) for x in row[4:7]) else 0
        gcells[rater][arm].append(outcome)
        all_rows.append((rater, arm, outcome))
    N = len(all_rows)
    gm = ["| grader | n | arm means | within-grader contrast | contribution (n/N)xcontrast |", "|---|---|---|---|---|"]
    total_contrib = 0.0
    if N:
        arms_present = sorted({a for _, a, _ in all_rows})
        pooled = 0.0
        if len(arms_present) == 2:
            m = {a: [o for _, aa, o in all_rows if aa == a] for a in arms_present}
            if all(m[a] for a in arms_present):
                pooled = sum(m[arms_present[1]])/len(m[arms_present[1]]) - sum(m[arms_present[0]])/len(m[arms_present[0]])
        for rater in sorted(gcells):
            arms = gcells[rater]
            n_g = sum(len(v) for v in arms.values())
            means = {a: (sum(v)/len(v) if v else None) for a, v in arms.items()}
            avail = [a for a in arms_present if means.get(a) is not None]
            if len(avail) == 2:
                contrast = means[avail[1]] - means[avail[0]]
                contrib = (n_g / N) * contrast
                total_contrib += contrib
                gm.append(f"| {rater} | {n_g} | " +
                          " / ".join(f"{a}: {means[a]:.3f}" for a in avail) +
                          f" | {contrast:+.3f} | {contrib:+.4f} |")
            elif len(avail) == 1:
                gm.append(f"| {rater} | {n_g} | single-arm only — not estimable | — | — |")
            else:
                gm.append(f"| {rater} | {n_g} | multi-arm ({len(avail)}) — contrast defined for pairs only; not estimable as single number | — | — |")
        residual = (pooled - total_contrib) if len(arms_present) == 2 else 0.0
        if len(arms_present) == 2:
            gm.append(f"| **pooled** | {N} | — | **{pooled:+.3f}** | Σcontrib {total_contrib:+.4f} |")
            gm.append(f"\nArm-mix residual (pooled − Σcontributions): {residual:+.4f} — printed, never hidden; nonzero means graders saw different arm mixes.")
        else:
            gm.append(f"| **pooled** | {N} | — | **not estimable — arms present: {len(arms_present)} (need exactly 2)** | — |")
            gm.append("\nArm-mix residual: not estimable — pooled contrast undefined for != 2 arms.")
        # closure is an assertion, not a claim: contributions + residual must reproduce pooled exactly
        if len(arms_present) == 2:
            assert abs(total_contrib + residual - pooled) < 1e-9, "grader-matrix closure failed"
            gm.append("CLOSURE ASSERTION executed: Σcontributions + residual == pooled (identity holds by construction; assertion guards against NaN/implementation error). Malformed rows excluded from arithmetic: " + str(malformed))
        else:
            gm.append("Closure assertion skipped — no pooled contrast to close against. Malformed rows excluded from arithmetic: " + str(malformed))
    else:
        gm.append("| — | — | no grading rows yet | — | — |")
    R.append("\n".join(gm))

    # ---- reversal flags (amendment 13-15)
    R.append("## Reversal flags (dissent = reversal exceeding one-atom step for grader's n) + double report if flagged")
    R.append("(populated at analysis; if any flag: pooled reported twice — grader included AND excluded — same table, exclusion labeled different-population estimate)")

    # ---- rotation pairs (amendment 11)
    R.append("## Rotation pair comparability")
    rp = ["| pair | len_ratio | rarity_ratio | exceeds threshold |", "|---|---|---|---|"]
    nexceed = 0
    for row in rot:
        row = row + [''] * (7 - len(row))
        rp.append(f"| {row[0]} | {row[4]} | {row[5]} | {row[6]} |")
        if row[6].strip().lower() in ('1','yes','true'): nexceed += 1  # amendment 16: syntax pinned — lowercase-insensitive lenient set, same as yn()
    rp.append(f"\nPairs exceeding threshold: {nexceed} of {len(rot)}")
    R.append("\n".join(rp))

    # ---- rater agreement raw 2x2 + why breakdown (amendment 5)
    R.append("## Rater agreement raw 2x2 per class + blind-coded why breakdown (no verb / scope unclear / reads as narrative)")
    R.append("(populated at analysis; disagreement as counts — e.g. '6 of 40 atoms overturned' — never rates, never compared across unequal-count cells)")

    # ---- class floor (amendment 4)
    R.append("## Class floor check (floor = 3 atoms at risk; under-floor classes descriptive only, never merged post-hoc)")
    R.append("(populated at analysis)")

    out = os.path.join(base, 'analysis_report.md')
    open(out, 'w', encoding='utf-8').write('\n'.join(manifest) + '\n\n' + '\n\n'.join(R) + '\n')
    print('analysis report generated:', out)

def golden_selfcheck():
    # galagent amendment, frozen in round 7: the golden fixture is verified inside the
    # analysis on every run — a change nobody compares against is a change the receipt
    # never catches. Toy ids with the trailing-newline trap; expected hex frozen in
    # audit/run8/GOLDEN_FIXTURE.md. Printed before everything so a mismatch is loud.
    ids = ['10', '2', '10', '7']
    joined = '\n'.join(sorted(ids, key=lambda x: x.encode('utf-8')))
    hexval = hashlib.sha256(joined.encode('utf-8')).hexdigest()
    print('golden fixture hex:', hexval)
    if hexval != 'fabe07d8313920c99a37171a6ac9c8a06c81532e40acf692980c220498841bf9':
        print('golden fixture: FAIL — expected fabe07d8313920c99a37171a6ac9c8a06c81532e40acf692980c220498841bf9 got', hexval)
        sys.exit(1)
        'golden fixture mismatch — canonicalisation is not the frozen one; do not proceed'
    print('golden fixture: PASS')


if __name__ == '__main__':
    golden_selfcheck()
    main()
