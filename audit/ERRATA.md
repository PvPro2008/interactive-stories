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
