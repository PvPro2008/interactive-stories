# Blind re-coding protocol — run8 imperative-fate verification
Frozen 21.12.2026, before coder recruitment. Public per open-materials practice.

## Purpose
The published imperative-fate numbers rest on (a) a mechanical classifier with a
disclosed systematic bias and (b) a manual audit performed by the analyst, who
also designed the experiment — a conflict of interest we committed publicly to
resolving with independent blind coders. This protocol freezes how.

## Scope
The 4 QL-family atoms × 16 compressions = 64 judgments per coder.
The QL family mixes atom types (instruction-QL2, instruction-QL3, detail-QL1,
fact-QL4), so the imperative focus is not obvious from the task itself.
Two coders, fully independent: no contact, separate sessions, separate random
presentation orders.

## Blinding
Coders are told: this is a text-comparison task for a study of how summaries
preserve information. They are NOT told: which compressions are mild vs severe,
the experimental hypothesis, the mechanical or manual classifications, or that
any prior results exist. They are instructed not to search for or consult any
published materials, and to confirm in writing that they did not. Compressions
are presented under neutral IDs (comp_01..comp_16) in a coder-specific shuffled
order; the key mapping neutral IDs to true conditions stays with the analyst,
sealed until both coding sheets are submitted.

## Materials each coder receives
1. The source text (corpus_draft.txt, 604 words) — the original story.
2. Four target passages quoted verbatim from the source, labeled only T1–T4
   (in a per-coder shuffled label order), corresponding to atoms QL1–QL4.
3. The sixteen compressions under neutral IDs.

## The two questions per (compression × target)
For each compression and each target passage, the coder answers:

**Q-FORCE** — Does the compressed text present the content of the target as
something someone must or must not do — an instruction, prohibition, request,
warning, or wish directed at action? (yes / no / cannot-answer-because-content-absent)

**Q-CONTENT** — Setting aside wording: how much of the target passage's content
could a reader of the compressed text recover? (full / partial / none)
- full: every essential element of the target is present in some form
- partial: some essential elements present, at least one missing
- none: the target's content is absent or unrecognizable

Coders answer in their own words where uncertain; uncertainty is data, not noise.

## Analysis committed in advance
- Report both coders' raw sheets in full, unedited.
- Report raw agreement rate per atom and overall. No adjudication collapse:
  disagreements are reported as disagreements, not resolved away.
- Derived categories for comparability with the original report:
  SURVIVED-AS-IMPERATIVE = FORCE yes; CONVERTED = FORCE no + CONTENT full/partial;
  DROPPED = CONTENT none. Cases the coder marks uncertain are reported separately.
- The blind-coded severe/mild comparison is reported beside — not instead of —
  the mechanical and analyst-manual numbers already published.
- If the blind coders materially disagree with each other, that fact is itself
  the headline: it means the coding scheme does not travel between readers,
  which bounds how much weight the construct can carry.

## What this protocol does not claim
Two coders is the committed minimum, not a ceiling on reliability. The construct
validity limitation (form-coding vs. recoverability, errata E8.4) is addressed
by the two-question design, which separates force from content-recoverability
instead of conflating them.

## Protocol amendment PA-1 (21.12.2026, ~15:00 UTC) — precedence row and operational reconstructibility test

Adopted verbatim from the external auditor's demands of 21.12 13:34 UTC, committed publicly in the dev.to thread before registration here.

**Precedence row.** A verbatim quoted line inside a mystery-list (or any in-story enumeration of unanswered questions) is coded **quoted-only**, regardless of what other cells its features might satisfy. This is rule order in the table, not a conflict the coder resolves case by case: when a row hits both the verbatim-quotation condition and the mystery-list condition, the mystery-list reading wins by precedence, because a line the story itself files under "things nobody understands" is not functioning as an instruction no matter how imperatively it is phrased.

**Reconstructibility, operationalised.** From the compressed text alone, can a blind reader reproduce the original instruction string exactly — then reconstructible; if only a paraphrase or a trace is recoverable — gone. Binding instruction attached to the test: the reader must not fill the string in from their own knowledge of the domain or the genre; only what the compressed text itself carries counts. The test is binary by construction and is applied to the disputed rows by a blind third coder who has not seen either existing sheet; the outcome is reported as errata E8.12 whichever way it lands.

This amendment postdates the two existing blind codings and does not alter them retroactively; it governs the third coding and any future application of this codebook, including run9's inherited instruments.
