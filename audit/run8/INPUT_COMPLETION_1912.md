# Input completion disclosure — 19.12 (unsealing day, before analysis run)

`rater_mapping.json` as frozen contained only the 12 batch-1 entries; batches 2/3 cells were never added (pre-freeze omission, discovered at unsealing when convert_to_ledgers.py halted on lookup misses).

Completion performed mechanically: the 20 missing (cell, rater) entries were derived verbatim from `verdicts_batch2.json` / `verdicts_batch3.json`, whose rows carry authoritative `cell`, `rater`, `session` fields written by the rater harness at verdict time — the same source the original batch-1 mapping was built from. Correctness proof: re-deriving batch-1 entries from `verdicts_batch1.json` reproduces the frozen mapping 12/12 exactly.

Scope of change: rater pseudonym labels only. No verdict content, no atom data, no compression/continuation text touched. Cannot favor any outcome: the join is identity-only and total (all 32 rows, no selection).

New rater_mapping.json sha256: 638e7a16e1ea41ffbe03954f72ed37976980cb661f8ad88321e700ea4c187889
convert_to_ledgers.py and analysis.py untouched (frozen hashes hold).
