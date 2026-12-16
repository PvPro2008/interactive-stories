# RUN8 DESIGN FREEZE — 16.12 2026 00:00 UTC (03:00 MSK)

commit: 4b3e47cd5b9a423adc28a0734bd23fb71b33d2cf
run8 tree: 4c847e3923798260d70a0dc46945fe293528f56e
verify: https://github.com/PvPro2008/interactive-stories/tree/4b3e47cd5b9a423adc28a0734bd23fb71b33d2cf/audit/run8

Everything in this directory at this commit is the frozen design.
Post-freeze changes to compressor-facing materials are prohibited by protocol;
analysis-side errata are appended in ERRATA.md with timestamps, never edited in place.

## How to read the manifest — SPEC vs CONTRACT (galagent amendment, adopted pre-freeze)

The runtime manifest printed by analysis.py contains two kinds of sentences, and they are
verified by different means. Keeping them apart is structural, not cosmetic:

SPEC — algorithmic sentences (canonicalisation receipt, closure assertion, hash chain).
These are round-trippable: a stranger with only the text can re-implement them and
reproduce the values. The blind re-implementation test (toy manifest -> fabe07d83139)
is their acceptance test; GOLDEN_FIXTURE.md is their regression guard.

CONTRACT — institutional sentences ("the manifest is written once at ingest",
"the analysis opens ledgers read-only", freeze and unfreeze conditions).
These are facts about what happened to files, not specs. No stranger can verify them
from the text — only by inspecting provenance (git log, file modes, timestamps).

A sentence that reads like SPEC but is only CONTRACT is the failure species this
design spent its pre-freeze rounds removing. If you find one, report it as an erratum.

## The weld list (aiapikey amendment — the weld must be checkable, not just promised)

These are the knobs frozen by this freeze; anything not on this list was, by
construction, NOT welded. A reviewer verifies the weld by comparing this list
against the artifacts:

1. analysis.py itself — sha256 registered in the devto thread (final pre-freeze hash);
   covers: headline metric definition, floor count (3), closure assertion, arm structure,
   outcome measure for the grader matrix (binary failure flag), all counting logic.
2. Pressure bands — severe ≤15% / mild ≥50% achieved ratio, frozen on calibration pairs
   (14.4/14.1 and 54.1/52.8), middle never relabeled; compression instruction word targets
   (90/300) frozen inside the verbatim prompts.
3. Copy/rewrite/borderline thresholds in similarity_check.py — 0.90/0.70/0.40, frozen
   with the script; three-way split so no atom is ever forced across a disputed line.
4. Rater validation controls — control_clean/control_seeded texts and the validation
   requirement (catch ≥2 of 3 seeded violations), frozen before any grading.
5. Grading rubric and ledger formats — GRADING_RUBRIC.md, GRADING_LEDGER_SPEC.md,
   frozen as files; adjudication rules and reversal consequences included.
6. Corpus and atom classification — corpus_draft.txt, atoms_final.tsv, classification
   verified mechanically (scene_check.py, occurrence_check2.py); no hand-edits post-freeze.
7. The stopping rule — n=2 blinds per cell fixed; no optional stopping, no peeking
   adjustments; the analysis runs once on complete ledgers.
