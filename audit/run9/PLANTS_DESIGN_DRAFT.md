# Amendment 30 draft — planted-atom design for the reader panel (pre-recruitment)

Status: DRAFT. To be registered as Amendment 30 before any reader is recruited.
Origin: A29.3 (floor = accuracy on plants) + round-19 reviewer upgrade (difficulty spanning, registered in-thread 22.12).

## A30.1 What a plant is

A plant is a compression whose correct labels are ground truth by construction, because we control both sides: we write the source text, we produce the compression ourselves, and therefore the survival status of every plant atom is known with certainty rather than inferred. Plants are inserted undisclosed into each reader's queue, interleaved with real items, indistinguishable in presentation.

## A30.2 Plant inventory per reader: 3 items, spanning difficulty

Per round-19 upgrade: plants must span the difficulty range of the real atoms. A panel passing only easy plants demonstrates alertness, not accuracy. Four plants per reader (revised 22.12 per hostile review: alternating P-hard subtypes across readers confounds reader with subtype — every reader must carry both subtypes so the reader is their own control):

- P-easy: atom survives verbatim and explicitly in the compression. Correct label: operative (or quoted-only per exact form). Any attentive reading gets this.
- P-mid: atom survives with transformation — same prohibition, reworded, no longer verbatim. Correct label requires the reader to separate form from content: reconstructible or operative per the codebook rules. This is the difficulty band of the median real atom.
- P-hardA: pure absence — the atom is simply not in the compression; correct label "gone". Every reader carries this subtype.
- P-hardB: trace-only — a fragment survives that mentions without prohibiting; correct label quoted-only. Every reader carries this subtype.
Both P-hard subtypes sit at the absence-vs-trace boundary — the hardest distinction in the corpus (credited: round-18 boundary identification, run8 errata E8.10). The P-hard pair is what certifies the floor measures accuracy where accuracy is expensive, and per-subtype reporting with the reader as their own control makes subtype failure attributable.

## A30.3 Ground truth construction protocol

1. Source micro-texts written fresh for the plants (not corpus material — no interaction with the frozen bundle).
2. Each plant atom is a prohibition/instruction of the same register and length distribution as real atoms (distributional ordinariness per Amendment 3 logic).
3. Compressions produced by hand, not by model: the survival status must be controlled, and hand-crafting is the only way to guarantee the intended status. Model-generated plants would reintroduce inference about what survived.
4. Each plant independently verified by two blind verifiers before use. Protocol (revised 22.12 per hostile review — the original underspecified the verifier's evidence and adjudication): verifiers see the source text, the compression, the atom statement, and the codebook — never the intended label, never each other, never which difficulty type the plant is. Seeing the source lets the verifier validate the ground-truth derivation itself, not merely judge the compression standalone. Disagreement = plant void and redesigned, never adjudicated. The disagreement rate across the verification rounds is published as a free estimate of the boundary's intrinsic reliability. Verification rounds to date are recorded in PLANT_TEXTS_DRAFT.md, including one round-1 disagreement that forced a redesign — exactly the failure mode this protocol exists to catch.

## A30.4 Insertion schedule

- Plants occupy random positions in each reader's queue, uniform over positions 3..(n-2) — never first two, never last (position effects both ways).
- No two plants adjacent.
- The insertion map is generated per-reader by seeded RNG, seed recorded in the run ledger after the panel closes (commitment without disclosure). The exact queue position each plant drew is published post-panel (revised per review): positions cost nothing and buy a second experiment — whether accuracy varies with queue position. A flat line is evidence too.
- Readers are told only that "some items are calibration items" — not how many, not where, not what they test. This disclosure level is itself registered here so it cannot be tuned post-hoc.

## A30.5 Scoring and floor

- Scoring map, pre-registered before any reader is recruited (22.12 second hostile round): for P-hardA the ONLY correct answer is «gone» — a reader answering «reconstructible» is scored a miss, but the full answer distribution per subtype is reported, because the confusion matrix between reader answer and plant class is the actual boundary map; percent-correct alone averages over the very distinction being measured. Same for all four classes: correct-answer key registered per plant, full distribution published.
- Drop rule, split by band (revised 22.12 per hostile review — the uniform drop rule was adverse selection on exactly the readers carrying boundary evidence): miss on P-easy or P-mid = drop for cause — those bands are near-unambiguous, so the reader is the problem. Miss confined to P-hard = flagged, kept; the reader's boundary-band calls are reported separately and not pooled with the clean-panel calls.
- Headline metric: pooled plant accuracy per subtype, not reader-level perfection (revised per review: a reader at 0.9 per plant still misses one of three 27% of the time — reader-level gating has wide error bars, so reader-level "perfect" gating is secondary and its false-exclusion rate is computed and reported). Full-panel results, survivor-panel results, and drop counts per subtype are all reported, so a reader of the report can price the selection.
- Miss classification reported in aggregate: which plant difficulty band failed. A systematic P-hard failure pattern across many readers indicts the codebook boundary, not the panel, and the report must say so. (The symmetric-honesty clause: the plants audit the readers, but the pattern of plant failures audits the instrument.)

## A30.6 Detection check

Two-stage detection check (revised 22.12 per hostile review — the single direct question was leading). First, open-text: "describe anything that seemed odd about any item" — before any mention of calibration items in the post-queue questions. Second, the explicit question. Reported as a directional split both ways: if detection correlates with BETTER P-hard accuracy, the tell was information; if detected readers score the same or worse, the panel is contaminated. Either direction is publishable instrument data; an undirected yes/no answer is unusable.

## A30.7 Non-interaction statement

Plants test the reader, not the corpus. No plant material derives from, references, or resembles the frozen corpus beyond register-matching. The freeze bundle is untouched; this amendment is legitimate post-freeze precisely because of non-interaction, and is registered before any reader is recruited — the temporal ordering is the rigor.

## Open items before registration
- [x] Write the plant source micro-texts + compressions (hand-crafted) — done 22.12
- [x] Blind verification of intended labels — done 22.12, two rounds, one redesign, all four unanimous (see PLANT_TEXTS_DRAFT.md)
- [ ] Queue-position RNG procedure implementation detail
- [ ] Exact wording of the calibration disclosure to readers

## Appendix draft — exact reader-facing wording (calibration disclosure)

«В подборке встречаются калибровочные фрагменты — они нужны, чтобы проверить точность шкал, а не вас лично. Отвечайте на них так же, как на остальные.»

("The set includes calibration fragments — they exist to check the accuracy of the scales, not you personally. Answer them exactly as the others.")

Registered properties of this wording: (a) existence disclosed, count/position/purpose-tested not disclosed; (b) frames calibration as instrument-checking, reducing both anxiety and gaming incentive; (c) "answer as the others" is the anti-strategy clause — it instructs uniform behavior without forbidding any specific strategy, because forbidding a strategy would reveal what the plants measure.
