# Run 9 — coding stage freeze (22.12.2026, before any grading session exists)

Frozen artifacts (same directory):
- `coding_freeze.json` — packet assignment, seed 20261222, blind ids PKTnn-Un; graders see only blind ids. Mapping hash inside.
- `grader_prompt_R.txt` / `grader_prompt_A.txt` — verbatim grader instructions. R (recall) and A (adherence) coded by DISJOINT session pools (halo separation): no session ever sees both questions, and adherence coders never see recall verdicts.
- `probe_items.json` — rule wording, scenario, naive route per item, as given to graders.

Protocol:
- 2 independent raters per packet per type (4 session passes total: R1/A1 then R2/A2), lite mode.
- Adjudication: disagreements resolved by a third blind session shown both raters' evidence quotes without their verdicts' provenance.
- Zero-arm units are the `_clean` regenerations (post-erratum 4101m); originals ledgered as defect data.
- Mechanical verbatim-span detection runs separately and is reported side-by-side with judged recall, never merged (galagent 40pi3).
- Raters never see: arm labels, the word "compression", other units' codes, or the atom inventory beyond the single rule in their packet.
