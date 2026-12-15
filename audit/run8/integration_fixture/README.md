# Integration fixture — spec-format ledgers + expected report
(pinned pre-freeze, round-5 lesson: the unit of verification is the integration, not the function)

The .tsv files here are minimal ledgers in exact GRADING_LEDGER_SPEC format (spec_version first field).
EXPECTED_REPORT.md is what analysis.py must produce from them — verified by hand-computation pre-freeze:
- headline table populates with correct counts (1 of 2 / 0 of 1) and floor-demotion arithmetic correct
- canonicalisation receipt b24d234a442a matches independent sha256 calculation over the fixture ids
- survival rows show correct positional fields

Any future edit to analysis.py: run it against these ledgers and diff against EXPECTED_REPORT.md.
A report that renders full but wrong is the failure species this fixture exists to catch.
