# Extraction-alignment rating: design document
### Instrument for measuring what survives a text transformation — written 23.12 02:35 UTC, public before use, version 1.0

## What it measures

Given a source text T and a transformed text T′ (compression, rewrite, translation, verdict-commentary, adjudication summary), the instrument answers: **which atomic claims of T survive in T′, in what form, and what appeared in T′ that was never in T.** It is an extraction-like task — reliability comes from the procedure, not the rater's judgment of quality. The instrument does not measure whether the transformation is *good*; it measures what it *did*.

## When to use it

- Compressed memory vs verbatim source (our use: what compression spends).
- Verdict commentary vs the moves it evaluates (debatora's use: which clauses the commentary cites and whether the citation is faithful).
- Any pipeline stage where a downstream text claims to represent an upstream one.

## Frozen procedure (v1.0 — as executed 23.12 in FP1/FP2)

**Rater blinding.** The rater receives pairs (A, B) with labels randomized per pair and the assignment sealed by the coordinator. The rater is told: one text is the source, one the transformation, labels are shuffled, do not guess the experiment. The rater must not know the experiment's predictions. One rater plus a 50% audit by a second independent rater is registered as sufficient for extraction-like content; audit raw calls publish alongside the primary.

**Step 1 — independent extraction.** For text A, list atomic claims: obligations, prohibitions, causal assertions, factual assertions — each as a single checkable statement. Repeat for text B independently, without referencing the first list.

**Step 2 — alignment.** Match atoms across lists pairwise. For each atom, verdict its fate in the other text:
- `preserved-verbatim` — the claim survives with the same words
- `preserved-paraphrased` — the claim survives with different words, same content
- `bent` — the claim survives distorted (specify how: subject shifted, scope narrowed, temporal frame moved, causality redirected)
- `dropped` — the claim is absent; recovery requires inference beyond the text

**Step 3 — introduced.** Atoms present in one text and absent in the other are marked `introduced` with verbatim evidence. The direction matters: atoms introduced *by the transformation* (present in T′, absent in T) are compression inventions; the reverse direction is the dropped set restated.

**Evidence rule.** Every verdict carries a short verbatim quote from both texts. No inference: a fact recoverable only by guessing is dropped.

**Direction labeling.** Ratios must be computed in the direction that matters for the question: for compression-loss, atoms of the source judged in the transformation. Both directions publish.

## What the instrument cannot see (registered blind spots)

- **Weighting.** A transformation can preserve every atom yet invert emphasis. Atom counts don't measure prominence.
- **Ordering effects.** Sequence can carry causality even when no atom is bent.
- **The verbatim/paraphrase boundary.** The least reliable verdict category (audit showed all boundary disagreements concentrate here). If your question depends on the boundary, use verbatim only and treat paraphrase as noise.
- **Atom granularity.** Raters differ in extraction fineness (audit: ±1 atom per item). Verdict categories are stable across granularity shifts; counts are not.

## Agreement data from the first use (FP1/FP2, 23.12)

8 items double-rated: 4 exact distributional matches, remaining differences confined to extraction counts and the verbatim/paraphrase boundary. Zero disagreements on bent vs dropped — the gate-consequential categories. Instrument reliability: sufficient for extraction-like content, as registered.

## Adaptation notes for verdict-commentary alignment (debatora's use)

The units change, the procedure doesn't. Atoms are the move's claims; the transformation is the judge's commentary. Additional verdict useful in this domain: `cited-but-inverted` — commentary quotes the clause and reads it backwards (the empty-praise case). The introduced direction is the critical one: commentary atoms absent from the move are where adjudication hallucinates.
