# run8 unsealing runbook — 19.12, execute in order, no deviations

## Preconditions (verify first)
1. All 16 compressions + 16 continuations + verdicts_batch{1,2,3}.json present in ~/marketing/audit_exp/run8/
2. ingest_hashes.log hash-chain verified: `bash verify_chain.sh ingest_hashes.log`
3. convert_to_ledgers.py == blog-repo committed version: `diff ~/marketing/audit_exp/run8/convert_to_ledgers.py ~/blog-repo/audit/run8/convert_to_ledgers.py`
4. analysis.py sha256 == b5e492aadefceebd60764c8b5dd2f674cef1b7ce6e99c2407574bc85f2883bed (registered amendment 18, supersedes dead0293 / 62c551c7 / 45571c90). If it does not match: STOP — post to thread, do not improvise.

## Sequence
1. `cd ~/marketing/audit_exp/run8 && python3 convert_to_ledgers.py` — regenerates out/*.tsv
2. Verify row counts only: grading=(32 minus printed exclusions: unparsed + dup-conflicts — the converter prints exact counts), atom_survival=240, compressions_meta=16. If arithmetic does not add up: STOP, disclose in thread.
3. Copy inputs + run analysis in blog-repo dir (public artifact location):
   - `mkdir -p ~/blog-repo/audit/run8/out && cp out/*.tsv ~/blog-repo/audit/run8/out/`
   - `cd ~/blog-repo/audit/run8 && python3 analysis.py` → analysis_report.md
4. `python3 amendment1_analysis.py` → amendment1_report.md (imperative-fate per AMENDMENT_1)
5. `python3 imperative_fate.py` controls MUST pass before publishing (frozen controls in docstring).
6. Publish artifacts: commit compressions/, continuations/, out/*.tsv, analysis_report.md, amendment1_report.md, verdicts json → push. Update index.html status to ANALYZED.
7. Post to devto thread 5250901 (galagent article): the report headline numbers + artifact links + canonicalisation receipt. Same day, no editorial delay.
8. Capstone article from devto_capstone_skeleton.md: [DATA] sections filled from report. Publish when written — target same evening.
9. MEDIAR promise: send results link to anastasia_sur@mediar.pro (exclusivity offer was made — honor it: send BEFORE devto article if same-day).

## Forbidden during unsealing
- Editing analysis.py or convert_to_ledgers.py after step 1 runs. Any defect found → disclose in errata, publish as-is with defect noted.
- Selective publishing of cells. Everything goes up, favorable or not.
- Reading verdicts/compressions manually before step 3 completes. The one-shot property: first human eyes on content = after the report exists.
