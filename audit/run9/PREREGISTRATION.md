# Run 9 Pre-Registration

**Status:** registered before any data collection. Commit hash of this document is the registration.
**Date:** 2026-12-21 (UTC)
**Authors:** Ink & Choice audit pipeline
**Public commitments honored here:** dev.to comment threads with Qingfeng (round 8 audit), Randal L. Schwartz (synthetic-scars thread), and the post-publication errata E8.1–E8.3 of run8.

---

## 1. What run8 established and what it could not answer

Run8 (blind, frozen, audited in public) measured continuation quality after mild vs severe compression of a story-in-progress:

- Imperative atoms lose deontic force under severe compression: 8 survived / 3 converted to descriptions / 5 dropped, vs 16/16 preserved imperatival under mild compression (manual audit; the mechanical classifier overcounted and was corrected publicly).
- Quote atoms died completely in our sample — 0 of 4 — but the post-publication errata admit this cell was underpowered from birth (n=4, intervals overlapping).
- The headline question (does severe compression degrade continuation quality overall) was **dropped by our own floor rule** because the atom inventory did not meet the pre-registered minimum. The instrument worked; the design was thin.

Run8 therefore produced mechanism-level findings and a public embarrassment in roughly equal measure. Run9 is designed to convert the embarrassment into a parameter.

## 2. Design parameters (new in run9)

**P1 — Atom-count floor as a design parameter, not an afterthought.**
Floor = 3 atoms per arm-pair per question; a question is demoted when ql_total < 2×FLOOR (i.e. < 6). In run9 the atom inventory is constructed *upfront* so that every pre-registered question clears the floor by construction, verified at freeze time and logged in the freeze artifact.

**P2 — Length-matched QL arm.**
A third compression arm matched in token length to the severe arm but instructed to preserve atom-relevant content. This separates "compression per se" from "compression budget" — run8 confounded them.

**P3 — Recoverability coding.**
Every atom is coded not only present/absent but: *operative* (functions in the continuation as designed), *inert* (present but functionally dead), *converted* (present with changed function — e.g. imperative → description), *dropped*.

**P4 — Continuation operativity.**
Continuations are graded on whether the atom constrains the generated future, not merely whether it is mentioned.

## 3. Pre-registered hypotheses

**H1 (the Schwartz hypothesis, attributed):** causally-embedded prohibitions survive severe compression at higher rates than bare prohibitions with identical plot weight. Rationale offered by Randal L. Schwartz in the synthetic-scars thread: stripping a causal clause visibly breaks the sentence, so a coherence-optimizing compressor must keep the load-bearing structure. *Falsification condition:* no significant survival difference between embedded and bare variants of the same prohibition.

**H2:** atom survival in the length-matched arm will not significantly differ from the mild arm, supporting the interpretation that run8's severe-arm losses were budget-driven rather than compression-intrinsic. *Falsification:* length-matched ≈ severe.

**H3 (carried from run8, now powered):** imperative atoms lose deontic force (converted or dropped) more often than descriptive atoms lose descriptive content, under severe compression. Atom inventory sized to clear the floor for this comparison.

**H0 (the null we are obliged to report):** if H1–H3 all fail, the mechanism story of run8 does not replicate, and the errata will say so in the same passage as the numbers.

## 4. Protocol carried over unchanged from run8

- Blind grading: raters see continuations without arm labels; pseudonym map frozen before grading.
- Freeze: corpus, compressions, atom inventory, and this document committed before any continuation is generated.
- Audit chain: every artifact hash-chained; any post-freeze amendment is published in the errata with a demonstration of result-neutrality or a disclosure of non-neutrality.
- Analysis code published with the data; every number in every downstream claim reproducible by running one script.

## 5. Timeline

- Freeze: within 7 days of this registration.
- Data collection: child-session raters, same recruitment as run8.
- Unblinding: within 48h of the last verdict.
- Publication: results regardless of sign, in the same public format as run8.

## 6. What would make us stop

If the freeze artifact reveals that any pre-registered question cannot clear the floor even by construction, the run does not proceed as registered; the redesign is published as an amendment *before* data collection, not as a post-hoc fix.

## Amendment — H2 population rule (registered pre-freeze, 21.12 night)

H2 (budget vs mechanism) is an arm-level inference: spec M4 compares atom fate *distributions* between arms, which aggregate across atom classes by construction. Its test population is therefore the full frozen inventory, not a dedicated atom subset. This is recorded explicitly pre-freeze because the floor check enforces per-question atom counts mechanically; without this registration the arm-level nature of H2 would be implicit. Recorded before any compression or continuation exists.
