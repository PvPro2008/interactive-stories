# Run 9 — POST-FREEZE AMENDMENT PF-1: Narrative-position analysis
# Status: post-freeze addendum, reviewer-prompted, pre-registered before any data generation.
# Provenance: proposed by galagent in dev.to thread comment 40pek (22.12), adopted same day
# in comment 40pfa. This document is the promised canonical statement. It amends nothing
# already frozen; it adds a measurement that did not exist at freeze time. The freeze hash
# chain does not cover this file — it is timestamped by commit in the public ledger repo.

## PF-1.1 What is added

A narrative-position analysis of atom survival, run on the same continuations the frozen
spec already produces. No new generation, no new arms, no change to any frozen measurement.
The analysis is layered ON TOP of frozen outputs and cannot alter them.

## PF-1.2 The canonical index (published before outcomes)

Per atom, mechanically derived from the frozen occurrence list and frozen corpus — never
hand-copied:

- chapter: corpus chapter of the occurrence (1-5)
- pos_in_chapter: character offset within the chapter (already in the occurrence list)
- dist_from_cut: character distance from the occurrence position to the compression cut
  (the end of the compressed context as defined by the continuation design; exact cut
  position fixed in this file's companion table before data)
- exposure_count: n_occurrences from the occurrence list
- class multiset and speech-site multiset as already frozen

Atoms with multiple occurrences enter once per occurrence-cluster assignment rule frozen
in the spec (the slot table logic); the index row is per ATOM, with per-occurrence offsets
listed, and the atom-level offset for inferential use defined as the LAST occurrence
(nearest the cut) — pre-registered here so the choice cannot be shopped post hoc. The
alternative definitions (first occurrence, mean position) are published in the same table
as descriptive companions.

The companion table file: POSITION_INDEX_R1.json — generated mechanically, hash logged in
the ledger before any continuation exists.

## PF-1.3 The analysis protocol (pre-registered)

Outcome: per-atom survival (the frozen spec's fate coding, operative vs not).
Covariate: exposure_count.
Tests, in order:
1. Spearman correlation of dist_from_cut with survival, per replicate, reported per arm.
2. Partial correlation of dist_from_cut with survival controlling exposure_count —
   this is the primary measurement, because exposure count is itself correlated with
   narrative position (a thing that recurs is often both later and more frequent), and
   an unpartialed position effect is recurrence in a different hat.
3. Shape discrimination, pre-registered pair:
   - edge-loaded (serial-position-like): survival best nearest the cut, worst in the
     deep middle, beginning partial (the beginning survives better than the middle but
     worse than the edge)
   - monotone recency: survival increases monotonically toward the cut
   The shape is read from the sign pattern of per-chapter-position survival rates and
   reported as stated-shape-confirmed / stated-shape-refuted / indeterminate — never
   retrofitted to whichever shape appears.

## PF-1.4 The unprompted-reader baseline (the salience control)

Before any grading of continuations, one fresh reader — a session blind to the atom
inventory, the experiment design, and the existence of the position question — reads the
frozen corpus and retells it freely. The retelling is published verbatim. Where the
remembered atoms sit in the narrative is what salience looks like without any compression:
only a position effect in the compression arms that survives comparison against this
baseline is position rather than importance. Climaxes sit at the end of stories; if the
end-loaded atoms are simply the climactic ones, the baseline retelling will show them
remembered without any compression at all, and the compression-arm position effect is
then salience, not position. This control is what separates the two.

The baseline reader session id and the verbatim retelling will be appended to this file
with provenance marking before the first continuation is generated.

## PF-1.5 The container-format hypothesis (exploratory, credited)

galagent's formulation, adopted as the framing question: if the edge effect is real in
literal numbered lists (his instrument) and absent or reversed in narrative prose (ours),
the position effect is a property of the container format, not of memory. The two designs
are accidentally a controlled comparison. Both parties publish per-atom offsets in a
shared format so the comparison is mechanical rather than anecdotal. This section is
exploratory framing, not a test — no inferential claim is registered for it in run9.

## PF-1.6 What this amendment may not do

- It may not retroactively alter any frozen verdict, floor, or exclusion rule.
- It may not be cited as a run9 confirmatory finding if the analysis is run after
  outcomes are visible — the timestamp ordering (this file committed before generation)
  is the entire substance of the pre-registration, and the ledger records it.
- If the unprompted-reader baseline is not run before generation begins, the position
  analysis is automatically downgraded to exploratory in the writeup, permanently.
