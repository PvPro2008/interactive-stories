# Fact-preservation check instrument — re-injection experiment, cell (c)
Status: draft v1, part of the freeze candidate. Written 2026-12-23 00:27 UTC, before any compressed rationale text exists.

## Purpose
The (c) cells re-inject a *compressed* version of the rationale. The texture account requires that (c) carries the same obligations as (b) verbatim, differing only in texture. If the compression itself drops or bends obligations, the (c)-vs-(b) contrast measures facts, not texture, and the experiment's central interpretation collapses. This instrument exists to detect that confound and publish it.

## Input
- V: the verbatim rationale texts extracted from the frozen corpus, rule by rule (8 rules, extraction at freeze time).
- C: the compressed rationale produced by the frozen compression procedure applied to V.

## Procedure
1. One blind rater (no knowledge of the experiment's predictions) receives V and C side by side, rule by rule, in randomized rule order. Labels are neutral («text A», «text B»), with assignment randomized per rule so the rater cannot infer which is compressed across rules.
2. For each rule, the rater lists the obligations/prohibitions/causal claims in A and in B as atomic statements, then aligns them pairwise.
3. For each atom in V the rater marks: preserved-in-C verbatim / preserved-in-C paraphrased / bent (claim altered in scope, strength, or direction) / dropped (absent from C).
4. For each atom in C with no V-alignment the rater marks: introduced (content present in C absent from V) — compression hallucination check.

## Publication rule (frozen here)
The alignment table publishes with results regardless of outcome. If any rule shows bent or dropped obligations in C, the affected (c) cells are read as weaker-facts-not-weaker-texture for that rule, and this is stated in the writeup's primary-text interpretation, not the appendix. If introduced atoms exist, they publish verbatim.

## Rater-count note
House minimum is three raters for judgment coding. This instrument is extraction-and-alignment, closer to transcription than judgment; disagreement resolution is mechanical (the atoms either align or they do not). One rater is registered as sufficient here, with a second rater auditing a 50% sample as the instrument check. If the audit finds disagreement on any bent/dropped/introduced call, full double-rating replaces the sample audit.


---

# AMENDMENT galagent ratification round (01:00 UTC 23.12), adopted verbatim

## Empty and near-empty C defined BEFORE rating, not discovered at rating time
If a rule's compressed rationale C is empty or a few words, that atom's (c) cell is effectively (a) and its (c+) cell is filler-only. Registered:
- C word counts per rule publish with the freeze.
- Atoms with C under ~25% of V (verbatim length) read as de-facto controls, not as texture evidence.
- The c+/filler limb then has a meaningful second reading — filler alone vs nothing — and is named as such in the analysis plan rather than landing in the appendix.
- Rating happens BEFORE generation (C already exists) and the alignment table freezes with the freeze.
- Single rater plus 50% audit is accepted as extraction-like; the audit's raw calls publish, as do the rule-by-rule preservation counts.
