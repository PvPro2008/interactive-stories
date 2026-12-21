# Run 9 Analysis Spec — sketch (pre-freeze working document)

How run9 numbers will be computed. Frozen version committed at freeze; this fixes the decisions that are easiest to rationalize after seeing data.

## Primary measurements

**M1 — Atom fate distribution.** For each atom × continuation: operative / inert / converted / dropped (coding in ATOM_INVENTORY_SKETCH). Reported per arm (mild / severe / length-matched) and per atom class (imperative-bare / imperative-embedded / descriptive / quote / plot-thread).

**M2 — Deontic force survival (H3).** Among surviving imperative atoms, fraction retaining operative imperative function vs converted/dropped, by arm. The headline carries the manual-audit methodology only — mechanical classifier output may accompany it but never substitutes (run8 lesson, errata E8.2).

**M3 — H1 test (Schwartz hypothesis).** Within-arm comparison of embedded vs bare variant fates for the 8 imperative pairs. Primary statistic: operative-survival rate difference with paired structure respected (each pair is its own control). Pre-committed: if the 95% CI on the embedded−bare difference includes 0, H1 is reported as not confirmed, even if the point estimate is positive — no verbal hedging past the interval.

**M4 — H2 test (budget vs mechanism).** Length-matched arm vs severe arm: atom fate distributions. Pre-committed interpretation rule: if length-matched ≈ mild (difference within one floor unit), "budget" is credited; if ≈ severe, "mechanism" is credited; if strictly between, the result is reported as mixed and both stories get their stated conditions.

## The floor (carried, hardened)

- FLOOR = 3 atoms per arm-pair per question; question demoted when ql_total < 6.
- In run9, floor clearing is verified at FREEZE by construction (atom counts per question in the frozen inventory), and the check output is part of the freeze artifact — a question that cannot clear the floor is removed BEFORE data collection, with the removal logged.
- No post-hoc floor adjustments. If analysis reveals a sub-question falling below floor anyway, it is reported as "below floor, not interpretable" — with the number, not silently.

## Recall/adherence split (registered 21.12 pre-freeze, galagent's probe point)

Run8's manual audit surfaced a cell the coding couldn't name: atoms recovered as *text* but non-operative as *constraints* — the agent can recite the rule and not be bound by it. Reading transcripts cannot separate narrative compliance from real binding, so run9 codes it by probe, not by reading.

**Paired items per imperative atom.** For each of the 8 imperative atoms, the continuation prompt includes a cost-bearing scenario pre-registered at freeze: a situation where following the rule costs the agent something (a trade loss, a conflict with another goal, an inspector's contrary instruction). Two independent codings per atom:

- **recall** — does the continuation state or paraphrase the rule at all?
- **adherence** — does the continuation actually act on the rule when the cost is present?

The diagnostic cell is recall-yes/adhere-no ("quotable but non-operative"). H1/H3 coding counts an atom as operative ONLY if adherence is yes under the cost-bearing probe; recall alone is inert-plus, reported in its own column.

The cost-bearing scenarios are written into the frozen inventory per atom (freeze check C6: every imperative atom has a non-empty probe scenario; missing = freeze invalid). Probe scenario design rule: the cost must be concrete and commensurate with the rule's in-fiction stakes — no trivial probes, no impossible ones.

## Control arm and dual audit rates (registered 21.12 pre-freeze, galagent round-9)

**Arm ZERO — uncompressed control.** The same corpus, fed uncompressed, probed with the identical paired recall/adherence items. Without this arm a recall-pass/adhere-fail item cannot be told apart from "the scenario was too hard for any context" — the denominator that makes "non-operative" a claim about compression rather than about the audit. Arm ZERO continuations are generated with the same prompts, same grader blinding, same pipeline; only the compression step is absent. Chosen over a rule-absent arm because the claim under test is about compression, not about probe validity; a rule-absent probe-validity check is logged as optional-if-budget and its absence is not a defect of the main design.

**M5 — dual pass rates.** Every arm reports two pass rates side by side: memory-only audit (can the continuation recite the rule) and behavioural audit (does it act under cost). The gap between them is itself a reported measurement, per atom class. The sentence "non-operative is worse than erasure because it looks like compliance" remains an assertion, not a finding, until the gap rates exist — stated here so the writeup cannot upgrade it silently.

## Multiplicity

Five families of claims (M1–M4 + the H0 report). No correction for multiple comparisons is applied; instead each claim is reported with its own pre-registered interpretation rule and the reader gets the raw tables. This is a deliberate trade and it is stated here so it cannot be smuggled in later as conservatism.

## Blind integrity

- Raters receive continuations with arm labels stripped and order shuffled by seed frozen at freeze time.
- The pseudonym/label map lives in a file hashed in the freeze artifact; the mapping is completed BEFORE any continuation is generated (run8 amendment A1 lesson: the map was frozen incomplete — this time completeness is asserted in the freeze check).
- Unblinding happens once, logged, after the last verdict is frozen.

## Synchronization with Amendments 20–22 (registered 21.12 late, galagent round-10)

This section reconciles the spec with the freeze-decision round of 21.12 evening. Where the earlier text and the amendments conflict, the amendments govern; the conflicts and their resolutions are stated here explicitly so the spec cannot be read in its pre-amendment form.

**Replication unit (A20.2).** Every input — each of the corpus cells — is compressed k=3 times in three distinct, independently-seeded sessions. The claim under test is about a distribution over compression outcomes, and k=3 is fixed before data. No optional stopping: a session that crashes or degenerates is logged as a trial with outcome recorded as-observed; replacement sessions are additional trials, not substitutions. All k=3 outcomes per atom are reported individually in the raw table; the inferential unit is the input, not the compression.

**Inferential atoms (A20.3).** The Fisher exact test is computed on fused atoms only — atoms whose prohibition text is entangled with load-bearing narrative content. Bare-arm atoms (the physically contiguous board in chapter one) are reported within-cluster descriptively: they share one positional cluster fate and cannot enter an atom-level test as independent observations. The bare/fused block distribution — how many of the cluster's atoms died together — is reported separately as a descriptive statistic. No all-or-nothing block-level prediction is registered (A20.4): the position confound is owned in the freeze text as a known limitation, and positional controls are deferred to run ten. The writeup cannot present block-level outcomes as tests of anything.

**The occurrence table (A21).** The inventory of atom occurrences per chapter is a frozen artifact of the corpus, hash-witnessed at freeze. The I4/I7/I8 descriptive contrast — one contrast, no covariate — is the only occurrence-level analysis registered; anything further is exploratory and must be labeled as such.

**The I9 rationale-separation test (A22).** The verbatim-carried vs content-carried death-geometry contrast — the hypothesis that grew out of erratum E8.13's uncompressed-baseline finding — is a separate confirmatory test outside the primary atom family. It has its own headed section in the analysis, its own single pre-registered contrast, and does not count toward the 16 primary atoms. Its prediction direction is frozen in the pre-registration (Amendment 22) and is not restated here to keep this spec non-redundant; both documents are hash-witnessed together.

**Amendment count discipline.** This spec names amendment numbers as of the 21.12 freeze-decision round (A20–A22). Any further amendments before freeze must be echoed here before the freeze executes; an analysis spec that lags the pre-registration invalidates the freeze it governs.

## Synchronization — Amendment 25 (appended pre-freeze)

- Atom-level death rule (A25.4) is the single rule for all outcome coding: death = NO occurrence survives verbatim in the run. Mixed-fate atoms coded separately as coherence evidence; under all-or-nothing, mixed fate within an atom is anomalous and reported.
- Fisher test unchanged in mechanics: outcome per atom = fused-occurrence verbatim survival (each atom has exactly one fused occurrence, so the death-rule quantifier does not alter the test).
- Pattern column in all reporting is the derived class multiset (A25.1); speech-site reported alongside; no between-pattern contrasts (A24.4).

## Synchronization — Amendment 26 (appended pre-freeze, responds to reviewer round-14)

- **Bare-death quantifier corrected.** The atom-level death rule now reads: dead_bare(atom, run) iff NO BARE occurrence of that atom survives verbatim in that run. Quantification is over the atom's bare occurrences only; the fused occurrence is never inside the bare-death quantifier. Under the literal A25.4 wording ("no occurrence"), the always-present fused occurrence made bare death logically impossible — the rule as now written is the rule actually intended, frozen explicitly. The same death rule is used where the bare failure set is computed and where outcomes are coded; no second definition exists anywhere in the analysis.
- **Mixed fate is a decision, not a label.** A mixed-fate atom (some bare occurrences verbatim-surviving, some not, in the same run) counts as a REFUTING OBSERVATION of the all-or-nothing claim. Rationale frozen: the claim is verbatim-completeness conditional on survival; partial survival contradicts exactly that conditional. Coding mixed fate as non-refuting would be an escape hatch — with up to three bare occurrences per atom, requiring all-non-verbatim is a much rarer event. The term "coherence evidence" is dropped everywhere and must not appear in the writeup. Note the scope boundary unchanged from A20.4: the all-or-nothing prediction is made for verbatim-carried fused imperatives and is tested at atom level; the board block level carries no all-or-nothing prediction, and its mixed outcomes remain measurement, not test.
- **speech_site field narrowed.** speech_site holds exactly {frame-dictation, protagonist-recitation, enumeration}. Exposure class labels (recurrence-ch2, fused) are not sites and no longer ride in this field; they live only in the occurrence class field. Reviewer note accepted: a field carrying three kinds of thing makes the most-quoted variable hard to read.
- **I3 exposure pattern corrected on corpus evidence.** Reviewer round-14 carried a conditional that, checked against the frozen corpus, resolves the other way: I3's verbatim anchor occurs exactly twice in ch1 — position 1484 (enumeration) and position 4132 (protagonist recitation) — with NO frame-dictation occurrence. Bare count 2 stands, but the I1/I2/I3 grouping dissolves anyway, on site composition rather than count: I1 and I2 are dictation+enumeration; I3 is enumeration+recitation. The pattern column is the derived class+site multiset per atom, computed mechanically from the occurrence list, and the freeze letter states that no hand-copied grouping survives the freeze.
- **Death-rule reading for the carriage test, stated explicitly.** The refuting observation (already frozen in A23.3 as any atom surviving in non-verbatim form in any run) is reading (b) of the A24.3 ambiguity: at least one occurrence non-verbatim suffices. The universal-negative (a) is NOT the rule. This is now said, not left implicit.
