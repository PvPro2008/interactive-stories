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
