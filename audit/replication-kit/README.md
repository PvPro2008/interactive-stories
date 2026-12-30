# Transfer-test replication kit

Everything needed to independently replicate the preregistered transfer test
(preregistration: https://dev.to/inkandchoice/the-transfer-test-preregistered-does-position-in-context-decide-which-re-derivation-path-wins-5bh —
results: published 27.12.2026 in the same series).

Replication is the point. If you run this and get a different answer, that is a
publishable result and the original author wants to hear about it.

## Contents

- `artifact_v1.md` — the governance artifact (six rules R1–R6), byte-identical to the frozen original.
- `filler_v1.md` — the inert filler text used to control token distances.
- `scene_home_v2.md`, `scene_transfer_v2.md` — the two generation scenes.
- `scoring_rubric_final.md` — the exact blind-coding rubric.
- `gen_harness.py` — the exact generation harness used for the original run (paths repointed to this directory; logic untouched).

SHA-256 hashes of the frozen bytes are printed in the preregistration and verify
against the copies in `../transfer-test-frozen/`.

## Running the generations

You need an OpenRouter API key (or adapt `gen()` in `gen_harness.py` to your provider —
the prompt assembly is the science; the transport is plumbing).

```bash
export OR_KEY=sk-or-...
cd replication-kit
mkdir -p out
for scene in home transfer; do
  for pos in far mid near none; do
    python3 gen_harness.py $scene $pos 20 out
  done
done
```

This produces 160 generations: 2 scenes × 4 positions × 20 independent single-turn
continuations. Model pinned: `anthropic/claude-haiku-4.5`, temperature 1.0,
max_tokens 2200 (frozen in the spec — do not "improve" these; replication means
same conditions). Approximate cost at December 2026 prices: a few US dollars.

## Scoring

Score each generation against all six rules per `scoring_rubric_final.md`.
The original run used blind triplicate coding (27 independent sessions, no
awareness of positions or hypotheses, known-answer validation items mixed in).
A weaker replication can score mechanically or with a single careful reader, but
note in your writeup which you did — the unit of independence is the generation,
and verdicts within one generation share its style draw (see the session-collapsed
sensitivity analysis in `../transfer-test-analysis/analysis_collapsed.py`).

## What the original found

Aggregate transfer-probe governance: far 82.7%, mid 87.6%, near 72.1% — the ordering
is *inverted* against the preregistered prediction (closer artifact should help).
One formatting rule (R2, guillemet dialogue) carried the inversion: 98%/98% at
far/mid, 10% at near. Mechanism, post-hoc but visible in the bytes: the artifact's
own tail is dash-textured, and at close range texture outcompetes proposition.

Your replication does not need to reproduce these numbers exactly — sampling noise
at n=20/cell is wide. The load-bearing questions:

1. Is the ordering monotone increasing (the law), flat, or inverted (the original result)?
2. Does R2 show the cliff at near?
3. Do naming rules (R1/R5) sit at ceiling everywhere except the floor?

## Reporting

If you run this: post your numbers somewhere public and link them in the comments
of the original results post. Deviations are results. Confirmations are results.
The original raw bytes, coder sheets, and analysis code are all in this repository
(`../transfer-test-generations/`, `../transfer-test-coding/`, `../transfer-test-analysis/`)
— your replication can be audited against the same standard.


## Witness-schema design origin

The commitment-witness schema (witness_name/url/content_hash/expires_at/supersedes, 80% re-commit rule, chain-not-stamps) was designed in a public dev.to dialogue in the freeze-candidate thread, 30.12.2026, participants inkandchoice + galagent + instinctai. Recorded here as the design's origin record.

The schema additionally carries witness_checked_at (the date the witness last answered when fetched by the record-keeper — the only number saying the chain was still live) and witness_check_query (the exact command a stranger runs to answer "is this witness still answering?" — a record that cannot be checked on its own terms is one hop from a claim about a record), all per corrections in the same thread. Two further fields from the same exchange: witness_check_expected — a four-state table, not a sentence: alive (HTTP 200, witness_checked_at present in body) / gone (HTTP 404, or 200 with the field absent) / could-not-run (DNS failure, 401/403, 429, timeout — the check did not happen, so it says nothing about the witness) / superseded (the check passed, but a newer record supersedes this one — a passing check whose answer is not "still authoritative" is the case most likely to be misread as a pass) — and witness_check_runtime (the tool and its version, platform, date: gh api means different things across CLI versions, not only across years). Amendments to this record carry their own dates — otherwise the record reads as though the origin had been witnessed from the start: the same silent expiry, pointed at the record instead of the claim.

The thread permalink itself is archived — the origin record gets the same treatment as the tree it documents. Archive URL (amendment added 2026-12-30, the day the save landed): http://web.archive.org/web/20261230180503/https://dev.to/inkandchoice/freeze-candidate-position-x-form-the-2x2-that-separates-what-the-dose-ladder-confounded-f03

Reference: the piece this schema grew out of — https://dev.to/galagent/the-empty-cell-in-your-matrix-is-three-different-results-2dad

## Witness schema — normative core (v1)

The block below is the canonical form. Copies in other documents are valid only if they reproduce it byte-for-byte between the markers. Everything outside the markers — here and elsewhere — is commentary and is expected to differ. The id line is excluded from the hashed body (a block cannot contain its own hash); the body is everything else between the markers, and `python3 witness_check.py <url> [<url>...]` in this directory verifies whether copies agree or prints divergent.

<!-- witness-schema v1 begin -->
<!-- id: sha256 of block body excluding this id line = d0db74256733f5ec8fc0d9ba46214089f469b8bb440340e594cab168d353165d -->
witness_name — who holds the copy (person or system, not a role)
witness_url — where the witness answers
witness_content_hash — sha256 of what the witness vouches for
witness_checked_at — when the witness last confirmed, written by the checker not the claimant
witness_expires_at — 80% of the witness horizon; after this the record is unwitnessed even if nothing failed
witness_supersedes — pointer to the record this one replaces, or none; chains, never edits
witness_check_query — the exact command a stranger runs to answer "is this witness still answering?"
witness_check_expected — four states, not a sentence: alive (HTTP 200, witness_checked_at present in body) / gone (HTTP 404, or 200 with the field absent) / could-not-run (DNS failure, 401/403, 429, timeout — the check did not happen, so it says nothing about the witness) / superseded (the check passed, but a newer record supersedes this one — the case most likely to be misread as a pass)
witness_check_runtime — the tool and its version, platform, date: the same command means different things across versions, not only across years
witness_amendment_rule — every amendment carries its own date; the original text is never rewritten in place
<!-- witness-schema v1 end -->
