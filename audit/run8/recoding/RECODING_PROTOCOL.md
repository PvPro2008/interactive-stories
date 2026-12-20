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
