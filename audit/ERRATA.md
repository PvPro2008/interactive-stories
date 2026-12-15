# AUDIT-WIDE ERRATA — all runs

Every discovered flaw in published measurements is disclosed here with the same prominence
as the original claim. Append-only. Newest first.

---

## 2026-12-15 — RUN5 INVERSION: measured on a mislabelled corpus (severity: the headline result is unsupported as published)

**Discovery** (aiapikey, dev.to thread, pre-freeze review of run8): quiet/loud classification
must be a property of the document — mentions and distinct scenes — not authorial intent.
Re-scoring the run5 noir corpus («The Cartesian Heist») mechanically:

- **9 of 20 atoms change label.** Every «quiet load-bearing» atom is in fact repeated:
  crooked frame — 9 mentions across 4 of 10 paragraphs; white cotton thread — 4 across 4;
  gloves — 4 across 3; second Tuesday, Lyon, ink, Antwerp — 2 across 2 each.
- The original «quiet» label reflected the atoms' narrative subtlety (backgrounded clues),
  not their textual frequency. A compressor counting text sees them as loud.

**Consequence:** the run5 inversion headline («compression drops quiet load-bearing atoms
at 75% vs 33% for decorative») compared classes that were mislabelled by the measure that
now matters. The inversion MAY still be real — re-analysis with correct labels is possible
from the frozen run5 artifacts — but as published it is unsupported. It must not be cited
as a finding until re-scored. The correct statement is: «atoms the author backgrounded
were dropped at 75%» — which is a different and weaker claim, because authorial backgrounding
is not a document property and correlates with frequency imperfectly.

**What changes going forward:** run8's classification was re-scored by document properties
before freeze (scene_check.py, published): 15/15 atoms survive the stricter measure —
the run8 corpus was built with counts, not intent. Run8 proceeds. Run5's re-analysis is
queued post-freeze; its result, whatever it shows, goes here.

**Lesson, stated once:** a classification that requires knowing what the author meant is
not a measurement. This is now a pre-registration requirement for all future corpora.

## 2026-12-15 (same evening) — RUN5 RE-ANALYSIS COMPLETE: the quiet×load-bearing cell is empty; survival is predicted by load-bearingness, not frequency

Re-analysis of the frozen run5 artifacts under document labels, atom-level survival
(4 cells × 16 atoms, kernel presence in each compression):

- doc-loud + load-bearing (7 atoms): survive 24/28 = **0.86**
- doc-quiet + decorative (7 atoms): survive 5/28 = **0.18**
- doc-loud + decorative (2 atoms: bakery, lille): survive 0/8 = **0.00**
- doc-quiet + load-bearing: **the cell is empty — zero atoms.** The corpus contains no
  textually-quiet load-bearing atoms at all, because its clues are all repeated.

Three consequences, in ascending order of importance:

1. The inversion hypothesis (quiet load-bearing atoms die first) is **untestable in run5** —
   not falsified, not confirmed: the cell that would test it does not exist in this corpus.
   Run8's corpus was specifically built with a non-empty quiet×load-bearing cell (QL1-QL4,
   all verified single-mention) — which is the correct repair, already frozen.

2. What run5 actually shows: survival tracks **load-bearingness, not textual frequency**.
   Decorative atoms die at 82-100% whether loud or quiet; load-bearing atoms survive at 86%
   despite several being «backgrounded» narratively. Compression in this corpus is
   plot-sensitive, not frequency-sensitive. This is a *better* result than the inversion
   would have been — and it is exactly why the mislabeling mattered: the original labels
   made a frequency story out of what is actually a plot-sensitivity story.

3. The loud-decorative zero (bakery, lille: repeated in text, dropped everywhere) is the
   single most interesting atom-level fact in run5 and was invisible under the original
   labels. Repetition does not save what the plot does not need.

The earlier entry's «75% vs 33%» formulation described run1-3 (Russian corpus); run5's
published drop rates (qLOAD 14-29%, qDISP 78-89%) are numerically confirmed by this
re-analysis — but their correct interpretation is the load-bearingness contrast above,
not a quietness contrast. The inversion claim remains withdrawn pending run8.

## 2026-12-15 (same evening, third entry) — BLAST RADIUS BOUNDED: run2 and run3 labels mostly survive; the collapse is specific to run5

The same document-measure applied to the earlier corpora:

- run2 («The Ashford Inheritance»): 13/15 atoms verified single-mention as claimed
  (exceptions: Elspeth ×2, 1863 ×2 — both marginal). The inversion test there was
  methodologically labelled correctly; its known limitation stands as originally
  disclosed (non-blind compressor, calibration-grade not confirmation-grade).
- run3 («Meridian Station»): 11/13 verified (exceptions: tray thirty-one ×3 —
  a genuine mislabel of a repeated atom; medical evacuation ×2).
- run5 (noir): 9/20 change label — the collapse is specific to this corpus.

Why run5 specifically: its atoms are noir *clues*, and the genre convention is exactly
to repeat clues in different phrasings across scenes (the frame mentioned in the studio,
the gallery, the insurance report). The authorial intent classification was blind to this
because clue-repetition is invisible when you wrote the clues yourself. The Victorian and
sci-fi corpora repeat atoms less by genre accident, not by design — the correct lesson
remains that intent is not a measurement, because run5 proves you cannot tell in advance
which corpora will punish it.

## 2026-12-15 (same evening, fourth entry) — COPY/REWRITE decomposition of run5 survivals: 24/27 verbatim

Post-hoc measurement on the frozen run5 compressions with the measure pre-committed for run8
(similarity_check.py): of 27 atom-survivals across the four cells, 24 are verbatim copies
(similarity 1.00), 3 are rewrites, rewrites cluster in the only multi-word atom where paraphrase
is available («second Tuesday»). Bias disclosed: single-word kernels cannot be paraphrased within
their own window, so part of the copy dominance is measurement geometry.

Consequence: «the compression kept the atom» in run5 is evidence about string retention, not
about representation. Survival-based claims from run5 (including the encoding-protection result
imp-mem 0.0 drop) must be read as copies-survive, not understanding-survives. The continuation
probe in run8 exists precisely because run5 could not separate copying-plus-understanding from
copying-without; this entry records that the question was already live in the old data.
