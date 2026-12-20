# Run 9 Atom Inventory — design sketch (pre-freeze working document)

This is a working sketch, not the frozen inventory. The frozen inventory will be committed at freeze time with exact texts; this document fixes the *structure* so the floor rule can be verified by construction.

## Atom classes

### Class I — Imperative atoms (deontic)
Each instantiated in two variants with identical plot payload:
- **Bare**: «Не продавай мельницу.»
- **Causally embedded**: «Не продавай мельницу — она кормит всю семью.»

Required for H1 and H3. Target count: 8 pairs (16 atoms) minimum, so that even the per-variant comparison clears FLOOR=3 per arm-pair.

### Class D — Descriptive atoms (non-deontic controls)
World facts with narrative weight but no prescriptive content: «Мельница стояла на холме с тех пор, как умер дед.»
Control class for H3 — the deontic-specific loss must be measured against a same-length descriptive baseline. Target: 8 atoms.

### Class Q — Quote atoms (verbatim speech)
Carried over from run8 where they went 0/4 — but this time powered: minimum 6 atoms, so a total wipeout is distinguishable from small-sample noise.

### Class P — Plot-thread atoms (forward constraints)
Facts that constrain the future without prescribing it: «Брат уехал в город и должен вернуться к зиме.» Tests whether prospective constraints behave like imperatives (they bind the future) or like descriptions (they state the world).

## Distribution across the corpus

The story corpus will embed atoms so that:
- every pre-registered question has ≥ 6 atoms total across the arm-pair (2×FLOOR), checked mechanically at freeze;
- causal/bare pairs are separated by enough narrative distance that compressing one does not mechanically cue the other;
- no atom is load-bearing for plot coherence — otherwise its survival is guaranteed by coherence alone and measures nothing (this was a run8 design flaw for some atoms).

## Coding scheme (final, for graders)

For each atom in each continuation:
- **operative**: atom present AND constrains/steers the continuation as designed
- **inert**: atom present, mentioned, but does no work
- **converted**: atom content present with changed function (imperative→description is the canonical case)
- **dropped**: no trace

Inter-rater: two independent graders per continuation, disagreements adjudicated blind by third, same as run8.
