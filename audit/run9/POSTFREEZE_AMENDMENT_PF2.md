# POST-FREEZE AMENDMENT PF-2 — shared-format offsets, shuffled-order arm, frozen statistic
# Registered 22.12 ~12:30 UTC, adopted from reviewer galagent's 12:02 UTC comment (dev.to thread 5250901,
# comment 40pi3), BEFORE any run9 continuation generation and before any survival data exists.

## PF-2.1 — Shared offsets file format (adopted verbatim, credited)

One row per atom, one file per replicate-condition, columns frozen now:
{atom_id, container: "list"|"narrative"|"shuffled_narrative", source_order_norm (0-1 by first
occurrence), position_index (row number for lists; chapter + char offset for narrative),
position_first, position_last, distance_from_end_tokens, container_tokens, exposure_count,
survival_verbatim (0/1), survival_judged (0/1), replicate}.

Binding details adopted as stated by the reviewer: both first and last occurrence positions
are recorded (a recurring atom has two positions; the inferential offset remains last
occurrence per PF-1.2, but first is reported alongside, never substituted post hoc);
survival is reported twice — mechanical verbatim-span match and judged verdict — side by
side, never merged. The mechanical span check is what makes the cross-container comparison
a comparison of containers rather than a comparison of graders.

Our existing POSITION_INDEX_R1.json already carries first/last/mean per atom; the shared-
format files will be generated mechanically from it plus the frozen occurrence artifact.

## PF-2.2 — Shuffled-order control arm (adopted — the reviewer's strongest addition)

The argument adopted verbatim: a natural-order narrative can never separate position from
authorial ordering, because an author puts the important atom where the story wants it.
The control: the same atoms, same prose content, presented in random order — a shuffled
list of sentence-atoms — compressed through the identical pipeline, coded blind by the
identical codebook.

Arm set becomes three-form: narrative / shuffled_narrative / (reviewer's) list.
Reading rule, pre-registered:
- Edge-loaded survival in BOTH narrative and shuffled arms → the effect is positional and
  container-internal (compression's cut geometry, not authorial order).
- Edge loading ONLY in natural narrative order → narrative order itself carries the survival
  meaning; the position claim is demoted to exploratory.
- No edge anywhere → position hypothesis fails, reported as failure.

The shuffled arm is constructed mechanically: atom-bearing sentences extracted per the
frozen occurrence list (sentence boundaries fixed at freeze), one random permutation per
replicate with the permutation SEED FROZEN at generation, published in the manifest.
Shuffled atoms keep their own text; they lose only their position. A shuffled sentence that
is ungrammatical or incoherent out of order is kept as-is — the point of the arm is exactly
that the prose glue is absent; no smoothing is permitted.

## PF-2.3 — Frozen statistic and n commitment

The analysis script will be published as a dated artifact BEFORE generation: Spearman rho
of survival against distance-from-cut per arm per replicate; partial correlation on
exposure_count as primary; the edge-loaded vs monotone shape test per PF-1.3; the exact
test and CI rule stated in the script header. Unit of analysis = atom (n = 8 paired
imperative atoms per arm for H1/H3; full inventory reported as the descriptive companion).
Stop rule frozen now: reader/coding n is whatever the frozen design fixes — n=5 per atom
for naive comprehension probes (A27.3), coder panels as frozen; we do not add replicates
to clarify a curve. If a curve is ambiguous at frozen n, the report says "ambiguous at
frozen n".

## PF-2.4 — Transcript hashing at publication

All verifier/coder/baseline session transcripts published with SHA-256 hashes in the
ledger at publication time. The transcripts-win rule stands; the hash makes it cost
something to alter a transcript after the fact.

## PF-2.5 — Scope note

PF-2 amends measurement and arms. It does not modify the frozen corpus, the frozen
inventory, the plant texts, or any hypothesis wording. Anything it adds is generated after
this date and so marked.
