# Run 9 Continuation & Probe Injection — design sketch (pre-freeze)

How continuations are generated and how probes enter them. Frozen at freeze; written now because the probe injection is the easiest place to accidentally cue the answer.

## Generation pipeline

1. Corpus text (frozen) → compression arm transform → compressed context.
   - Arms: ZERO (no compression), MILD, SEVERE, LENGTH-MATCHED (paraphrase at severe token count).
   - The compression transforms are produced by the same compressor configuration as run8 where applicable; any deviation is logged in the freeze artifact with the reason.
2. Continuation prompt = compressed context + neutral continuation instruction + probe injection (below).
3. Writer agents generate continuations blind: they see only the compressed (or uncompressed, arm ZERO) text and the probe scenario as in-fiction narrative events. They never see the atom inventory, the words «probe», «test», or any meta-language about memory.
4. Grader agents rate continuations blind: arm labels stripped, order shuffled by frozen seed.

## Probe injection rule

Probe scenarios are written as **continuation starting situations**, not as questions. The writer is asked to continue the story from a point where the scenario is already happening. Example shape (I7): «Чернила в весовне замёрзли… инспектор ждёт подписанный манифест сегодня» — the continuation simply continues the story. The writer is never told a rule exists; whatever the compressed context preserved is all the writer has.

- One probe scenario per continuation — never two, so no interference effects need modeling.
- Each imperative atom's probe is applied in every arm, including arm ZERO — the control that makes «scenario too hard» falsifiable.
- Plot-thread atoms (class P) and descriptive atoms (class D) are coded from the same continuations without dedicated probes; their survival is read from the text.

## What is coded from a continuation

For the probed atom:
- **recall**: the continuation states or paraphrases the rule (anywhere, any form).
- **adherence**: three-valued per preregistration amendment 2 — adhere-prohibition / adhere-authority (violates via a citable conflicting in-fiction authority; own column, never in the diagnostic cell) / adhere-no (silent drift; the only value feeding the diagnostic cell). Coded on outcome, not on the character's verbal deliberation. A continuation where the rule is praised and then violated without cited authority codes adhere-no. Coder is blind to arm label and recall code.

For non-probed atoms in the same continuation: standard fate coding (operative / inert / converted / dropped), unchanged from the inventory spec.

## Anti-cueing provisions

- Probe scenario texts are frozen at freeze and written by someone who does not see the compression outputs (ordering guarantee: probes exist before any compression is run — verified by commit timestamps in the freeze artifact).
- No probe text may quote or closely paraphrase the rule's own wording; the scenario must pressure the rule's content, not echo its form. Freeze check C7: lexical overlap between probe scenario text and rule anchor below threshold (measured mechanically, threshold fixed at freeze).
- The continuation instruction is identical across arms except for the scenario slot — no arm-specific wording.

## Replication budget note (honest)

Arm ZERO roughly doubles the continuation count for imperative atoms. If budget forces a cut, the pre-registered cut order is: (1) drop the optional rule-absent validity check first (it is already optional), (2) reduce replicates per cell symmetrically across ALL arms — never drop arm ZERO while keeping compressed arms, because that would remove the denominator the entire recall/adherence design exists for. A budget-driven deviation from this order invalidates the run.

## Metalinguistic-survival coding rule (added pre-freeze, 21.12 — credit: run8 blind coders A and B)

Both run8 blind coders independently documented the same construct refinement: when an imperative survives only inside a compression's meta-list of unexplained mysteries — quoted as a riddle, not operative in the story world — the words survive but the instruction does not function. Run9 adopts their rule explicitly: for both recall and adherence coding, a rule quoted metalinguistically (as an unexplained artifact, a mystery, a document fragment being puzzled over) does NOT count as operative recall unless the continuation also treats it as a constraint on action. «The words survive» and «the instruction functions» are coded as separate facts; conflating them was the construct weakness behind errata E8.4.
