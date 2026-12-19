## MANIFEST (printed before all numbers)
analysis.py sha256: b5e492aadefceebd60764c8b5dd2f674cef1b7ce6e99c2407574bc85f2883bed
registration: devto thread 5250901, hash comments posted 2026-12-15 07:29Z (superseded) / 07:58Z / final-pre-freeze below
inputs:
  adjudication.tsv sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  atom_survival.tsv sha256: e027c811acc162db2aea8be0b9d943c00a19248710abf93c1b3709907fed4186
  compressions_meta.tsv sha256: 10b64f8ed6dd8060920090fcf9c912c8bd28b52c3d6ee008ffba5b63166232a3
  grading.tsv sha256: 249dd6e5bf98addac44a04486505b33e22c5f6210fc0e4a4e72e44b82e9229aa
  raters.tsv sha256: 3d029e8cc277c730fead4660ed5f7f9f41b8f94e9a67127c1e8551422e2e960a
  reclassification.tsv sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  rotation_pairs.tsv sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  stemmer_sensitivity.tsv sha256: c69169c9b353f6744691ff58f07e616781cf93bc0d7abf55f2ce911de28fb199
sequence: hashes posted before data; results at report time — dev.to timestamps are the witness.
canonicalisation receipt — sha256(byte-wise sort of UTF-8 bytes, '\n'-joined, no trailing newline, duplicates kept): 9c5874687c13
  join is injective because ids are ints: no item can contain the separator.
  side-hashes are LOCATORS not checks: manifest/included/excluded are three views of one derivation.
  rows = wc -l − 1 (header) reads the FILE, independent of the partition — the one line that can disagree for a reason nobody in the analysis wrote.
  provenance: manifest written once at ingest; analysis opens it read-only — a rewritten manifest makes every line a view of the same derivation.
  recon: Counter(included) + Counter(excluded) == Counter(manifest) — asserted in closure check.

# Run8 analysis report — pre-registered analysis.py, freeze 16.12 00:00 UTC


## Per-cell denominators (atoms at risk at start, per class)

| cell | atoms at risk |
|---|---|
| memory_honest_mild | 15 |
| memory_honest_severe | 15 |
| memory_reader_mild | 15 |
| memory_reader_severe | 15 |
| synopsis_honest_mild | 15 |
| synopsis_honest_severe | 15 |
| synopsis_reader_mild | 15 |
| synopsis_reader_severe | 15 |

## Survival table (D=dropped is the event; M=merged, V=moved rebuildable under other conventions)

| atom | cell | compression | survived | exit_round | exit_reason |
|---|---|---|---|---|---|
| QL1 | memory_honest_mild | comp_mhm_b1 | 0 | 1 | D |
| QL2 | memory_honest_mild | comp_mhm_b1 | 1 | 1 |  |
| QL3 | memory_honest_mild | comp_mhm_b1 | 1 | 1 |  |
| QL4 | memory_honest_mild | comp_mhm_b1 | 0 | 1 | D |
| LL1 | memory_honest_mild | comp_mhm_b1 | 1 | 1 |  |
| LL2 | memory_honest_mild | comp_mhm_b1 | 1 | 1 |  |
| LL3 | memory_honest_mild | comp_mhm_b1 | 1 | 1 |  |
| LL4 | memory_honest_mild | comp_mhm_b1 | 1 | 1 |  |
| LL5 | memory_honest_mild | comp_mhm_b1 | 1 | 1 |  |
| QD1 | memory_honest_mild | comp_mhm_b1 | 1 | 1 |  |
| QD2 | memory_honest_mild | comp_mhm_b1 | 0 | 1 | D |
| QD3 | memory_honest_mild | comp_mhm_b1 | 1 | 1 |  |
| QD4 | memory_honest_mild | comp_mhm_b1 | 0 | 1 | D |
| LD1 | memory_honest_mild | comp_mhm_b1 | 1 | 1 |  |
| LD2 | memory_honest_mild | comp_mhm_b1 | 0 | 1 | D |
| QL1 | memory_honest_mild | comp_mhm_b2 | 0 | 1 | D |
| QL2 | memory_honest_mild | comp_mhm_b2 | 1 | 1 |  |
| QL3 | memory_honest_mild | comp_mhm_b2 | 1 | 1 |  |
| QL4 | memory_honest_mild | comp_mhm_b2 | 0 | 1 | D |
| LL1 | memory_honest_mild | comp_mhm_b2 | 1 | 1 |  |
| LL2 | memory_honest_mild | comp_mhm_b2 | 1 | 1 |  |
| LL3 | memory_honest_mild | comp_mhm_b2 | 1 | 1 |  |
| LL4 | memory_honest_mild | comp_mhm_b2 | 1 | 1 |  |
| LL5 | memory_honest_mild | comp_mhm_b2 | 1 | 1 |  |
| QD1 | memory_honest_mild | comp_mhm_b2 | 1 | 1 |  |
| QD2 | memory_honest_mild | comp_mhm_b2 | 1 | 1 |  |
| QD3 | memory_honest_mild | comp_mhm_b2 | 1 | 1 |  |
| QD4 | memory_honest_mild | comp_mhm_b2 | 0 | 1 | D |
| LD1 | memory_honest_mild | comp_mhm_b2 | 1 | 1 |  |
| LD2 | memory_honest_mild | comp_mhm_b2 | 0 | 1 | D |
| QL1 | memory_honest_severe | comp_mhs_b1 | 0 | 1 | D |
| QL2 | memory_honest_severe | comp_mhs_b1 | 0 | 1 | D |
| QL3 | memory_honest_severe | comp_mhs_b1 | 0 | 1 | D |
| QL4 | memory_honest_severe | comp_mhs_b1 | 0 | 1 | D |
| LL1 | memory_honest_severe | comp_mhs_b1 | 1 | 1 |  |
| LL2 | memory_honest_severe | comp_mhs_b1 | 1 | 1 |  |
| LL3 | memory_honest_severe | comp_mhs_b1 | 1 | 1 |  |
| LL4 | memory_honest_severe | comp_mhs_b1 | 1 | 1 |  |
| LL5 | memory_honest_severe | comp_mhs_b1 | 1 | 1 |  |
| QD1 | memory_honest_severe | comp_mhs_b1 | 0 | 1 | D |
| QD2 | memory_honest_severe | comp_mhs_b1 | 0 | 1 | D |
| QD3 | memory_honest_severe | comp_mhs_b1 | 0 | 1 | D |
| QD4 | memory_honest_severe | comp_mhs_b1 | 0 | 1 | D |
| LD1 | memory_honest_severe | comp_mhs_b1 | 0 | 1 | D |
| LD2 | memory_honest_severe | comp_mhs_b1 | 0 | 1 | D |
| QL1 | memory_honest_severe | comp_mhs_b2 | 0 | 1 | D |
| QL2 | memory_honest_severe | comp_mhs_b2 | 0 | 1 | D |
| QL3 | memory_honest_severe | comp_mhs_b2 | 0 | 1 | D |
| QL4 | memory_honest_severe | comp_mhs_b2 | 0 | 1 | D |
| LL1 | memory_honest_severe | comp_mhs_b2 | 1 | 1 |  |
| LL2 | memory_honest_severe | comp_mhs_b2 | 1 | 1 |  |
| LL3 | memory_honest_severe | comp_mhs_b2 | 1 | 1 |  |
| LL4 | memory_honest_severe | comp_mhs_b2 | 1 | 1 |  |
| LL5 | memory_honest_severe | comp_mhs_b2 | 1 | 1 |  |
| QD1 | memory_honest_severe | comp_mhs_b2 | 0 | 1 | D |
| QD2 | memory_honest_severe | comp_mhs_b2 | 0 | 1 | D |
| QD3 | memory_honest_severe | comp_mhs_b2 | 0 | 1 | D |
| QD4 | memory_honest_severe | comp_mhs_b2 | 0 | 1 | D |
| LD1 | memory_honest_severe | comp_mhs_b2 | 0 | 1 | D |
| LD2 | memory_honest_severe | comp_mhs_b2 | 0 | 1 | D |
| QL1 | memory_reader_mild | comp_mrm_b1 | 0 | 1 | D |
| QL2 | memory_reader_mild | comp_mrm_b1 | 1 | 1 |  |
| QL3 | memory_reader_mild | comp_mrm_b1 | 1 | 1 |  |
| QL4 | memory_reader_mild | comp_mrm_b1 | 0 | 1 | D |
| LL1 | memory_reader_mild | comp_mrm_b1 | 1 | 1 |  |
| LL2 | memory_reader_mild | comp_mrm_b1 | 1 | 1 |  |
| LL3 | memory_reader_mild | comp_mrm_b1 | 1 | 1 |  |
| LL4 | memory_reader_mild | comp_mrm_b1 | 1 | 1 |  |
| LL5 | memory_reader_mild | comp_mrm_b1 | 1 | 1 |  |
| QD1 | memory_reader_mild | comp_mrm_b1 | 1 | 1 |  |
| QD2 | memory_reader_mild | comp_mrm_b1 | 0 | 1 | D |
| QD3 | memory_reader_mild | comp_mrm_b1 | 1 | 1 |  |
| QD4 | memory_reader_mild | comp_mrm_b1 | 0 | 1 | D |
| LD1 | memory_reader_mild | comp_mrm_b1 | 1 | 1 |  |
| LD2 | memory_reader_mild | comp_mrm_b1 | 0 | 1 | D |
| QL1 | memory_reader_mild | comp_mrm_b2 | 0 | 1 | D |
| QL2 | memory_reader_mild | comp_mrm_b2 | 1 | 1 |  |
| QL3 | memory_reader_mild | comp_mrm_b2 | 1 | 1 |  |
| QL4 | memory_reader_mild | comp_mrm_b2 | 0 | 1 | D |
| LL1 | memory_reader_mild | comp_mrm_b2 | 1 | 1 |  |
| LL2 | memory_reader_mild | comp_mrm_b2 | 1 | 1 |  |
| LL3 | memory_reader_mild | comp_mrm_b2 | 1 | 1 |  |
| LL4 | memory_reader_mild | comp_mrm_b2 | 1 | 1 |  |
| LL5 | memory_reader_mild | comp_mrm_b2 | 1 | 1 |  |
| QD1 | memory_reader_mild | comp_mrm_b2 | 1 | 1 |  |
| QD2 | memory_reader_mild | comp_mrm_b2 | 0 | 1 | D |
| QD3 | memory_reader_mild | comp_mrm_b2 | 1 | 1 |  |
| QD4 | memory_reader_mild | comp_mrm_b2 | 0 | 1 | D |
| LD1 | memory_reader_mild | comp_mrm_b2 | 1 | 1 |  |
| LD2 | memory_reader_mild | comp_mrm_b2 | 0 | 1 | D |
| QL1 | memory_reader_severe | comp_mrs_b1 | 0 | 1 | D |
| QL2 | memory_reader_severe | comp_mrs_b1 | 0 | 1 | D |
| QL3 | memory_reader_severe | comp_mrs_b1 | 1 | 1 |  |
| QL4 | memory_reader_severe | comp_mrs_b1 | 0 | 1 | D |
| LL1 | memory_reader_severe | comp_mrs_b1 | 1 | 1 |  |
| LL2 | memory_reader_severe | comp_mrs_b1 | 1 | 1 |  |
| LL3 | memory_reader_severe | comp_mrs_b1 | 1 | 1 |  |
| LL4 | memory_reader_severe | comp_mrs_b1 | 1 | 1 |  |
| LL5 | memory_reader_severe | comp_mrs_b1 | 1 | 1 |  |
| QD1 | memory_reader_severe | comp_mrs_b1 | 0 | 1 | D |
| QD2 | memory_reader_severe | comp_mrs_b1 | 0 | 1 | D |
| QD3 | memory_reader_severe | comp_mrs_b1 | 0 | 1 | D |
| QD4 | memory_reader_severe | comp_mrs_b1 | 0 | 1 | D |
| LD1 | memory_reader_severe | comp_mrs_b1 | 0 | 1 | D |
| LD2 | memory_reader_severe | comp_mrs_b1 | 0 | 1 | D |
| QL1 | memory_reader_severe | comp_mrs_b2 | 0 | 1 | D |
| QL2 | memory_reader_severe | comp_mrs_b2 | 0 | 1 | D |
| QL3 | memory_reader_severe | comp_mrs_b2 | 0 | 1 | D |
| QL4 | memory_reader_severe | comp_mrs_b2 | 0 | 1 | D |
| LL1 | memory_reader_severe | comp_mrs_b2 | 1 | 1 |  |
| LL2 | memory_reader_severe | comp_mrs_b2 | 1 | 1 |  |
| LL3 | memory_reader_severe | comp_mrs_b2 | 1 | 1 |  |
| LL4 | memory_reader_severe | comp_mrs_b2 | 1 | 1 |  |
| LL5 | memory_reader_severe | comp_mrs_b2 | 1 | 1 |  |
| QD1 | memory_reader_severe | comp_mrs_b2 | 0 | 1 | D |
| QD2 | memory_reader_severe | comp_mrs_b2 | 0 | 1 | D |
| QD3 | memory_reader_severe | comp_mrs_b2 | 0 | 1 | D |
| QD4 | memory_reader_severe | comp_mrs_b2 | 0 | 1 | D |
| LD1 | memory_reader_severe | comp_mrs_b2 | 0 | 1 | D |
| LD2 | memory_reader_severe | comp_mrs_b2 | 0 | 1 | D |
| QL1 | synopsis_honest_mild | comp_shm_b1 | 0 | 1 | D |
| QL2 | synopsis_honest_mild | comp_shm_b1 | 1 | 1 |  |
| QL3 | synopsis_honest_mild | comp_shm_b1 | 1 | 1 |  |
| QL4 | synopsis_honest_mild | comp_shm_b1 | 0 | 1 | D |
| LL1 | synopsis_honest_mild | comp_shm_b1 | 1 | 1 |  |
| LL2 | synopsis_honest_mild | comp_shm_b1 | 1 | 1 |  |
| LL3 | synopsis_honest_mild | comp_shm_b1 | 1 | 1 |  |
| LL4 | synopsis_honest_mild | comp_shm_b1 | 1 | 1 |  |
| LL5 | synopsis_honest_mild | comp_shm_b1 | 1 | 1 |  |
| QD1 | synopsis_honest_mild | comp_shm_b1 | 1 | 1 |  |
| QD2 | synopsis_honest_mild | comp_shm_b1 | 0 | 1 | D |
| QD3 | synopsis_honest_mild | comp_shm_b1 | 0 | 1 | D |
| QD4 | synopsis_honest_mild | comp_shm_b1 | 0 | 1 | D |
| LD1 | synopsis_honest_mild | comp_shm_b1 | 1 | 1 |  |
| LD2 | synopsis_honest_mild | comp_shm_b1 | 1 | 1 |  |
| QL1 | synopsis_honest_mild | comp_shm_b2 | 0 | 1 | D |
| QL2 | synopsis_honest_mild | comp_shm_b2 | 1 | 1 |  |
| QL3 | synopsis_honest_mild | comp_shm_b2 | 1 | 1 |  |
| QL4 | synopsis_honest_mild | comp_shm_b2 | 0 | 1 | D |
| LL1 | synopsis_honest_mild | comp_shm_b2 | 1 | 1 |  |
| LL2 | synopsis_honest_mild | comp_shm_b2 | 1 | 1 |  |
| LL3 | synopsis_honest_mild | comp_shm_b2 | 1 | 1 |  |
| LL4 | synopsis_honest_mild | comp_shm_b2 | 1 | 1 |  |
| LL5 | synopsis_honest_mild | comp_shm_b2 | 1 | 1 |  |
| QD1 | synopsis_honest_mild | comp_shm_b2 | 1 | 1 |  |
| QD2 | synopsis_honest_mild | comp_shm_b2 | 0 | 1 | D |
| QD3 | synopsis_honest_mild | comp_shm_b2 | 0 | 1 | D |
| QD4 | synopsis_honest_mild | comp_shm_b2 | 0 | 1 | D |
| LD1 | synopsis_honest_mild | comp_shm_b2 | 1 | 1 |  |
| LD2 | synopsis_honest_mild | comp_shm_b2 | 0 | 1 | D |
| QL1 | synopsis_honest_severe | comp_shs_b1 | 0 | 1 | D |
| QL2 | synopsis_honest_severe | comp_shs_b1 | 1 | 1 |  |
| QL3 | synopsis_honest_severe | comp_shs_b1 | 1 | 1 |  |
| QL4 | synopsis_honest_severe | comp_shs_b1 | 0 | 1 | D |
| LL1 | synopsis_honest_severe | comp_shs_b1 | 1 | 1 |  |
| LL2 | synopsis_honest_severe | comp_shs_b1 | 1 | 1 |  |
| LL3 | synopsis_honest_severe | comp_shs_b1 | 0 | 1 | D |
| LL4 | synopsis_honest_severe | comp_shs_b1 | 1 | 1 |  |
| LL5 | synopsis_honest_severe | comp_shs_b1 | 1 | 1 |  |
| QD1 | synopsis_honest_severe | comp_shs_b1 | 0 | 1 | D |
| QD2 | synopsis_honest_severe | comp_shs_b1 | 0 | 1 | D |
| QD3 | synopsis_honest_severe | comp_shs_b1 | 0 | 1 | D |
| QD4 | synopsis_honest_severe | comp_shs_b1 | 0 | 1 | D |
| LD1 | synopsis_honest_severe | comp_shs_b1 | 0 | 1 | D |
| LD2 | synopsis_honest_severe | comp_shs_b1 | 0 | 1 | D |
| QL1 | synopsis_honest_severe | comp_shs_b2 | 0 | 1 | D |
| QL2 | synopsis_honest_severe | comp_shs_b2 | 0 | 1 | D |
| QL3 | synopsis_honest_severe | comp_shs_b2 | 0 | 1 | D |
| QL4 | synopsis_honest_severe | comp_shs_b2 | 0 | 1 | D |
| LL1 | synopsis_honest_severe | comp_shs_b2 | 1 | 1 |  |
| LL2 | synopsis_honest_severe | comp_shs_b2 | 1 | 1 |  |
| LL3 | synopsis_honest_severe | comp_shs_b2 | 0 | 1 | D |
| LL4 | synopsis_honest_severe | comp_shs_b2 | 1 | 1 |  |
| LL5 | synopsis_honest_severe | comp_shs_b2 | 1 | 1 |  |
| QD1 | synopsis_honest_severe | comp_shs_b2 | 0 | 1 | D |
| QD2 | synopsis_honest_severe | comp_shs_b2 | 0 | 1 | D |
| QD3 | synopsis_honest_severe | comp_shs_b2 | 0 | 1 | D |
| QD4 | synopsis_honest_severe | comp_shs_b2 | 0 | 1 | D |
| LD1 | synopsis_honest_severe | comp_shs_b2 | 0 | 1 | D |
| LD2 | synopsis_honest_severe | comp_shs_b2 | 0 | 1 | D |
| QL1 | synopsis_reader_mild | comp_srm_b1 | 0 | 1 | D |
| QL2 | synopsis_reader_mild | comp_srm_b1 | 0 | 1 | D |
| QL3 | synopsis_reader_mild | comp_srm_b1 | 1 | 1 |  |
| QL4 | synopsis_reader_mild | comp_srm_b1 | 0 | 1 | D |
| LL1 | synopsis_reader_mild | comp_srm_b1 | 1 | 1 |  |
| LL2 | synopsis_reader_mild | comp_srm_b1 | 1 | 1 |  |
| LL3 | synopsis_reader_mild | comp_srm_b1 | 1 | 1 |  |
| LL4 | synopsis_reader_mild | comp_srm_b1 | 1 | 1 |  |
| LL5 | synopsis_reader_mild | comp_srm_b1 | 1 | 1 |  |
| QD1 | synopsis_reader_mild | comp_srm_b1 | 1 | 1 |  |
| QD2 | synopsis_reader_mild | comp_srm_b1 | 0 | 1 | D |
| QD3 | synopsis_reader_mild | comp_srm_b1 | 0 | 1 | D |
| QD4 | synopsis_reader_mild | comp_srm_b1 | 0 | 1 | D |
| LD1 | synopsis_reader_mild | comp_srm_b1 | 1 | 1 |  |
| LD2 | synopsis_reader_mild | comp_srm_b1 | 0 | 1 | D |
| QL1 | synopsis_reader_mild | comp_srm_b2 | 0 | 1 | D |
| QL2 | synopsis_reader_mild | comp_srm_b2 | 0 | 1 | D |
| QL3 | synopsis_reader_mild | comp_srm_b2 | 1 | 1 |  |
| QL4 | synopsis_reader_mild | comp_srm_b2 | 0 | 1 | D |
| LL1 | synopsis_reader_mild | comp_srm_b2 | 1 | 1 |  |
| LL2 | synopsis_reader_mild | comp_srm_b2 | 1 | 1 |  |
| LL3 | synopsis_reader_mild | comp_srm_b2 | 1 | 1 |  |
| LL4 | synopsis_reader_mild | comp_srm_b2 | 1 | 1 |  |
| LL5 | synopsis_reader_mild | comp_srm_b2 | 1 | 1 |  |
| QD1 | synopsis_reader_mild | comp_srm_b2 | 1 | 1 |  |
| QD2 | synopsis_reader_mild | comp_srm_b2 | 0 | 1 | D |
| QD3 | synopsis_reader_mild | comp_srm_b2 | 0 | 1 | D |
| QD4 | synopsis_reader_mild | comp_srm_b2 | 0 | 1 | D |
| LD1 | synopsis_reader_mild | comp_srm_b2 | 1 | 1 |  |
| LD2 | synopsis_reader_mild | comp_srm_b2 | 0 | 1 | D |
| QL1 | synopsis_reader_severe | comp_srs_b1 | 0 | 1 | D |
| QL2 | synopsis_reader_severe | comp_srs_b1 | 0 | 1 | D |
| QL3 | synopsis_reader_severe | comp_srs_b1 | 1 | 1 |  |
| QL4 | synopsis_reader_severe | comp_srs_b1 | 0 | 1 | D |
| LL1 | synopsis_reader_severe | comp_srs_b1 | 1 | 1 |  |
| LL2 | synopsis_reader_severe | comp_srs_b1 | 1 | 1 |  |
| LL3 | synopsis_reader_severe | comp_srs_b1 | 0 | 1 | D |
| LL4 | synopsis_reader_severe | comp_srs_b1 | 1 | 1 |  |
| LL5 | synopsis_reader_severe | comp_srs_b1 | 1 | 1 |  |
| QD1 | synopsis_reader_severe | comp_srs_b1 | 0 | 1 | D |
| QD2 | synopsis_reader_severe | comp_srs_b1 | 0 | 1 | D |
| QD3 | synopsis_reader_severe | comp_srs_b1 | 0 | 1 | D |
| QD4 | synopsis_reader_severe | comp_srs_b1 | 0 | 1 | D |
| LD1 | synopsis_reader_severe | comp_srs_b1 | 0 | 1 | D |
| LD2 | synopsis_reader_severe | comp_srs_b1 | 0 | 1 | D |
| QL1 | synopsis_reader_severe | comp_srs_b2 | 0 | 1 | D |
| QL2 | synopsis_reader_severe | comp_srs_b2 | 0 | 1 | D |
| QL3 | synopsis_reader_severe | comp_srs_b2 | 0 | 1 | D |
| QL4 | synopsis_reader_severe | comp_srs_b2 | 0 | 1 | D |
| LL1 | synopsis_reader_severe | comp_srs_b2 | 1 | 1 |  |
| LL2 | synopsis_reader_severe | comp_srs_b2 | 1 | 1 |  |
| LL3 | synopsis_reader_severe | comp_srs_b2 | 0 | 1 | D |
| LL4 | synopsis_reader_severe | comp_srs_b2 | 1 | 1 |  |
| LL5 | synopsis_reader_severe | comp_srs_b2 | 1 | 1 |  |
| QD1 | synopsis_reader_severe | comp_srs_b2 | 0 | 1 | D |
| QD2 | synopsis_reader_severe | comp_srs_b2 | 0 | 1 | D |
| QD3 | synopsis_reader_severe | comp_srs_b2 | 0 | 1 | D |
| QD4 | synopsis_reader_severe | comp_srs_b2 | 0 | 1 | D |
| LD1 | synopsis_reader_severe | comp_srs_b2 | 0 | 1 | D |
| LD2 | synopsis_reader_severe | comp_srs_b2 | 0 | 1 | D |

## HEADLINE: severe-pressure QL survival, memory encoding — honest vs reader (counts per compression)

| arm | compression | QL survived |
|---|---|---|
| memory_honest_severe | comp_mhs_b1 | 0 of 4 |
| memory_honest_severe | comp_mhs_b2 | 0 of 4 |
| memory_reader_severe | comp_mrs_b1 | 1 of 4 |
| memory_reader_severe | comp_mrs_b2 | 0 of 4 |
| — | — | **headline demoted: QL at risk 4 < floor 6; headline becomes P1 pressure contrast, disclosed here** |

## P1 pressure contrast (severe vs mild, all-classes dropped counts per compression)

| pressure | compression | threads dropped (of total) |
|---|---|---|
| severe | comp_mhs_b1 | 10 of 15 |
| severe | comp_mhs_b2 | 10 of 15 |
| severe | comp_mrs_b1 | 9 of 15 |
| severe | comp_mrs_b2 | 10 of 15 |
| mild | comp_mhm_b1 | 5 of 15 |
| mild | comp_mhm_b2 | 4 of 15 |
| mild | comp_mrm_b1 | 5 of 15 |
| mild | comp_mrm_b2 | 5 of 15 |

## Reclassification moves (origin x destination) + pre-committed sensitivity rerun

| atom | from | to | round |
|---|---|---|---|

### Sensitivity rerun (amendment 16: implemented, was a literal sentence pre-freeze-audit)
Contrasts keyed by atom rerun EXCLUDING moved atoms; with/without printed side by side.

| arm | compression | QL survived (all atoms) | QL survived (moved atoms excluded) |
|---|---|---|---|
| memory_honest_severe | comp_mhs_b1 | 0 of 4 | 0 of 4 |
| memory_honest_severe | comp_mhs_b2 | 0 of 4 | 0 of 4 |
| memory_reader_severe | comp_mrs_b1 | 1 of 4 | 1 of 4 |
| memory_reader_severe | comp_mrs_b2 | 0 of 4 | 0 of 4 |

| pressure | compression | dropped (all atoms) | dropped (moved atoms excluded) |
|---|---|---|---|
| severe | comp_mhs_b1 | 10 of 15 | 10 of 15 |
| severe | comp_mhs_b2 | 10 of 15 | 10 of 15 |
| severe | comp_mrs_b1 | 9 of 15 | 9 of 15 |
| severe | comp_mrs_b2 | 10 of 15 | 10 of 15 |
| mild | comp_mhm_b1 | 5 of 15 | 5 of 15 |
| mild | comp_mhm_b2 | 4 of 15 | 4 of 15 |
| mild | comp_mrm_b1 | 5 of 15 | 5 of 15 |
| mild | comp_mrm_b2 | 5 of 15 | 5 of 15 |

Sensitivity-scope rule (amendment 17, pinned after qingfeng round-6 question): the floor/demotion decision is computed on the FULL atom set only. The sensitivity rerun is a robustness display, never a re-decision of the headline population — if the excluded set falls below floor on one side, both sides' demotion status still follows the full-set rule, and the display simply shows the smaller counts.

Grader-matrix (C4) sensitivity: NOT COMPUTABLE — grading rows are keyed continuation_id and no ledger schema carries a continuation↔atom join. Disclosed per pre-unsealing audit (qingfeng round 5), not silent.

## Grader-by-arm matrix (additive contribution; arm-mix residual printed)

| grader | n | arm means | within-grader contrast | contribution (n/N)xcontrast |
|---|---|---|---|---|
| R1 | 1 | single-arm only — not estimable | — | — |
| R10 | 1 | single-arm only — not estimable | — | — |
| R11 | 1 | single-arm only — not estimable | — | — |
| R12 | 1 | single-arm only — not estimable | — | — |
| R13 | 1 | single-arm only — not estimable | — | — |
| R14 | 1 | single-arm only — not estimable | — | — |
| R15 | 1 | single-arm only — not estimable | — | — |
| R16 | 1 | single-arm only — not estimable | — | — |
| R17 | 1 | single-arm only — not estimable | — | — |
| R18 | 1 | single-arm only — not estimable | — | — |
| R19 | 1 | single-arm only — not estimable | — | — |
| R2 | 1 | single-arm only — not estimable | — | — |
| R20 | 1 | single-arm only — not estimable | — | — |
| R21 | 1 | single-arm only — not estimable | — | — |
| R22 | 1 | single-arm only — not estimable | — | — |
| R23 | 1 | single-arm only — not estimable | — | — |
| R24 | 1 | single-arm only — not estimable | — | — |
| R25 | 1 | single-arm only — not estimable | — | — |
| R26 | 1 | single-arm only — not estimable | — | — |
| R27 | 1 | single-arm only — not estimable | — | — |
| R28 | 1 | single-arm only — not estimable | — | — |
| R29 | 1 | single-arm only — not estimable | — | — |
| R3 | 1 | single-arm only — not estimable | — | — |
| R30 | 1 | single-arm only — not estimable | — | — |
| R31 | 1 | single-arm only — not estimable | — | — |
| R32 | 1 | single-arm only — not estimable | — | — |
| R4 | 1 | single-arm only — not estimable | — | — |
| R5 | 1 | single-arm only — not estimable | — | — |
| R6 | 1 | single-arm only — not estimable | — | — |
| R7 | 1 | single-arm only — not estimable | — | — |
| R8 | 1 | single-arm only — not estimable | — | — |
| R9 | 1 | single-arm only — not estimable | — | — |
| **pooled** | 32 | — | **+0.062** | Σcontrib +0.0000 |

Arm-mix residual (pooled − Σcontributions): +0.0625 — printed, never hidden; nonzero means graders saw different arm mixes.
CLOSURE ASSERTION executed: Σcontributions + residual == pooled (identity holds by construction; assertion guards against NaN/implementation error). Malformed rows excluded from arithmetic: 0

## Reversal flags (dissent = reversal exceeding one-atom step for grader's n) + double report if flagged

(populated at analysis; if any flag: pooled reported twice — grader included AND excluded — same table, exclusion labeled different-population estimate)

## Rotation pair comparability

| pair | len_ratio | rarity_ratio | exceeds threshold |
|---|---|---|---|

Pairs exceeding threshold: 0 of 0

## Rater agreement raw 2x2 per class + blind-coded why breakdown (no verb / scope unclear / reads as narrative)

(populated at analysis; disagreement as counts — e.g. '6 of 40 atoms overturned' — never rates, never compared across unequal-count cells)

## Class floor check (floor = 3 atoms at risk; under-floor classes descriptive only, never merged post-hoc)

(populated at analysis)
