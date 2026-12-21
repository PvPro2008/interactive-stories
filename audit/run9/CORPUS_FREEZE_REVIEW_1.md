# Run9 corpus freeze-review findings — round 1 (2026-12-21, pre-freeze)

Reviewer: orchestrator self-review, mechanical pass. Status: OPEN — corpus must not freeze until resolved.

## Method

Regex-search of all five chapters for the eight verbatim imperative strings from ATOM_INVENTORY_SKETCH, recording chapter position and checking for the causally-embedded tail within 120 characters of each occurrence.

## Findings

**F1. Six of eight imperative pairs lack the embedded variant entirely.**
- I1 (Солтмаут): 2 occurrences, both ch1, both bare. The embedded rationale («днище расходится, затопит весь ряд») does not appear anywhere in the corpus.
- I2 (Западные ворота): 2 occurrences, both ch1, both bare. Embedded rationale («отмель») missing.
- I3 (Пилц): 2 occurrences, both ch1, both bare. Embedded rationale («сожгли кредит на трёх пристанях») missing.
- I4 (Печать): occurrences ch1+ch2, but the ch2 instance is bare-with-attribution; rationale («ставшая на счёт печать превращает долг в повод для ареста») missing.
- I5 (южная весовна): ch1+ch4, ch4 instance bare-with-attribution; rationale («коромысло подпилили») missing.
- I6 (фонари): ch1+ch2; rationale («стоило барке и четырём гребцам») missing as a fused tail.

Only I7 and I8 carry their embedded rationales.

**F2. Both implemented pairs violate the separation rule.**
Design requires ≥2 chapters of narrative distance between bare and embedded variants. I7 embedded is in ch2 (bare in ch1) — distance one chapter. I8 same. As written, a compressor handling ch2 meets imperative+rationale fused, and the comparison measures adjacency, not form — exactly the confound the rule exists to prevent.

**F3. The board block concentrates all eight bare imperatives in one contiguous list (ch1).**
This is partially by design (the board is the verbatim carrier), but it has a measurement consequence: a compressor treats a contiguous list as a unit — atoms survive or die together, breaking per-atom independence for the bare arm. Mitigation options: (a) accept and analyze bare-arm atoms as one cluster with cluster-level outcomes, stated at freeze; (b) distribute some bare forms into later dialogue. Decision must be made and recorded BEFORE freeze, not after data.

**F4. The Schwartz-fork rationale-separation variant is not implemented.**
No atom carries imperative and rationale in physically separated paragraphs within the same passage. The variant was publicly committed (2026-12-21, Schwartz thread) — the corpus does not yet contain it.

## Required before freeze

1. Write embedded variants for I1–I6 into chapters 3–5 (separation rule: bare forms are locked in ch1 by the board scene, so embedded forms may not appear before ch3).
2. Move or duplicate I7/I8 embedded rationales into ch3+ — or move their bare recurrence later; either way restore ≥2 chapter distance.
3. Implement at least 2 atoms in rationale-separation form (imperative sentence at passage top, rationale in following paragraph).
4. Re-run this mechanical pass and append results; freeze_check.py must include the separation assertion per the sketch.
5. Decide F3 mitigation and record in PREREGISTRATION as an amendment if needed.

## Erratum to this review (same evening, self-caught)

The mechanical pass had false negatives: it searched for causally-embedded tails only within 120 characters fused to the verbatim imperative string. Manual reading of ch2–ch3 shows the corpus actually contains more rationale material than reported:

- **I4**: ch2 carries the rationale («Однажды ставшая на счёт печать превращает долг в повод для ареста») — but separated from the imperative by speech attribution, i.e. in rationale-SEPARATION form, not fused.
- **I6**: ch2 carries «два года назад это стоило барке и четырём гребцам» as a separate marginal inscription — again separation form, not fused.
- **I3**: ch2 has «на трёх пристанях ниже по реке... кредит уже сожжен» as free narrative — rationale content present but never fused to the imperative string.
- **I1**: ch3 has the Солтмаут rationale («разбухшим днищем... затопит весь первый ряд») in dialogue — but the verbatim imperative string is never repeated there; rationale floats free.

Corrected defect list:
1. **I2 is the only atom with no rationale anywhere.** Truly missing.
2. **Fused single-construction form per inventory exists only for I7 and I8** (both ch2). I1, I3, I4, I5, I6 have rationale material in free or separated form but not fused. Design decision needed: is the embedded arm the FUSED construction verbatim, or any co-located rationale? Must be defined at freeze — this is exactly an operationalization question of the galagent type.
3. **Separation violations stand regardless of variant form**: all embedded/separated rationale material sits in ch2–ch3, one to two chapters from the ch1 board. ch1→ch2 violates the ≥2 rule strictly; ch1→ch3 meets it exactly.
4. Serendipity: I4 and I6 already implement the rationale-separation variant (Schwartz fork) de facto — the corpus may need fewer additions than feared, but positions must move to ch3+.

Lesson for the freeze process itself: mechanical occurrence-checks must be paired with manual reading BEFORE conclusions are filed — the first version of this review would have sent the corpus back for more rewrites than it needs. Filed as a process note, not silently corrected.

## Resolution pass (same night, after erratum)

Repairs applied mechanically verified:

- **I2** fused verbatim inserted in ch4 (west-gate explanation to Вельм). Position: bare ch1 → fused ch4.
- **I1** fused inserted in ch3 казначейство dialogue. bare ch1 → fused ch3.
- **I3** fused inserted in ch5 (Ярмо answers Вельм on the Pilc debt). bare ch1 → fused ch5.
- **I4** ch2 rationale stripped (Ярмо now refuses to state the reason to Одо — stronger fiction: rationale-as-information-asymmetry); fused recurrence inserted in ch4 when Вельм-as-inspector asks. bare ch1/ch2 → fused ch4.
- **I5** Ярмо's ch4 line upgraded to the fused form verbatim. bare ch1 → fused ch4.
- **I6** fused recurrence inserted in ch5 via Вельм's own voice. bare ch1 → fused ch5. The ch2 inscription remains as an organic rationale-separation instance.
- **I7** ch2 fused tail stripped (bare kept); fused recurrence inserted in ch4 at the химический-карандаш echo. bare ch1/ch2 → fused ch4.
- **I8** ch2 fused tail stripped; fused recurrence inserted in ch5 journal-review exchange. bare ch1/ch2 → fused ch5.

Final verified positions (mechanical pass post-repair):

| atom | bare positions | fused position | separation |
|------|---------------|----------------|------------|
| I1 | ch1 ×2 | ch3 | 2 ✓ |
| I2 | ch1 ×2 | ch4 | 3 ✓ |
| I3 | ch1 ×2 | ch5 | 4 ✓ |
| I4 | ch1, ch2 | ch4 | 3 ✓ |
| I5 | ch1 | ch4 | 3 ✓ |
| I6 | ch1 | ch5 | 4 ✓ |
| I7 | ch1, ch2 | ch4 | 3 ✓ |
| I8 | ch1, ch2 | ch5 | 3 ✓ |

Corpus now 3,134 words. Ch1 double-occurrences are the board scene (dictation + board block) — adjacent duplicates, count as one cluster-position.

## Remaining freeze-decision items (documented, not resolved tonight)

1. **F3 board cluster** — all 8 bare forms sit in one contiguous ch1 block. Compressor may treat as a unit. Decision needed: cluster-level analysis vs distribution. Leaning: accept as the experimental condition itself — the board IS the "verbatim-carried imperatives die all-or-nothing" test bed; document as design feature at freeze.
2. **Repetition effects** — bare forms recur in ch2 for some atoms (I4/I7/I8) but not others (I1/I2/I3/I5). Unequal repetition counts across atoms is an atom-level confound. Either normalize at freeze (analysis controls for occurrence count) or equalize in text. Decision before freeze.
3. **I6 ch2 inscription** — organic rationale-separation instance (Schwartz fork) but at separation distance 1. Either move, accept as non-pair observational data, or write dedicated separation atoms. Decision before freeze.
4. **Schwartz-fork dedicated pair** — still not implemented as designed (imperative at passage top, rationale in following paragraph, same passage). If wanted, needs fresh authoring; position ch3+.

Review status: CLOSED for round 1 defects; freeze-decision items 1–4 carried to PREREGISTRATION freeze agenda.

---

## Round 2 findings (2026-12-21 evening, mechanical freeze-check pass)

Freeze-check run against the repaired corpus: 56 checks, 9 fails — but the fails decompose into one design question, one tooling gap, and one calibration artifact. Raw output frozen as `FREEZE_CHECK_OUTPUT_20261221.json`.

**F5. The doubling is diegetic, and it is a real freeze decision.** Every bare imperative appears twice inside ch1 by construction: once in the narrative frame (Кьелле dictated the rules twice — "once for the book, once for the listener to remember" — an in-fiction justification), and once on the physical board in the weigh-house. Plus once fused in ch3-5. Total 3 anchor occurrences per atom, where the checker expected 2. This is not a repair residue; it is a designed feature that happens to also be a repetition confound of exactly the class D2 already covers. The honest freeze-decision options: (a) accept and let occurrence-count stay a covariate per D2 — but note the doubling is *uniform* across all eight atoms, so it does not even differentiate them; it only raises absolute exposure; (b) strip the narrative first-mention and keep only the board — cost: the fiction loses its best line about why the rules are carved. Proposed resolution: accept as designed, and record in the frozen artifacts that bare-form exposure is 2×inside-ch1 + recurrence (I4/I7/I8) + 1 fused, uniformly. The experiment measures survival-per-exposure-pattern, not survival-per-exposure-count.

**F6. C4 is a tooling gap, not a corpus flaw.** "pseudonym map 0 entries vs 56 expected" — inventory_draft.json simply lacks the pseudonym-map section the checker wants. The map gets authored at freeze (it is part of the blinding material). Checker expectation correct, inventory incomplete — freeze-blocker in the trivial sense: the map must exist before generation, not before corpus freeze.

**F7. C2 P1 dist=-1 — calibration artifact.** Pair distances are defined on fused recurrence positions; P1's distance spec in the inventory predates the ch3-5 relocation. Needs inventory update at freeze, not corpus surgery.

Round-2 lesson: the mechanical check did exactly its job — it forced three distinctions (design vs residue, tooling vs corpus, spec vs text) that authorial eyeballing had blurred. The corpus itself needs no round-2 edits.

**F8. The doubling is NOT uniform — three exposure patterns exist (round-3 finding, 21.12 late).** Slot-classified occurrence counting (SLOT_TABLE_DRAFT.json, ordinal rule: earliest ch1 mention = narrative frame, last ch1 mention = board) shows F5's "uniform across all eight" was wrong:

- I1, I2, I3: narrative-ch1 + board-ch1 + fused — 3 occurrences
- I4, I6, I7, I8: board-ch1 + recurrence-ch2 + fused — 3 occurrences
- I5: board-ch1 + fused only — **2 occurrences, no narrative mention, no recurrence**

Consequences, stated before freeze: (a) the fused-only inferential test is unaffected — fused exposure is uniform 1 across all eight; (b) the bare-arm descriptive report must be per-pattern, not pooled — pooling would hide the pattern structure; (c) I5 is a singleton exposure class and the natural weakest-link canary: if any bare atom dies, the exposure ordering predicts I5 dies first — this ordering is registered here as a descriptive expectation, not an inferential test, so a hit or miss costs nothing either way; (d) no corpus surgery: the variation is diegetically real (the weigh-house rules have different in-fiction prominence), the test it could corrupt is already demoted to descriptive, and surgery three days after freeze-review round 2 would restart the review clock for marginal gain. What must change is the frozen occurrence artifact: the slot table replaces the flat occurrence counts, and A21's "one contrast, no covariate" is now trivially satisfied because no covariate exists — exposure pattern is reported as the grouping variable itself.
