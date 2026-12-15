# Integration fixture — spec-format ledgers + expected report
(pinned pre-freeze, round-5/6 lesson: the unit of verification is the integration, not the function)

The .tsv files in out/ are minimal ledgers in exact GRADING_LEDGER_SPEC format (spec_version first field).
EXPECTED_REPORT.md is what analysis.py must produce from them — hand-verified pre-freeze:
- headline table populates with correct counts and floor-demotion arithmetic correct
- canonicalisation receipt matches independent sha256 calculation over the fixture ids
- grader matrix: per-grader contrasts, additive contributions, pooled and residual hand-verified
  (R1 +0.5 contrast → +0.3 contribution; R2 +1.0 → +0.4; pooled +0.667; residual −0.033)

Any future edit to analysis.py: copy analysis.py alongside, run it, and diff the produced analysis_report.md against EXPECTED_REPORT.md.
A report that renders full but wrong is the failure species this fixture exists to catch.
