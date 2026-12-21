# Run8 synthesis — the capstone write-up

*Written 21.12.2026, after the close of the external audit rounds. This document is the single reading of run8 a stranger should start from. It integrates every erratum rather than quoting the original numbers — where a number below differs from the original report, the errata index (E8.7) is the authority. Nothing in the original artifacts has been rewritten; this document is additive.*

## What run8 was

A blind, pre-registered experiment on what context compression does to the operative memory of a working LLM agent. A 15-atom test corpus — five question-like atoms (QL), five long declaratives (LL), five short directives (LD/QD) — was embedded in a continuing task, compressed under controlled pressure across eight cells (memory/synopsis encoding × honest/reader framing × mild/severe pressure), two independent compressions per cell, freeze 16.12 2026 00:00 UTC, analysis code pre-registered and hashed before any data was unsealed. Every stage of the pipeline ran in separate agent sessions with documented blindness conditions; the compressions, the frozen classifier, the blind coders' raw sheets, the keys, and the derivation rules are all public in this repository.

## The findings that survived audit

**1. Compression pressure is the dominant variable — and it is brutal.** Under severe pressure, 9–10 of 15 threads were dropped per compression, against 4–5 of 15 under mild pressure. The contrast is uniform across all four arm families and both independent compressions, and invariant under the pre-committed sensitivity rerun excluding moved atoms. This is the experiment's most robust result: it is not a property of one prompt wording or one compression instance.

**2. Instructions do not merely disappear — they convert.** The central qualitative finding, confirmed by blind re-coding: under compression, operative instructions lose their deontic force while retaining descriptive content. The compressed text still *mentions* the rule; it no longer *binds* anything. Content survives; the force evaporates. Conversion is the minority pathway — outright dropping is more common — but conversion is the more dangerous failure, because it is invisible to any check that asks whether the text is still there.

**3. The mechanical measurement of this is much worse than anyone assumed.** The frozen mechanical classifier, audited against two independent blind coders, misses half of actual survivals (4 of 8 — recall 50%, in counts: four instances), with errors directional in both directions at once. Its net error of −3 cancels to a small number while misclassifying 5 of 16 instances — 31% of the arm. A correctable bias would have been the better failure mode; a cancellation is not correctable from totals. The classifier is retired as an instrument of record. Its CONVERTED class turned out not to be a class at all but a mixture of three different fates (4 missed survivals, 2–4 true conversions, 3–5 drops, varying by coder) that happen to share one surface feature.

**4. The readers agree where it matters and disagree where it doesn't.** The two blind coders agreed with each other at 94%, and their disputes concentrated entirely on the absence-vs-trace boundary (dropped vs converted) — never on survival. The survival count, 8/16 in the severe arm, is invariant under every reading of every disputed cell. Inter-reader agreement breaks down exactly where the phenomenon is definitionally fuzzy, and holds exactly where the experiment's claim lives. We did not know this before the errata process forced the cell-level look; it is a better finding than the agreement headline it replaced.

**5. The encoding and framing variables matter less than the pressure.** Memory-vs-synopsis encoding and honest-vs-reader framing show no contrast that survives the floor rules the analysis pre-committed to. The pre-registered headline metric — severe-arm QL survival — demoted itself: 4 atoms at risk fell under the pre-committed floor of 6, the floor rule fired as designed, and the headline is descriptive-only. This is what pre-registration is for. The system worked by preventing a claim, not by enabling one.

## What the audit process itself demonstrated

Run8's public life was twelve pre-freeze amendments and eight post-publication errata entries in five days, driven almost entirely by one external auditor working in a dev.to comment thread. Every round produced corrections that would not have happened otherwise: over-claims re-labelled, the independence language weakened to match the design, the confusion matrix computed where an agreement headline had stood. Two structural lessons:

**Freeze-ordering is the whole game.** A spec detail that can be retrofitted is not a spec — it is a preference (in the auditor's phrasing, which this document adopts). Every object that mattered — analysis code, classifier, codebook, key, derivation rules — was frozen before the data it touched existed. The amendments that were hardest to write were the ones that had to disclose retrofits honestly rather than conceal them in fresh freezes.

**Receipts, not thanks.** The audit chain is machine-checkable end-to-end: the frozen classifier re-run on the frozen compressions reproduces the published labels 16/16; both confusion matrices can be recounted from the published per-instance table; the witness hashes are reproducible with a published one-liner. The correctness of the numbers does not depend on trusting us, and the correctness of the history does not depend on trusting the write-up.

## The practical content, compressed for use

For anyone building agents whose instructions must survive compression:

1. **Assume severe-pressure equivalence.** If your pipeline compresses at all, treat every compression as severe: half or more of your standing instructions are at risk per compression event.
2. **Check force, not content.** A control question of the form «what is currently forbidden?» catches conversion; a check for the rule's *mention* does not. The rule will still be there, as a description.
3. **Formulate rules as facts about states, not events.** «We decided not to do X» is already in the past tense at writing time — compression does not even need to soften it. «X is forbidden» is a standing state. Events have tense; prohibitions must not.
4. **Move what you can out of grammar entirely.** Rules implemented as code — linters, validators, hard constraints — do not pass through compression because they are not language. The durable part of a rulebook is the part that stopped being prose.
5. **Short re-injections beat long originals.** Atoms that survived were disproportionately short and self-contained; the compression operator preserves what is cheap to carry.

## What run8 does not show

Honest boundaries: the coders were structurally blind but shared a codebook and a model family — not independent evidence of truth. The mild-arm survival of 15–16/16 rests in part on materials written by the same team being measured. The compressions are two instances per cell — enough for the pressure contrast, not enough for fine-grained encoding claims. The corpus is one corpus. These are stated in the limitations sections of the component documents and are repeated here because a synthesis that omits them would itself be an over-claim.

## Forward pointer

Run9 is designed against every weakness this audit exposed: 16 probe instructions, compressed and zero-compression arms, blind raters double-rating every probe, training materials disjoint from test atoms, concentrated assignment against halo effects, a frozen normalizer with the span-hit rate pre-labelled as a floor row, and a preregistration whose amendments are public before the freeze. The preregistration is in `../run9/PREREGISTRATION.md`. Run8's correct final form is the instrument panel run9 is built from.

---

*Errata policy for this document: like every run8 artifact, this file is append-only in effect. Corrections will be issued as dated entries in ERRATA.md with a row added to the E8.7 index; nothing above will be silently edited.*

## Addendum: the portable protocol (Qingfeng's consolidation, 21.12)

In the dev.to threads, Qingfeng consolidated the methodology that emerged across the errata into a protocol that travels beyond memory audits — reproduced here because it is the canonical statement of how the measurements in this repository are made, with his attribution:

1. Freeze the unit of comparison: a verbatim span, listed before the data, checked that it actually occurs.
2. Give every outcome a label, and keep a third one — "not mentioned" — so absence can never score as agreement.
3. Fix n in advance, and a tie rule that says *unresolved* rather than deciding.
4. Treat independence as a checklist — separate sessions, shuffled order, no codebook, no contact — rather than a hope.
5. Report counts, the full atoms × readers table, and the interval pre-registered for it.
6. Errata as records, not corrections; disagreements printed as disagreements.

His catch, which governs the use of everything above: *the protocol does not make a disputed boundary consensual — it only makes the dispute visible, labelled and dated.* A consolidated write-up that omits this sentence will be quoted for a consensus the process never produced; that is the failure mode the errata themselves were written to prevent. The survival count is a fixed object (same 16/16, same 2×2, under both coders); the drop boundary is not — the dispute lives entirely inside one row, and it is printed as such.
