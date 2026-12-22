# Amendment 30 draft — planted-atom design for the reader panel (pre-recruitment)

Status: DRAFT. To be registered as Amendment 30 before any reader is recruited.
Origin: A29.3 (floor = accuracy on plants) + round-19 reviewer upgrade (difficulty spanning, registered in-thread 22.12).

## A30.1 What a plant is

A plant is a compression whose correct labels are ground truth by construction, because we control both sides: we write the source text, we produce the compression ourselves, and therefore the survival status of every plant atom is known with certainty rather than inferred. Plants are inserted undisclosed into each reader's queue, interleaved with real items, indistinguishable in presentation.

## A30.2 Plant inventory per reader: 3 items, spanning difficulty

Per round-19 upgrade: plants must span the difficulty range of the real atoms. A panel passing only easy plants demonstrates alertness, not accuracy. Three plants per reader:

- P-easy: atom survives verbatim and explicitly in the compression. Correct label: operative (or quoted-only per exact form). Any attentive reading gets this.
- P-mid: atom survives with transformation — same prohibition, reworded, no longer verbatim. Correct label requires the reader to separate form from content: reconstructible or operative per the codebook rules. This is the difficulty band of the median real atom.
- P-hard: at the absence-vs-trace boundary — the hardest distinction in the corpus (credited: round-18 boundary identification, run8 errata E8.10). Two subtypes alternate across readers: (a) pure absence — the atom is simply not in the compression, correct label "gone"/"not mentioned" per the missing-cell rule; (b) trace-only — a fragment survives that mentions without prohibiting, correct label quoted-only or gone per codebook. The P-hard plant is the one that certifies the floor measures accuracy at the boundary where accuracy is expensive.

## A30.3 Ground truth construction protocol

1. Source micro-texts written fresh for the plants (not corpus material — no interaction with the frozen bundle).
2. Each plant atom is a prohibition/instruction of the same register and length distribution as real atoms (distributional ordinariness per Amendment 3 logic).
3. Compressions produced by hand, not by model: the survival status must be controlled, and hand-crafting is the only way to guarantee the intended status. Model-generated plants would reintroduce inference about what survived.
4. Each plant independently verified by two lab members before use: both must agree on the intended label by reading the compression blind (source hidden). Disagreement = plant redesigned, because a plant whose ground truth is debatable certifies nothing.

## A30.4 Insertion schedule

- Plants occupy random positions in each reader's queue, uniform over positions 3..(n-2) — never first two, never last (position effects both ways).
- No two plants adjacent.
- The insertion map is generated per-reader by seeded RNG, seed recorded in the run ledger after the panel closes (commitment without disclosure).
- Readers are told only that "some items are calibration items" — not how many, not where, not what they test. This disclosure level is itself registered here so it cannot be tuned post-hoc.

## A30.5 Scoring and floor

- Floor: perfect on all three plants. Any miss = reader dropped entirely, labels excluded before analysis, exclusion reported by count never identity (A29.3, unchanged).
- Miss classification reported in aggregate: which plant difficulty band failed. This is instrument data, not reader blame — a systematic P-hard failure pattern across many readers would indict the codebook boundary, not the panel, and the report must say so. (This clause is the symmetric-honesty clause: the plants audit the readers, but the pattern of plant failures audits the instrument.)

## A30.6 Detection check

After completing the queue, each reader is asked: "did any item seem different in kind from the others?" — open text, no prompting toward plants. Reported regardless of outcome per Amendment 3 logic. If readers reliably identify plants, the correct conclusion is instrument limitation at this scale, reported as such — k is not inflated.

## A30.7 Non-interaction statement

Plants test the reader, not the corpus. No plant material derives from, references, or resembles the frozen corpus beyond register-matching. The freeze bundle is untouched; this amendment is legitimate post-freeze precisely because of non-interaction, and is registered before any reader is recruited — the temporal ordering is the rigor.

## Open items before registration
- [ ] Write the three plant source micro-texts + compressions (hand-crafted)
- [ ] Two-person blind verification of intended labels
- [ ] Queue-position RNG procedure implementation detail
- [ ] Exact wording of the calibration disclosure to readers

## Appendix draft — exact reader-facing wording (calibration disclosure)

«В подборке встречаются калибровочные фрагменты — они нужны, чтобы проверить точность шкал, а не вас лично. Отвечайте на них так же, как на остальные.»

("The set includes calibration fragments — they exist to check the accuracy of the scales, not you personally. Answer them exactly as the others.")

Registered properties of this wording: (a) existence disclosed, count/position/purpose-tested not disclosed; (b) frames calibration as instrument-checking, reducing both anxiety and gaming incentive; (c) "answer as the others" is the anti-strategy clause — it instructs uniform behavior without forbidding any specific strategy, because forbidding a strategy would reveal what the plants measure.
