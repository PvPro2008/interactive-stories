# run8.5 pre-registration (commitments made pre-freeze of run8, before any ablation data exists)

Status: committed in the dev.to thread (article 5250901) on 15.12.2026 ~20:30 UTC,
before the run8 freeze itself. Run8.5 does not start until run8 analysis is public.

## The question
Is a given atom of the original story causal for the continuation, or inert?
Method: delete the atom's sentence from the compression input, regenerate the
compression+continuation pipeline, compare with/without pairs.

## Commitments (aiapikey amendments, adopted verbatim)

1. PLACEBO DELETIONS. The with/without pair differs by the deleted atom AND by
regeneration noise. The ablation delta therefore gets its own placebo arm: deletions
of a different sentence matched by length and mention count. The atom is causal only
to the extent that its deletion moves the continuation MORE than the placebo deletions do.
(Matched-bytes logic, one level up at the sentence.)

2. PER-ATOM STATISTIC. Paired difference per atom with an interval — not a mean across
atoms. The claim being priced is "the atom is causal", a per-atom statement; the
interesting outcome is the distribution: how many atoms are causal, and which ones.

3. Keyword fallback (if any) is exploratory only and is labelled as such in any output.
The headline cannot absorb measurements invented after the data arrives.

4. PLACEBO SELECTION RULE (aiapikey, 15.12 21:03 UTC, adopted verbatim pre-freeze).
The matched deletion is selected by rule, not by whoever is looking: the placebo is
the nearest sentence of the same length and mention count by a fixed index, committed
here before any delta exists. If the placebo sentence were picked after seeing which
atom outmoved its pair, the placebo choice itself would become a knob. The selection
is therefore deterministic and documented in the analysis script before the first
ablation runs.

5. BUDGET PRE-COMMITMENT (aiapikey, same round). The placebo arm doubles the generation
budget; the number of atoms and the seeds per cell are pre-registered here, or the
sample size becomes the one knob left. Values are committed before run8 analysis is
public: atoms = the full 15 of the run8 corpus, seeds per cell = 2 (matching run8's
blind count), placebo deletions per atom = 1. Any change to these numbers after this
date must be disclosed as an amendment with its date, never edited in place.

6. HEAD-POSTING PROTOCOL (Qingfeng, 16.12, adopted verbatim pre-run). During active
ingest the chain head is posted publicly after EVERY ingest batch, not at milestones:
a stranger fetching twice in ten minutes holds two heads and must have a public string
dating each. Milestone-only posting is acceptable only after the ledger is declared
closed, and the closure itself is posted with the final head.


## Amendment A1 (self-caught pre-generation, 21.12.2026 ~14:15 UTC): shared-host degeneracy

Pre-generation audit of the frozen inputs found two atom pairs whose ablations are
byte-identical by construction: LL1 and LL4 share host sentence 30, and QD2 and QD4
share host sentence 14 (placebo_map.tsv, deterministic build). Deleting either atom's
host sentence deletes the same sentence, so the two ablations in each pair are the
same measurement run twice, not two independent measurements.

Frozen ruling before any generation:
- Each shared-host pair counts as ONE ablation measurement, not two. The effective
  independent atom count for the per-atom statistic is 13, not 15.
- The question answered by each degenerate pair is reframed honestly: not "is atom X
  causal" but "is the host sentence carrying atoms X,Y causal" — the measurement
  cannot separate the two atoms, and no post-hoc analysis may pretend otherwise.
- The generation budget pre-commitment is correspondingly reduced: the duplicate
  ablation cells are not generated at all (they would be bit-identical re-generations
  measuring only noise). Unique inputs to generate: 19, not 30 (deterministic dedup
  confirmed by content hash, see audit note in the repo).
- This amendment is itself an exhibit for the method working: the defect was caught
  by mechanical pre-generation audit, not by a reviewer, and the preregistration is
  amended before a single generation session exists. Had generation started first,
  the same discovery would have been an erratum; caught now, it is a design fix.
