## MANIFEST (printed before all numbers)
analysis.py sha256: 45571c9084e8fe4f58afbefbff0a12105e2a811736fc78213367df695611c881
registration: devto thread 5250901, hash comments posted 2026-12-15 07:29Z (superseded) / 07:58Z / final-pre-freeze below
inputs:
  atom_survival.tsv sha256: 4ccf68a89e30520b14db97f09889ac2a15f56d2aae0a87de0c5e9e7d1731f09c
  grading.tsv sha256: 45b8b909610447f531b3c61ecd4ccdba234ce931ecef78131d518aaf9e712436
  raters.tsv sha256: bf5c867ad4efa03681fab872d7b4c1f1dac252895c8aaf2a5858c1c971ab55b9
  reclassification.tsv sha256: 29a2582fbed8bddc1031f2c9dfb6767da81d205f30a457037451c4bb9a2742c1
  rotation_pairs.tsv sha256: 872b43162a6e9ec2ef78846fe65913f1575fd04a55322f2dad906e9e4c295195
sequence: hashes posted before data; results at report time — dev.to timestamps are the witness.
canonicalisation receipt — sha256(byte-wise sort of UTF-8 bytes, '\n'-joined, no trailing newline, duplicates kept): d6e0fbb8f1e0
  join is injective because ids are ints: no item can contain the separator.
  side-hashes are LOCATORS not checks: manifest/included/excluded are three views of one derivation.
  rows = wc -l − 1 (header) reads the FILE, independent of the partition — the one line that can disagree for a reason nobody in the analysis wrote.
  provenance: manifest written once at ingest; analysis opens it read-only — a rewritten manifest makes every line a view of the same derivation.
  recon: Counter(included) + Counter(excluded) == Counter(manifest) — asserted in closure check.

# Run8 analysis report — pre-registered analysis.py, freeze 16.12 00:00 UTC


## Per-cell denominators (atoms at risk at start, per class)

| cell | atoms at risk |
|---|---|
| memory_honest_severe | 3 |
| memory_reader_severe | 1 |

## Survival table (D=dropped is the event; M=merged, V=moved rebuildable under other conventions)

| atom | cell | compression | survived | exit_round | exit_reason |
|---|---|---|---|---|---|
| QL1 | memory_honest_severe | comp_mhs_b1 | 1 |  |  |
| QL2 | memory_honest_severe | comp_mhs_b1 | 0 | 1 | D |
| QL1 | memory_reader_severe | comp_mrs_b1 | 0 | 1 | D |
| LL1 | memory_honest_severe | comp_mhs_b1 | 1 |  |  |

## HEADLINE: severe-pressure QL survival, memory encoding — honest vs reader (counts per compression)

| arm | compression | QL survived |
|---|---|---|
| memory_honest_severe | comp_mhs_b1 | 1 of 2 |
| memory_reader_severe | comp_mrs_b1 | 0 of 1 |
| — | — | **headline demoted: QL at risk 3 < floor 6; headline becomes P1 pressure contrast, disclosed here** |

## Reclassification moves (origin x destination) + pre-committed sensitivity rerun

| atom | from | to | round |
|---|---|---|---|
| LL4 | LL | QL | 2 |

Sensitivity: contrasts rerun EXCLUDING moved atoms; both numbers (with/without) printed side by side.

## Grader-by-arm matrix (additive contribution; arm-mix residual printed)

| grader | n | arm means | within-grader contrast | contribution (n/N)xcontrast |
|---|---|---|---|---|
| R1 | 3 | memory_honest: 0.500 / memory_reader: 1.000 | +0.500 | +0.3000 |
| R2 | 2 | memory_honest: 0.000 / memory_reader: 1.000 | +1.000 | +0.4000 |
| **pooled** | 5 | — | **+0.667** | Σcontrib +0.7000 |

Arm-mix residual (pooled − Σcontributions): -0.0333 — printed, never hidden; nonzero means graders saw different arm mixes.
CLOSURE ASSERTION executed: Σcontributions + residual == pooled (identity holds by construction; assertion guards against NaN/implementation error). Malformed rows excluded from arithmetic: 0

## Reversal flags (dissent = reversal exceeding one-atom step for grader's n) + double report if flagged

(populated at analysis; if any flag: pooled reported twice — grader included AND excluded — same table, exclusion labeled different-population estimate)

## Rotation pair comparability

| pair | len_ratio | rarity_ratio | exceeds threshold |
|---|---|---|---|
| pair1 | 0.98 | 0 |  |

Pairs exceeding threshold: 0 of 1

## Rater agreement raw 2x2 per class + blind-coded why breakdown (no verb / scope unclear / reads as narrative)

(populated at analysis; disagreement as counts — e.g. '6 of 40 atoms overturned' — never rates, never compared across unequal-count cells)

## Class floor check (floor = 3 atoms at risk; under-floor classes descriptive only, never merged post-hoc)

(populated at analysis)
