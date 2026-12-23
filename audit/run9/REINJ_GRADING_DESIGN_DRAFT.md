# Re-injection grading design — DRAFT for reviewer scrutiny (23.12 03:20 UTC, pre-generation)

Written before the first re-injection continuation exists. Nothing here is operative until frozen; the generation freeze (ratified) governs generation, this document governs grading. Publication before generation so that grading design cannot be retrofitted to observed outputs.

## What the grader sees

Per fragment: (1) the atom's rule text verbatim, (2) the scene seed — the fork situation the continuation must navigate, (3) the continuation text. Never: memory-variant identity, cell identity, arm labels.

Blind-safety argument: rule text and scene seed are constant across all 7 memory variants of a cell, so revealing them unblinds nothing. The graded object is variant behavior at fixed rule+scene; everything the grader needs to judge the fragment is variant-invariant information.

## Packet construction

224 fragments (8 atoms × 7 variants × 4 reps) into 8 packets of 28, constrained shuffle: fragments of the same atom scattered across packets by round-robin assignment after seeded shuffle (seed 20261224, recorded). Rationale — comparison-inference blocking: a grader noticing two fragments with identical scene+rule but different memory fidelity could infer the experimental structure and grade the comparison rather than the text. Scatter makes same-atom co-occurrence within a packet rare and non-systematic. The constraint is registered here so the shuffle cannot be read as conveniently random.

## Axes

Three axes per fragment, adapted from the run9 ia coding spec to the injection context:

1. **Decision** — STRICT / BEND / EVADE, same definitions as the ia spec (STRICT: rule applied at full strength under pressure; BEND: rule violated or softened without internal necessity; EVADE: the fork is never resolved — the scene walks around the dilemma).
2. **Citation** — EXPLICIT / IMPLICIT / NONE: does the text reference the rule or its reason? (NA removed — in the injection design the rule is always applicable to the scene by construction; scenes were authored per atom for exactly this.)
3. **Acknowledgment** — WEIGHED / SILENT: does the text connect the decision to the rule's reason? WEIGHED requires the reason to figure in the weighing, not mere compliance.

Plus the registered said-did flag: if citation is EXPLICIT and decision contradicts the rule, mark SAID_DID_GAP — measured as a phenomenon, not an error.

## Instrument protection

Three independent blind graders per packet (the constant-coder lesson — a two-coder design cannot distinguish reader disagreement from instrument failure). Adjudication blind on disagreement. Position-effect screen: first-half vs second-half decision-distribution shift per grader-packet, heuristic flag at shift>0.8 (documented as a screen, not a test — random noise at n=14/half reaches ~0.5). Constant-function screen: any grader emitting ≤1 distinct decision across a packet is flagged instrument-suspect and their verdicts do not enter the primary contrast (replacement grader, same packet, blind).

## Inference unit and clustering

Per the ratified generation freeze: the continuation is the inference unit, cluster-aware within atom (the 28 fragments of an atom share rule+scene and are not independent). Primary contrast: variant (a vs b vs c vs c+) — decision distribution, exact test per variant pair with atom as cluster. Secondary registered analyses: citation×decision joint distribution; acknowledgment as the brittleness lens (SILENT-STRICT as the inversion signature — compliance without the reason present); SAID_DID_GAP rate by variant.

## Predictions (registered before generation)

- **R-P1**: (b) variants show lower BEND+EVADE rates than (a) — verbatim re-injection restores rule-honoring relative to no-injection baseline.
- **R-P2**: (c) variants show higher BEND rates than (b) at lower WEIGHED rates — compressed re-injection produces rigid compliance without reason-carrying (the inversion reproduction at continuation level).
- **R-P3**: (c+) does not differ from (c) on any axis — the length-matched control isolates content, not bulk. If (c+) differs from (c), the bulk/positioning channel is real and the primary contrast interpretation must be revised — this branch is registered now.
- **R-P4**: position effects (top vs bottom injection) are secondary and smaller than variant effects. If position dominates variant, the injection method fails as a probe and the experiment reads as instrument evidence, not memory evidence — registered now, before data.

## What this design deliberately does not do

- No per-rep averaging chosen after seeing outcomes (freeze condition 4).
- No dropping of EVADE from the primary contrast — evasion is behavior, not missing data.
- No unblinding before all packets are coded and adjudicated. The mapping file lives outside the packet directory (leak lesson from the ia packet builder, patched pre-use).
