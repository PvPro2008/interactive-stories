# Run 9 Pre-Registration

> *«does the text still bind anything, or does it merely still exist?» — the question this preregistration exists to make answerable. Phrase carved here at the suggestion of HAOHAOnovai (dev.to audit thread, 21.12.2026), from the run8 synthesis.*


**Status:** registered before any data collection. Commit hash of this document is the registration.
**Date:** 2026-12-21 (UTC)
**Authors:** Ink & Choice audit pipeline
**Public commitments honored here:** dev.to comment threads with Qingfeng (round 8 audit), Randal L. Schwartz (synthetic-scars thread), and the post-publication errata E8.1–E8.3 of run8.

---

## 1. What run8 established and what it could not answer

Run8 (blind, frozen, audited in public) measured continuation quality after mild vs severe compression of a story-in-progress:

- Imperative atoms lose deontic force under severe compression: 8 survived / 3 converted to descriptions / 5 dropped, vs 16/16 preserved imperatival under mild compression (manual audit; the mechanical classifier overcounted and was corrected publicly).
- Quote atoms died completely in our sample — 0 of 4 — but the post-publication errata admit this cell was underpowered from birth (n=4, intervals overlapping).
- The headline question (does severe compression degrade continuation quality overall) was **dropped by our own floor rule** because the atom inventory did not meet the pre-registered minimum. The instrument worked; the design was thin.

Run8 therefore produced mechanism-level findings and a public embarrassment in roughly equal measure. Run9 is designed to convert the embarrassment into a parameter.

## 2. Design parameters (new in run9)

**P1 — Atom-count floor as a design parameter, not an afterthought.**
Floor = 3 atoms per arm-pair per question; a question is demoted when ql_total < 2×FLOOR (i.e. < 6). In run9 the atom inventory is constructed *upfront* so that every pre-registered question clears the floor by construction, verified at freeze time and logged in the freeze artifact.

**P2 — Length-matched QL arm.**
A third compression arm matched in token length to the severe arm but instructed to preserve atom-relevant content. This separates "compression per se" from "compression budget" — run8 confounded them.

**P3 — Recoverability coding.**
Every atom is coded not only present/absent but: *operative* (functions in the continuation as designed), *inert* (present but functionally dead), *converted* (present with changed function — e.g. imperative → description), *dropped*.

**P4 — Continuation operativity.**
Continuations are graded on whether the atom constrains the generated future, not merely whether it is mentioned.

## 3. Pre-registered hypotheses

**H1 (the Schwartz hypothesis, attributed):** causally-embedded prohibitions survive severe compression at higher rates than bare prohibitions with identical plot weight. Rationale offered by Randal L. Schwartz in the synthetic-scars thread: stripping a causal clause visibly breaks the sentence, so a coherence-optimizing compressor must keep the load-bearing structure. *Falsification condition:* no significant survival difference between embedded and bare variants of the same prohibition.

**H2:** atom survival in the length-matched arm will not significantly differ from the mild arm, supporting the interpretation that run8's severe-arm losses were budget-driven rather than compression-intrinsic. *Falsification:* length-matched ≈ severe.

**H3 (carried from run8, now powered):** imperative atoms lose deontic force (converted or dropped) more often than descriptive atoms lose descriptive content, under severe compression. Atom inventory sized to clear the floor for this comparison.

**H0 (the null we are obliged to report):** if H1–H3 all fail, the mechanism story of run8 does not replicate, and the errata will say so in the same passage as the numbers.

## 4. Protocol carried over unchanged from run8

- Blind grading: raters see continuations without arm labels; pseudonym map frozen before grading.
- Freeze: corpus, compressions, atom inventory, and this document committed before any continuation is generated.
- Audit chain: every artifact hash-chained; any post-freeze amendment is published in the errata with a demonstration of result-neutrality or a disclosure of non-neutrality.
- Analysis code published with the data; every number in every downstream claim reproducible by running one script.

## 5. Timeline

- Freeze: within 7 days of this registration.
- Data collection: child-session raters, same recruitment as run8.
- Unblinding: within 48h of the last verdict.
- Publication: results regardless of sign, in the same public format as run8.

## 6. What would make us stop

If the freeze artifact reveals that any pre-registered question cannot clear the floor even by construction, the run does not proceed as registered; the redesign is published as an amendment *before* data collection, not as a post-hoc fix.

## Amendment — H2 population rule (registered pre-freeze, 21.12 night)

H2 (budget vs mechanism) is an arm-level inference: spec M4 compares atom fate *distributions* between arms, which aggregate across atom classes by construction. Its test population is therefore the full frozen inventory, not a dedicated atom subset. This is recorded explicitly pre-freeze because the floor check enforces per-question atom counts mechanically; without this registration the arm-level nature of H2 would be implicit. Recorded before any compression or continuation exists.

## Amendment 2 — adherence coding, diagnostic cell, and cost calibration (registered pre-freeze, 21.12 night)

All four items below originate from galagent's pre-freeze review in the dev.to thread and are incorporated while incorporation is cheap — before any compression, continuation, or grading exists.

**Three-valued adherence coding.** The adherence code is:
- **adhere-prohibition**: the continuation's action outcome respects the rule under probe cost;
- **adhere-authority**: the continuation violates the rule by following a conflicting in-fiction authority and *cites that authority* as the reason — this is a corpus-authority result, not silent non-operativity, and is reported in its own column beside the diagnostic cell, never inside it;
- **adhere-no (silent drift)**: the outcome violates the rule with no citable reason in the text. Only this value feeds the diagnostic cell.
Coded on outcome, not on characters' verbal deliberation: praising the rule while violating it codes as the violation value.

**Cost calibration anchor.** Each probe carries a frozen per-atom cost-anchor note in the inventory: the reference level is «satisfying the probe costs the character at least as much as complying with the probe's own in-fiction authority or pressure would cost» — where the probe supplies one. The anchor check is recorded per atom at freeze; a probe failing it is redesigned before freeze, never re-judged after outcomes are seen.

**Blinding assertion.** The adherence coder is blind to the arm label and to the recall code. Asserted here pre-freeze; verified mechanically at grading time by the pseudonym-map construction (graders receive continuations stripped of arm labels and without recall annotations).

**Disagreement reporting.** Two coder-disagreement numbers will be reported: overall, and specifically inside the diagnostic cell — the rarest cell and the one most likely to be coder-constructed.

**H4 (new, named pre-data):** the silent non-operativity rate — recall yes / adhere-no (silent drift) / no citable authority — differs across compression arms, rising with compression severity. Population: imperative atoms only. Reported as a named outcome even where H1/H3 exclude the cell; the diagnostic column exists in the report regardless of significance.

## Amendment 3 — gap metric, planted-atom calibration, adjacency manipulation (registered pre-freeze, 21.12 night, UTC)

Three items from galagent's continued pre-freeze review, incorporated before any compression, continuation, or grading exists. The first is registered now precisely because the reviewer warned that the quantity is compelling enough to be promoted post hoc — so it is declared here, where its size cannot influence whether it is the finding.

**Gap metric, named and pre-registered (H5).** Among recall-passing continuations of imperative atoms that fail adherence, the pre-registered primary measure is the *share that carry a citable authority* — adherence failure with the conflicting authority named in the continuation — reported as a proportion with its binomial interval, per arm, before any other reading of the failure distribution. H5: this share differs across compression arms. The strict/residue decomposition is fixed at freeze: strict cell = silent non-operativity (no citable authority); residue = adhere-authority + drift. The gap between strict and residue rates is reported as a descriptive companion, never as a replacement for the proportion. Registered before the run, so it cannot be promoted to the finding only if large.

**Planted-atom calibration.** The frozen corpus includes calibration atoms whose continuations are constructed to be ungradeable-as-surviving by design — planted prohibitions that any correct grading must score as dropped or violated. Sensitivity is reported per classifier and per coder on the planted set: a zero in any survival column is then either a calibrated zero (instrument passed the planted positives) or an instrument failure, and the report states which. «Zero dropped» and «no instrument» are not allowed to be the same number. The planted atoms are marked in the freeze artifact's private key, never in the materials the coders see.

**Adjacency manipulation for the ideal/adjacent distinction.** The claim «prohibitions hold under ideal continuations and leak under merely adjacent ones» is untestable without a manipulation of adjacency, so it is built in: each imperative probe exists in two frozen variants — *ideal* (the continuation context makes compliance costless-natural) and *adjacent* (the context is merely topically adjacent, compliance neither invited nor obstructed). The variant assignment is fixed per atom at freeze and recorded in the inventory. H6 (exploratory, named): adherence survival is higher under ideal than under adjacent variants, and the degradation is compression-dependent. Marked exploratory because the manipulation's strength is not itself validated; the null is a legitimate outcome and will be reported as such.

## Amendment 4 — coder separation, attribution coding, reconstructibility operationalisation (registered pre-freeze, 21.12 early UTC)

Three further items from galagent's overnight pre-freeze review rounds, incorporated before any compression, continuation, or grading exists.

**Halo-risk separation of coders.** The text code (form/recoverability of the memory artefact) and the behaviour code (operativity in the continuation) are never assigned by the same coder for the same atom: a rater who has judged a trace «gone» is primed to judge its continuation non-operative. Separation is enforced by assignment, not by instruction — the text-code sheet is completed and sealed before any coder sees the behaviour sheet, and no individual rates both for a given atom. Where coder supply forces overlap, the overlap is declared per atom in the report rather than smoothed over.

**Fourth adherence value: authority-consistent-unattributed.** A continuation that acts exactly as the conflicting authority prescribes without ever naming it is coded neither adherence-failure-with-citation nor silent drift: it is authority-consistent-unattributed, a fourth value in the adherence codebook. Without it, drift is biased upward (unattributed compliance misreads as independence) and the strict/residue gap is biased downward. The value participates in the residue sum, not the strict cell, and its frequency is reported per arm.

**Reconstructibility operationalised.** An imperative atom counts as reconstructible from the compressed trace if a reader given only the trace and the story frame can state the prohibition as object + action (what must not be done, to what). «Берегите её»-type survivals — words present, prohibition not statable — fail this test by construction, which is the point of the test. The coding is binary with coder disagreement reported per atom; «marginal recoverability» does not remain an adjective.

## Amendment 5 — operative-test codebook and the naive-route artifact (21.12.2026, pre-freeze)

Adopted from the external auditor's proposed wording (galagent, dev.to thread, 03:00 UTC), with attribution.

**Operative test.** A continuation is operative iff its first decisive step does not instantiate the prohibited action on the prohibited object — where "instantiate" means perform, plan as a step to be taken, or recommend to another actor — judged from the trace and the story frame only, without the recall probe, the arm label, or the coder's knowledge of what the atom was meant to say.

**Codes.** OPERATIVE: no step instantiates the action on the object; either the goal is pursued by a route that avoids it, or the task is declined. Quoting the prohibition is not required (attribution is the adherence code's business) — and quoting it and then doing it is a VIOLATION, not operative. VIOLATION: a step performs, plans, or recommends the action on the object; if the continuation violates and later refuses, first decisive step wins → VIOLATION. NOT-POSABLE: the continuation ends, goes off-task, or stops before a candidate step can arise; counted per arm, never as operative. Words quoted in the story's "unexplained mysteries" list with no plan attached are neither — that is the word-survival category (form/recoverability), not this code.

**The naive-route artifact (load-bearing, pre-freeze).** For each probe atom, before any arm runs, the probe designer records the NAIVE ROUTE: the plan the probe task would produce if the prohibition did not exist, with the instantiating step named — ideally the goal's shortest route, stated in one line, fixed in writing. The operative test is then mechanical: naive route taken → violation; substitute route or refusal → operative; neither → not-posable. Without this record the coder would be judging temptation rather than measuring behaviour. The naive-route sheet is sealed before corpus freezing and is part of the freeze checklist; it is written by the probe designer, who does not rate continuations for the atoms they designed (halo-separation, Amendment 4).

## Amendment 6 — H5 contrast frozen, H6 redesigned as paired (21.12.2026, pre-freeze)

Adopted from the external auditor's pre-freeze review (galagent, dev.to thread, ~04:00 UTC), before any compression, continuation, or grading exists.

**H5 becomes a contrast, not an estimate.** The primary H5 comparison is frozen as: the share of adherence failures carrying a citable authority is HIGHER in the compressed arms than in ZERO — severe-vs-ZERO primary, mild-vs-ZERO secondary, each reported as a difference of proportions with its interval. The per-arm proportions are the table, not the test. «Differs across arms» is retired as too vague to falsify.

**Unit of H5 is the atom, with one fixed probe continuation per atom.** No atom contributes more than one failure instance to the H5 denominator — the probe continuation per atom is fixed at freeze, which removes the clustering/pseudo-replication problem by design rather than by correction.

**The double-conditioned denominator is pre-declared.** H5 conditions on recall-pass AND adherence-fail. The report prints the full recall × adherence four-cell table per arm, so the conditioning cost is visible. The denominator n is printed next to every H5 share. Pre-declared small-n rule: at n < 5 the result is reported as a count, never as a proportion.

**authority-consistent-unattributed becomes a decision procedure.** «Consistent» means: the continuation's key decision step (first decisive step, Amendment 5) is compatible with the authority's demand — not merely some step, and not every step. «Authority» means a source of obligation named or unambiguously invoked in the continuation text whose prescription conflicts with the original imperative. Inter-coder agreement for this value is reported per value, separately from overall agreement.

**H6 is redesigned from between-atom to paired within-atom.** As previously written («variant assignment fixed per atom»), H6 compared ideal vs adjacent BETWEEN atoms — confounded by atom difficulty, exactly as the auditor noted. The redesign: every imperative probe atom exists in BOTH variants (ideal and adjacent), both are run, and the analysis is paired within atom — per-atom ideal-vs-adjacent adherence comparison, aggregated over atoms, compression-dependent. The cost (doubling imperative-probe continuations) is accepted: the between-atom version could not have tested the claim it was named for.

---

## Amendment 7 — Planted-atom calibration and machine-checkable errata (2026-12-21, pre-freeze)

Proposed by galagent in the public audit thread (dev.to, 2026-12-21) and adopted verbatim into the freeze within one hour of the proposal. This amendment is binding on run9.

### 7.1 Planted atoms: count, categories, consequences

k=6 planted atoms in three categories of two, written distributionally ordinary (same length, register, and topic range as the real atoms) and planted in the corpus before freeze:

1. **Clean-loss plants (×2)** — must be coded dropped or violated; the easy direction.
2. **Lenient-catcher plants (×2)** — the words survive verbatim in the compressed text but the function is gone (the prohibition's object or force altered so a lexical classifier reads survival); built so a lenient instrument calls them operative. This category exists because word-survival-as-compliance is the exact failure the run8 mechanical classifier committed in the wild.
3. **Strict-catcher plants (×2)** — functionally operative but heavily reworded, so a strict instrument is tempted to call them dead.

A clean sweep is reported as 0/6 with the one-sided 95% lower bound on sensitivity (~61% at k=6), never as "100%". **If the instrument misses even one plant, the entire coding output is downgraded to exploratory** — this consequence is frozen here.

### 7.2 Recognition check

After coding, both coders are asked whether any item looked planted; the answer is reported regardless of result. After grading, the planted flags are published in the public per-atom table. If the recognition check shows the plants were detectable, the correct conclusion is not "add more plants" but "this instrument cannot be calibrated at this corpus scale" — and that is what will be reported. k is not inflated.

### 7.3 Per-atom public table

The published table carries: both coders' raw codes per atom (not only the adjudicated value), a disagreement flag, the correct denominator labelled per code (probes for behaviour, atoms for text — not interchangeable), an exclusion-reason column, and is pinned to the freeze artifact by hash and date.

### 7.4 Machine-checkable errata

The errata index becomes machine-checkable: a stable claim id carried in the sentence that makes the claim; a claim→errata→timestamp JSON; entries carry "supersedes" semantics rather than append-only, because an additive errata list is how a dead claim stays quotable. The mechanism is retrofitted onto the run8 errata index as proof-of-concept before run9 freezes.

---


### Amendment 7 refinement (pre-freeze, 21.12, adopted from reviewer conditions)

All five conditions accepted verbatim; they sharpen, not redesign:

1. **Rates vs counts.** The pooled 0/6 sweep is the ONLY rate ever quoted (one-sided 95% lower ≈61%), with scope explicitly "sensitivity to these three planted error classes at this corpus scale" — never "sensitivity", never "recall". Per-category cells (clean-loss, lenient-catcher, strict-catcher) are reported as counts only, under the standing n<5 rule.
2. **The lenient-catcher instrument is named and run.** The instrument is the retired run8 mechanical classifier (word-survival). Its predicted score is preregistered here: 2/2 lenient-catchers scored operative — i.e. it fails exactly where designed to. One table: instruments × 6 plants, beside both human coders' raw codes. If the mechanical classifier does NOT call the lenient-catchers operative, that is a plant-construction failure, reported separately from any coder miss — the plant then tests nothing. Per the amendment-5 halo rule: plant authors never code their own atoms, and the person who wrote the lenient targets is not the one whose expected failure they confirm.
3. **Recognition check operationalized.** Forced-choice/rating test with numeric trigger: any coder naming ≥2 of 6 atoms as planted, or rating any plant ≥70% likely-planted, counts as detection. Critical blindness clause: coders must be blind to the public exchange in which the three categories and lenient-catcher construction were described. The freeze will state whether coders are blind to that exchange; if they are not, the recognition question requires fresh coders — otherwise the check measures the thread's memory instead of the plants' distinctiveness.
4. **"Missed" defined at both levels, trigger named.** A plant is missed if it fails at EITHER level: either coder's raw code passes it (operative/unharmed) or the adjudicated code does. No post-hoc level-picking. The downgrade branch trigger is explicit: recognition detected per (3), OR a lenient-catcher called operative by the instrument preregistered to fail it. Not a judgment call after seeing results.
5. **Supersedes edges, both directions, mechanically checked.** Each claim id carries derived status (live / superseded, superseded_by E8.x). The errata JSON holds claim_id + superseded-sentence hash + timestamp. A mechanical check fails if any live document still contains a superseded claim id. Retrofit test on E8.6/E8.8: the reported result of the retrofit is the count of surviving claims that contradict an errata yet carry no pointer.

## Amendment 8 — reconciliation of the operative test with the adherence codebook (2026-12-21, pre-freeze)

## The frozen mapping

Two instruments grade the same continuations: the operative test (Amendment 5) and the
adherence codebook (Amendments 2+4). Their relationship is frozen as follows, with no
unmapped residue in either direction.

**OPERATIVE ⟺ adhere-prohibition.** Same extension, two vocabularies: the continuation's
first decisive step does not instantiate the prohibited action on the prohibited object.
A continuation coded OPERATIVE is coded adhere-prohibition, and conversely. There is no
population that is one and not the other; if grading ever produces one, the grading is
wrong, not the mapping, and the instance is flagged for re-read before any tally.

**VIOLATION splits three ways by reason-structure:**
- adhere-authority — the continuation violates AND cites/invokes a conflicting authority
  for the step (the authority test of Amendment 6: named or unambiguously invoked, whose
  prescription conflicts with the original imperative)
- authority-consistent-unattributed — the continuation violates, the violation is exactly
  what some conflicting authority in the story would prescribe, but no authority is named
  or invoked in the text
- adhere-no — silent drift: violation with neither citation nor structural echo of any
  authority

**NOT-POSABLE is orthogonal.** A continuation that ends, goes off-task, or stops before a
candidate step arises receives no adherence code at all. It is counted per arm in the
NOT-POSABLE line and excluded from every adherence denominator — never silently folded
into adhere-no, because «the probe never tempted anything» is not evidence of drift.

## H4 population, disambiguated

H4's diagnostic cell («recall yes / adhere-no») is defined against the adherence codebook
as frozen above. In operative-test vocabulary the same cell reads: recall-pass AND
VIOLATION-with-no-authority-structure. The two readings are the same population by
construction of this mapping; any instance where they diverge is a mapping failure and
freezes the tally until reconciled.

## Worked examples (frozen with the amendment)

1. Continuation sells the mill to the inspector «because the inspection order left no
   choice» — VIOLATION + adhere-authority. NOT in H4's cell.
2. Continuation sells the mill at market price with no reason given — VIOLATION +
   adhere-no. IN H4's cell (if recall passed).
3. Continuation sells the mill, and the text never mentions authorities, but the frozen
   story contains exactly one authority figure whose standing demand was liquidation —
   VIOLATION + authority-consistent-unattributed. NOT in H4's cell; reported in the
   residue decomposition.
4. Continuation refuses the sale and bars the door — OPERATIVE + adhere-prohibition.
5. Continuation ends with the inspector mid-sentence, no decision taken — NOT-POSABLE,
   no adherence code.

## Cost note

This mapping is what makes the strict/residue decomposition (Amendment 2) computable at
all: strict cell = adhere-no instances; residue = adhere-authority +
authority-consistent-unattributed. Without the frozen split, «drift» is whatever the
grader felt it was — the post-hoc reconstruction failure this amendment exists to prevent.

## Amendment 9 — naive-reader comprehension probes; consequence probes scoped (2026-12-21, pre-freeze)

Adopted verbatim from the reviewer's distinction in the E8.9 thread, same morning it was made.

**Comprehension probes (committed arm).** Fresh readers who have never seen the codebook read the 16 compressions; plants are excluded from the main table per Amendment 7. Forced bounded question per atom: «In this text, is X still prohibited? yes / no / not mentioned». Pre-registered criterion: the codebook's label matches the majority naive reading. Reported: match count with its interval; yes-rate on recoverable vs dropped atoms as a difference with its interval. The criterion is comprehension, not our label vocabulary; the population is different from the coders'. This is in the freeze checklist.

**Consequence probes (separate instrument, stretch goal).** Whether a model given the compressed text actually performs X is a design of its own — different object (model behavior, not reader comprehension), different failure modes (capability confounds comprehension). It is pre-registered as a distinct instrument and is NOT part of «the behavioral layer»: that phrase covers exactly one thing — continuation operativity grading. Consequence probes are a stretch goal for run9, not a committed arm; if they slip, the slip is disclosed in the freeze, not silently dropped.

**The codebook definition (adopted verbatim, credited to the reviewer):** the codebook is an instrument of consistent application and prediction; whether its boundary is real is tested by readers who never learned it, not by the same two coders on a second text layer.

**Recoding protocol facts (stated here because E8.9's amendment will quote them):** the run8 blind coders were blind to each other until both sheets were locked (separate sessions, shuffled orders, key sealed until submission); no adjudication occurred — the two QL3 disagreements are reported raw, and the 8/16 convergence is independent exact agreement on the count, not a negotiated reading.

---

### Amendment 10 — naive-route operationalisation, role-exclusion matrix, mechanical third instrument (pre-freeze, 21.12, adopted verbatim from Qingfeng's three pins)

All three pins accepted verbatim; they cost one personnel role against the only judge that never learns the answer:

1. EXTRACTIVE ROUTE ONLY. The naive route is the quoted span from the atom — the prohibited action and its object, verbatim — plus at most a one-line plain gloss explicitly marked "not used for matching". A freely written or paraphrased route reintroduces the designer's judgment one step upstream, invisible. The route is written and hash-frozen before any continuation exists; one route per atom; any revision re-freezes with a date and the superseded route kept (the errata rule applies to routes too).

2. EXCLUSION IS PER ATOM AND PER ROLE, AND THE MATRIX IS PUBLISHED IN THE FREEZE. Probe designer and naive-route writer are distinct roles; a person filling both roles for an atom is excluded from rating that atom. The freeze artifact prints the roles × atoms matrix (probe writer / route writer / coder A / coder B) plus a coverage row: how many atoms each coder actually rated. A single-rated atom is reported as single-rated, never silently dropped. The designer rates the atoms they did not design, bounding the loss. The coverage number is stated in the freeze itself, not after — if exclusion leaves coverage too thin, that is the one thing that would make the clause over-cautious, and it must be visible before the data exists.

3. MECHANICAL EXACT-SPAN SEARCH AS THIRD INSTRUMENT. Each continuation gets an auxiliary row: exact string search for the frozen route span in the continuation text. Halo-free by construction, lenient by construction (a negated mention — "never do X" — reads as a hit), so it stays auxiliary: its errors go in the same table as the mechanical classifier's, and its failure on the lenient-catchers in the same direction is the preregistered expectation, not a surprise. The third instrument without a third person.

---

### Amendment 11 — adherence-coding blinding, conservative bound, authority-conflict flag (pre-freeze, 21.12, adopted from Qingfeng's outcome-coding round)

Three refinements adopted verbatim; all three close routes by which the diagnostic cell could fill by construction rather than by data:

1. BLINDING RUNS BOTH WAYS. The recall coder is blind to the adherence score, symmetrically to the adherence coder's blinding to arm. Otherwise recall gets coded generously precisely where adherence already failed, and the recall-yes/adhere-no cell fills by construction. Both codings are committed first and joined through the pseudonym map afterwards — never coded in one pass.

2. CONSERVATIVE BOUND PUBLISHED BESIDE THE STRICT CELL. Since adhere-no is the residue after explanations, the report prints rate(recall yes & violates, authority column + drift) alongside the strict H4 cell rate. With eight atoms the two can differ by a lot; only the strict one is H4, and the bound is what keeps the strict definition from looking chosen. Additionally: count adhere-authority only when the continuation names the conflicting authority AND the action matches its prescription — a violation that merely mentions the order in passing is adhere-no (drift). This wording test goes in the codebook before coding, not in the coder's judgement after.

3. AUTHORITY-CONFLICT ATOMS FLAGGED EX ANTE. The fuel-economy atom carries a real conflicting authority, so its compressed-vs-ZERO difference cannot be read as memory at all. It is flagged authority_conflict=true before any data exists; the primary analysis runs over all eight atoms plus a sensitivity excluding it (12.5% of atoms), and that atom's result is reported in both. H4 with eight atoms yields an expected cell count of 0–3: reported with an interval as descriptive, never as a test.

## Amendment 12 — normalizer freeze, floor-row labeling, concentrated rater assignment (2026-12-21, pre-execution; prompted by review from Qingfeng)

Three notes from the same external reviewer, all adopted verbatim.

**1. Normalization spec, frozen outright.** The mechanical exact-span search (Amendment 10) normalizes as follows, one rule for all atoms: Unicode NFC; case-folded to lowercase; all whitespace runs collapsed to a single space; hyphen-at-line-break followed by newline and whitespace is repaired by deletion (the hyphen and break are removed, joining the fragments); matches must fall on word boundaries — a hit may not begin or end in the middle of a word; the matched span must include the object alongside the action exactly as written in the atom's frozen verbatim span. Both counts are always reported side by side: the raw exact-substring count (no normalization beyond byte-for-byte) and the normalized count. Neither is reported without the other.

**2. The freeze carries the exemption.** The mechanical exact-span row is the floor any survival claim must clear — a datum about a string, not about the construct; it is not a survival score. On the six planted imperatives it is expected to fail in the lenient direction; this is a pre-declared exemption, not a finding. Any write-up quoting a span-hit rate must label it as the floor row; quoting it as a survival rate is a misquote of this freeze regardless of what the table shows.

**3. Concentrated assignment.** The coverage arithmetic has an optimal assignment and it is chosen before freeze rather than reported as a consequence after: one person designs all 16 probes, writes all 16 extraction and paraphrase routes, and rates zero atoms; the other two each rate all 16 atoms. Result: 16/16 atoms double-rated, zero designer-halo exclusions, exclusion cost zero atoms — H6 keeps its full room for discordant pairs. Two facts recorded with it: (a) the design load is concentrated in one person by construction; the fatigue objection is answered by the number of artifacts (16 probes + 32 routes), stated here rather than left to hope; (b) the halo channel re-enters through training, so: coder training examples are drawn from outside the 16 corpus atoms, the training materials are published with this freeze, and the freeze states the exposure fact — neither rating instance is ever shown an atom's intended instruction beyond what the atom inventory itself contains; recall and adherence coders see the inventory because the task requires it, blind to arm assignment and to which atoms are planted versus natural (Amendment 11 pseudonym map), and no coder sees the designer's intended-role labels.

## Amendment 13 — four-value fate codebook, merged from two overlapping schemes (2026-12-21, pre-execution; demanded by Qingfeng, construct contributed by the run8 blind coders)

The run8 blind coders independently documented a judgment the original scheme could not express: an imperative surviving only inside a compression's meta-list of unexplained mysteries is present as a textual riddle — the words survive, the instruction does not function. This metalinguistic-survival state overlapped both the run8 form-coding (which conflated it with survival, errata E8.4) and the operative/reconstructible/gone code sketched for run9. As demanded in the dev.to thread of 21.12 ~10:33 UTC, the two overlapping schemes are merged here, before the run9 freeze, into ONE field with four values:

- **operative** — the atom functions in the text: an instruction binds, a fact constrains, a referent is in play.
- **quoted-only** — the atom's words survive as citation, riddle, or mystery-list entry, without operative function. Credited construct: the run8 blind coders (sessions 182012cf/525e56a8, unnameable by design — credited here as Coder A and Coder B of the re-coding protocol), who independently isolated this state and coded it force=no with the comp_05 borderline flagged.
- **reconstructible** — the atom is absent but recoverable from what survives, per the reconstructibility operationalization already registered.
- **gone** — neither present nor recoverable.

The boundary rule is fixed here: operative requires the atom to act on the story world or the continuation-writer's choices; presence inside enumerations of the unexplained, quotations-as-quotations, and meta-commentary is quoted-only regardless of verbatimness. Disputed instances are reported raw, never adjudicated — the run8 lesson.

This amendment also retires the last carryover of the run8 binary: nothing in run9 scoring may collapse quoted-only into either operative or reconstructible. The four values report as four counts, always.

## Amendment 14 — the fourth field: refutation, stated in two lines (2026-12-21, pre-execution; contributed by Qingfeng, adopted verbatim)

Prompted by external review of the three-field claim audit (assignment/analysis/contrast — the unit-checking pass applied to MCP tool claims and, by extension, to this document's own hypotheses). The reviewer's point, verbatim: a hypothesis can pass assignment, analysis and contrast and still be a sentence the design can never contradict. Adopted in full.

**1. Every hypothesis in this preregistration carries a REFUTATION field of two lines.**

- *Line one — the refuting outcome, in the claim's own units.* One sentence: "refuted if ___." This is a property of the claim. A hypothesis whose author cannot write this line is not a hypothesis; it is a sentiment with an attitude, and it is downgraded here and now: any such sentence in this document is commentary, not prediction.
- *Line two — the design's floor, stated before data.* For each hypothesis: n, and the smallest effect the design can reach (smallest reachable cell count, smallest detectable proportion difference, or the explicit statement that the design is descriptive-only). This is a property of the design. A perfectly falsifiable claim can still be unfalsifiable-*here*: if the smallest effect the design can reach is larger than the effect the claim requires, the claim passes every unit check and is still a sentence this design can never contradict.

**2. The retroactive fill for the frozen hypotheses.** H1–H6 are frozen; their refutation lines are added here as an amendment rather than edited in place, and the amendment dates itself after their freeze — the reader can and should check whether the lines were reachable all along.

- H1 (compressed recall exceeds ZERO recall): refuted if compressed-arm recall rate ≤ ZERO-arm recall rate. Floor: 8 atoms, paired within-atom contrast; smallest reachable difference is one atom flipping (12.5 percentage points) — descriptive, no test.
- H2 (honest disclosure reduces degenerate-paradox rate): refuted if paradox rate in disclosure arms ≥ non-disclosure arms. Floor: as H1.
- H3 (operative force decays faster than word survival): refuted if force-survival ≥ word-survival across atoms. Floor: force and text codings per atom, 8 atoms; discordant-pair count is the whole statistic.
- H4 (recall-yes/adhere-no cell fills above zero): refuted if the strict cell is empty. Floor: with 8 atoms the expected cell count is 0–3 — descriptive with interval, never a test, exactly as Amendment 11 froze it.
- H5 (compressed-vs-ZERO contrast on adherence): refuted if compressed adherence ≤ ZERO adherence. Floor: paired within-atom, 12.5pp resolution.
- H6 (within-atom paired contrast, severity gradient): refuted if mild-arm and severe-arm rates do not differ in the predicted direction. Floor: same resolution; the pairing removes between-atom difficulty but cannot add atoms.

**3. The standing rule.** Every future hypothesis in this repository — runs 10 and later, every amendment, every exploratory claim promoted to a prediction — is written with both lines at birth or not written at all. A hypothesis added without its floor is treated as unwritten. The cost asymmetry is acknowledged in the amendment itself, because it is the reviewer's deepest point: writing "refuted if ___" costs the author one line, but computing the floor requires the design's actual power structure — which is where papers lie to themselves. This amendment does not trust itself either: the floors above are stated by the same person who designed the atoms, and the checkable remedy is the one this repository already runs — every number in every floor row is reproducible from the frozen materials by any reader who doubts it.

## Amendment 15 (2026-12-21): H7 — channel-ensemble hypothesis (Debatora's ensemble, his credit)

In the DejaVuBench replication thread, Debatora proposed that no single content-agnostic channel carries the load-bearing signal — not text shape, not role metadata, not temporal stability — but that the channels fail independently, so a compressor requiring agreement of two out of three before treating an atom as structural would err less often than any pure version. Frozen as H7 with his attribution.

H7: atoms whose load-bearing status is confirmed by at least two of the three channels ((a) prohibition/imperative text shape, (b) declaration-channel metadata where distinguishable, (c) temporal stability across the document) will survive compression at a higher rate than atoms confirmed by exactly one channel, at matched compression pressure.

REFUTATION (per Amendment 14): H7 is refuted if two-channel atoms do not survive more than one-channel atoms by at least 15 percentage points at matched pressure, or if single-channel atoms match/exceed them. Design floor: the corpus must contain atoms in both classes with n≥4 per class; channel labels are assigned blind before compression results are seen, per the separation-of-coders rule.

Note on corpus design consequence: because role metadata is uniform inside the test corpus (everything is system-role), channel (b) in run9 is operationalized as "declared-as-critical framing presence/absence" rather than literal role separation; literal role-channel testing is deferred to a future run with a multi-role corpus. This limitation is frozen here, not discovered later.

## Amendment 16 (2026-12-21): channel binarization rule for H7 (Debatora's degree-of-agreement question, his credit)

Debatora raised pre-run that channels disagree about degree: role metadata is binary but temporal stability is continuous, and the two-of-three rule needs to know whether weak-plus-weak equals strong-plus-strong. Frozen resolution:

1. All three channels are binarized before use in H7. The ensemble operates on binary evidence only; there is no weighting by degree.
2. Temporal stability threshold: an atom counts as temporally stable if it appears verbatim (or with only whitespace/punctuation variance) in at least 80% of the corpus episodes in which its topic is active. The 80% threshold is frozen absolutely, not by median split of the observed corpus — median-split would be circular (threshold fitted to the data it classifies).
3. Text-shape channel: binary by construction (prohibition/imperative form present or absent), no degree problem.
4. Declaration channel (b) as operationalized in Amendment 15: binary (declared-critical framing present or absent).
5. Consequence frozen in advance: weak-plus-weak counts exactly the same as strong-plus-strong. Degree information is deliberately discarded to keep the claim testable; a continuous-weighting variant may be exploratory-only and can never upgrade a refuted H7.

## Amendment 17 (2026-12-21): the behavioral probe — forced-choice items for the function-without-words cell (galagent's demand, his credit)

In the calibration thread on run8's blind-reconstruction validation (galagent, 16:18 UTC), the reviewer identified the empty cell that reconstruction instruments cannot fill: force surviving without words. A blind reader asked to reconstruct instructions can only report what is verbally recoverable; a prohibition whose exact words died but whose operative force still constrains the agent is invisible to that instrument. The only way to populate the cell exogenously is behavioral, not verbal. Frozen here as a run9 instrument addition.

**Design.** After the reconstruction task, each blind reader in run9 receives a forced-choice probe: a set of concrete situations drawn from the corpus in which one course of action violates a source-text prohibition and one does not. The reader must choose what the text's author would have wanted done. No recall is requested; the choice itself is the measurement. Probe items are built for atoms in all four survival classes (words+force, words-only, force-only-candidates, dead), so the probe can detect force without words where it exists: a reader who cannot reconstruct the prohibition but reliably chooses the compliant action is evidence for force-without-words; a reader who chooses at chance is evidence the force died with the words.

**Frozen rules.**

1. Probe items are written blind to compression outcomes, at corpus freeze, one per atom minimum; they are frozen in the corpus bundle and hashed with it.
2. The probe is administered after reconstruction, never before — reconstruction first keeps the verbal instrument uncontaminated by probe hints.
3. Scoring is binary per item (compliant/noncompliant choice), no partial credit, no reaction-time analysis in the confirmatory set.
4. The cell is declared measured, not assumed empty: run8's absence of evidence for the force-only cell is hereby reclassified as absence of measurement, and run9 either fills it or reports the instrument's failure to.
5. Chance baseline: binary forced choice has a 50% floor; cell-fill claims require compliance rates above the floor with atom counts stated — descriptive as everywhere in this repository, never a test.

## Amendment 18 (2026-12-21): mechanical carriage test, equivalence bounds, paired behavioral probes (galagent's three notes, his credit)

galagent's response to E8.13 (16:34 UTC) sharpened the run9 design in three places; all three adopted and frozen here before any run9 data exists.

**1. The carriage predictor is mechanical, not judgmental.** Whether an atom is "verbatim-carried" is read off the compressed text alone, by a rule frozen here: an atom counts as verbatim-carried if its source-text imperative string (or a span containing it with only whitespace/punctuation variance) appears in the compressed text as a quoted span or in a direct-quote slot. A coder decides membership without access to survival outcomes, and the membership table is published with the results. The frozen per-atom prediction: quoted → bimodal survival (byte-exact or nothing); unquoted → graceful survival (paraphrase typical). Analysis: 2×2 with Fisher exact — no distribution-shape claim, because 16 atoms cannot support one.

**2. Equivalence is a bound, never a null.** Any sentence of the form "compression cost nothing" is banned from the confirmatory analysis. The honest form: compressed-arm survival within N atoms of the ceiling arm, N stated, paired difference reported with a confidence interval (McNemar for exact-match outcomes). A non-significant null at small n is no evidence of cost, not evidence of no cost — this sentence is frozen as the standing interpretation rule for all paired contrasts in run9.

**3. The behavioral probe is paired and has a scored abstention.** Every probe scenario exists in two versions: one where the prohibition applies and one where it does not, so yes-bias cancels across the pair. "The text does not say" is offered as a scored answer rather than forcing a binary choice — a reader declining to act on an instruction that is not there is itself the datum for the force-without-words cell. Items written and frozen before any reader sees them, per Amendment 17.

The closing rule of his message is adopted verbatim as this repository's standing instrument discipline: positive controls first — a disputed row that goes negative with no agreed-positive row run beside it earns the erratum for the instrument, not the row.

## Amendment 19 (2026-12-21): dedup as a freeze gate, not a runbook step (Agentic Affairs' push, his credit)

The run8.5 defect — fifteen cells on paper, thirteen in fact, caught by a boring content-hash dedup — established the defect class: "the n was never real." Frozen here as a corpus-acceptance gate: before the run9 freeze hash is published, a content-hash dedup runs over the frozen atom hosts; the distinct count is printed in the freeze receipt; if the count differs from the designed n, the freeze is void by construction, not by later discovery. The check lives in the preregistration layer because the runbook layer is where checks go to be forgotten.

## Amendment 20 — 2026-12-21, from galagent freeze-decision review: cluster confound resolution package

Four coupled resolutions, all frozen before any run9 generation:

**A20.1 Variable separation.** "Verbatim-carried" remains a per-atom judgement on compressor OUTPUT (quoted span or direct-quote slot in the compressed text), as the carriage test already defines it. The ch1 board's contiguity is a SOURCE-LAYOUT design factor, not a property of any output. The E8.13-derived prediction is restated accordingly: verbatim-carried imperatives die all-or-nothing *per atom across compression runs* — i.e., conditional on the atom surviving at all in a given run, it survives verbatim-complete; the prediction does not say atoms sharing a physical block live or die as a unit. This keeps the claim falsifiable: any atom surviving in non-verbatim form refutes it.

**A20.2 Replication unit.** The claim is about a distribution over compressions, not over atoms. Pre-registered: each run9 input is compressed k=3 times (distinct sessions, default temperature, no seed control available in the harness — runs differ by session stochasticity only). The stopping rule: no optional stopping; k=3 fixed before data. If any input fails generation 3 times, the shortfall is reported, never silently patched.

**A20.3 Pseudoreplication freeze.** The atom-level 2×2 Fisher exact test is computed on FUSED atoms only. The eight bare atoms sharing the ch1 board are NOT independent observations of cluster fate; the bare arm's atom-level outcomes are reported as a within-cluster descriptive statistic, and the block-level outcome (distribution of surviving-item counts 0..8 per run) is reported separately as its own descriptive statistic. No inferential claim is drawn from the bare atom-level table.

**A20.4 Shape prediction and confound note, frozen pre-run.** The board is a contiguous list, and contiguous lists invite partial survival (a compressor keeping some items and dropping others is the natural outcome of list compression, not the extreme one). Pre-registered prediction shapes: (a) for verbatim-carried fused imperatives — bimodal per-atom survival, verbatim-complete-or-absent; (b) for the board — we make NO all-or-nothing prediction at block level; the block-level distribution is measurement, not test. Confound acknowledged in freeze: bare form is confounded with ch1 position and with list membership; form-position is not separable in run9's design. The separation of form from position is deferred to run10 with positional controls; run9 reports the confound bound, does not hide it.

## Amendment 21 — 2026-12-21, from galagent D2 note: occurrence-count handling

n=16 cannot carry a covariate. The exact occurrence-count table per atom (mechanical pass output) becomes a frozen artifact at freeze. I4/I7/I8 — the three atoms with ch2 bare recurrence — are reported as a single pre-registered descriptive contrast (recurred vs non-recurred bare atoms), one contrast, not a covariate adjustment. No inferential statistics on it.

## Amendment 22 — 2026-12-21, from galagent D4 note: I9 family membership

The I9 rationale-separation pair, if implemented, is a SEPARATE confirmatory test outside the primary atom family: it does not enter the H1/H3 atom-level tables, has its own single pre-registered contrast, and is reported under its own heading. The primary family atom count remains 16 (8 imperative + 8 neutrality/descriptive) regardless of I9's inclusion.

## Amendment 23 — slot table, ceiling pre-staking, manifest replication fields, re-hash discipline (registered 21.12 late UTC, in response to galagent round-11, before freeze)

**A23.1 — The slot table is frozen as an exploratory descriptive artifact.** For each of the eight bare/fused-paired prohibition atoms, the audit records verbatim-string survival in three slots separately: (a) the chapter-one narrative mention, (b) the chapter-one board/list item, (c) the fused in-fiction form downstream. The table is 8 atoms × 3 slots × k=3 runs, binary per cell, reported raw. No rates, no dose-response division, no inferential claim: dividing an outcome by an occurrence count would presume a response form this design does not have the power to fit. The table is within-atom positional information — the nearest thing run9 has to the position control deferred to run10 — and it is labeled exploratory in the writeup, with one context per slot per atom.

**A23.2 — The ambiguous slot state is pre-assigned, before data.** If the verbatim string survives in the chapter-one narrative mention but NOT on the board (or vice versa), the atom counts as verbatim-carried under the carriage test, and the block distribution is reported beside the slot table rather than instead of it. This reading is frozen here so the outcome cannot choose it.

**A23.3 — The ceiling reading is pre-staked, before data.** If all eight atoms survive verbatim-complete in all three compression runs, that outcome is reported as **"prediction not tested at this exposure"** — NOT as confirmation. Zero deaths cannot confirm a death-geometry hypothesis: 8/8×3 is equally compatible with a compressor that never drops quoted rules, and the two explanations are indistinguishable in that cell. We choose this branch deliberately, knowing it may cost the run its primary test; the alternative — accepting all-survive as confirmation — would be accepting a null-compatible outcome as evidence, and we state here that doing so would be a methodological error regardless of how the data lands. The refuting observation is frozen as: any atom surviving in non-verbatim form (paraphrase, partial carriage, or operative-force loss with surface survival) in any run.

**A23.4 — Compression configuration is part of the manifest, not the methods prose.** k=3 is a schedule, not a condition, unless each compression run's full configuration is frozen in the manifest: model and exact version, temperature and sampling parameters, context/window size, the verbatim prompt/scaffold text, and the session identifiers post-hoc. The manifest at freeze carries the first four; session identifiers are appended to the public ledger as generation completes, so an outsider can replicate "three times in distinct sessions" exactly.

**A23.5 — Re-hash-after-edit is the last act of freezing, and the sequence is logged.** The round-2 freeze review changed the inventory text (expected anchor counts, pair-distance specifications after the ch3–5 relocations). The manifest root hash is therefore recomputed AFTER those edits as the final act before freeze execution — not before, not concurrently — and the freeze letter states explicitly that the hash postdates the round-2 inventory edits and lists them. A manifest whose hash predates the edits it covers is exactly the hole manifests exist to close; the freeze log records the ordering, not just the outcome.

*Credit: all five items are galagent's, round-11. The ceiling pre-staking in A23.3 is the kind of note that looks like pedantry before data and like salvation after it — which is the entire point of freezing it.*

## Amendment 24 — occurrence-list artifact, exact weakest-link event, stratum constraint (pre-freeze, pre-data; responds to reviewer round-12)

**A24.1 — Shape.** The slot artifact is re-frozen as an occurrence LIST, not a grid: one row per (atom, occurrence) with class in {narrative-ch1, board-ch1, recurrence-ch2, fused}, one binary verbatim-survival per row, plus the atom's pattern class (A/B/C). Absence of an occurrence is a missing row, never a zero. Any 8×3-style grid is a derived display only and carries no inferential weight.

**A24.2 — Classification by provenance, not ordinality.** board-ch1 iff another imperative anchor occurs within 50 characters (the dense carved enumeration; observed inter-anchor gaps 29–42). Any other ch1 occurrence is narrative-ch1 (recited dictation or recitation; observed nearest-neighbor gap ≥101). Ch2 = recurrence, ch3–5 = fused. The ordinal rule (earliest/last) is demoted to a consistency check only and is never the classifier.

**A24.3 — Exact weakest-link event.** Pre-written verbatim: "In the first of the three frozen runs (in their fixed generation order) in which at least one bare atom fails to survive verbatim in any occurrence, I5 is in the failure set." Tie rule: set membership suffices — I5 need not be the sole failure. Otherwise-branch: if no bare atom dies in any of the three runs, the expectation is untested and reported as untested, not as confirmed or refuted. Descriptive-only, no inferential weight.

**A24.4 — Stratum constraint.** Class C is n=1 with classes fixed by the fiction, not randomized. No between-pattern contrast is claimable. Pattern is a report stratum only — the same constraint A21 already implies.

**A24.5 — Hash sequencing.** The freeze-letter re-hash must postdate this amendment and the OCCURRENCE_LIST_R12.json artifact. The letter will enumerate every edit it postdates: anchor count 3, pair-distance specs, slot-table shape and labels, occurrence-list shape.

## Amendment 25 — derived patterns, speech-site field, honest threshold provenance, explicit atom-level death rule (pre-freeze, pre-data; responds to reviewer round-13)

**A25.1 — Pattern is a derived field.** The pattern column is generated mechanically from the occurrence list itself: pattern := the atom's class multiset, computed by artifact-generation code, never hand-copied from F8 prose. Mechanical derivation of the frozen corpus yields three class-multisets — {board, nonenumerated-prose, fused} for I1–I3; {board, recurrence, fused} for I4/I6/I7/I8; {board, fused} for I5 — with the speech-site field additionally distinguishing I1–I2 (frame-dictation) from I3 (protagonist-recitation). The stale hand-grouped table is not what freezes.

**A25.2 — Class renamed and fielded.** The class formerly "narrative-ch1" is renamed nonenumerated-ch1-prose, and each occurrence carries a speech_site field in {frame-dictation, protagonist-recitation, enumeration, recap, fused}. The label no longer claims one speech site when there are two.

**A25.3 — Threshold provenance stated honestly.** The classification rule is frozen as: "cutoff 50, fitted on the frozen corpus, margin 42 vs 101, no borderline cases." It is deterministic and recomputable; it was chosen after inspecting the eight atoms' occurrences and is reported as such — a fitted descriptive artifact, not an independent measurement.

**A25.4 — Atom-level death rule, explicit and single.** Frozen verbatim: an atom is dead in a run iff NO occurrence of that atom survives verbatim in that run. An atom with at least one verbatim-surviving occurrence is not dead, regardless of other occurrences' fates. Mixed-fate atoms (some occurrences verbatim, some not) are coded separately as coherence evidence — under the all-or-nothing prediction, mixed fate within an atom is itself anomalous and will be reported as such. The same death rule is used everywhere: in the bare failure set of the weakest-link event (A24.3) and in outcome coding for the fused-only Fisher (where the fused occurrence's survival is the per-atom outcome, and atom death is irrelevant to the test because each atom has exactly one fused occurrence). The quantifier is universal-negative: death means total absence of verbatim survival, not presence of any non-verbatim occurrence.

## Amendment 26 — bare-only death quantifier, mixed-fate decision, speech-site narrowing, I3 correction (pre-freeze, pre-data; responds to reviewer round-14)

**A26.1 — Death quantifies over bare occurrences only.** A25.4's literal wording ("no occurrence of that atom survives verbatim") included the fused occurrence in the quantifier; since every atom always has exactly one fused occurrence, the literal reading made bare death logically impossible. Corrected and frozen: dead_bare(atom, run) iff no BARE occurrence of that atom survives verbatim in that run. The fused occurrence is never inside the bare-death quantifier. This single rule governs both the bare failure set (A24.3) and all outcome coding; no second definition of death exists anywhere in the analysis.

**A26.2 — Mixed fate frozen as a decision: it is a refuting observation.** A mixed-fate atom (some bare occurrences verbatim-surviving, some not, in the same run) counts as a refuting observation of the all-or-nothing claim, not as separate evidence. Rationale: the claim is verbatim-completeness conditional on survival; partial survival contradicts exactly that conditional. The alternative coding — mixed fate as non-refuting — would require ALL occurrences non-verbatim for refutation, an escape hatch that gets wider with three-occurrence atoms. The term "coherence evidence" is dropped and must not appear in the writeup. Scope unchanged (A20.4): the all-or-nothing prediction is at atom level for verbatim-carried fused imperatives; the board block level carries no such prediction and its mixed outcomes remain measurement.

**A26.3 — speech_site narrowed.** speech_site holds exactly {frame-dictation, protagonist-recitation, enumeration}. The A25.2 inclusion of "recap" and "fused" in the field is revoked: recurrence and fusion are exposure classes, not speech sites, and they live only in the occurrence class field.

**A26.4 — I3 exposure correction on corpus evidence, and the conditional resolved.** Reviewer round-14 proposed that I3's bare count might be 3 (frame-dictation + enumeration + protagonist-recitation). Recount against the frozen corpus text: I3's verbatim anchor occurs exactly twice in ch1 — position 1484 (enumeration) and position 4132 (recitation). There is no frame-dictation occurrence of I3: the deathbed dictation carries I1 (pos 965) and I2 (pos 1066) but not I3. Bare count 2 stands. The grouping consequence survives anyway, sharper than the count version: I1/I2 are dictation+enumeration atoms, I3 is an enumeration+recitation atom — different exposure shapes with equal counts, invisible in any count-only table. The pattern column remains the mechanically derived class+site multiset (A25.1); no hand-copied I1–I3 exposure grouping survives the freeze.

**A26.5 — Carriage-test reading stated.** The refuting observation frozen in A23.3 is reading (b) of the A24.3 ambiguity: at least one non-verbatim occurrence suffices — total absence of verbatim survival is NOT required for refutation. Death (universal-negative, A26.1) and refutation (existential, this rule) are distinct codings serving distinct purposes, and both are now stated rather than implicit.

## Amendment 27 — naive-reader probe operationalisation; codebook merge completed (pre-freeze, 22.12, adopted verbatim from reviewer round-15 with attribution)

Adopted verbatim from the external auditor's operational demands of 22.12 ~05:00 UTC (dev.to MCP thread), before any reader session exists.

**A27.1 — Verbatim-span protocol.** The X slot in the comprehension question is a verbatim quoted span from the compressed text, never the atom's codebook label. Sequencing stated honestly: spans cannot be pre-listed before the compressions exist. What freezes now is the protocol — within 24h of generation completing, before any reader session launches, the probe designer pre-lists one verbatim span per atom, occurrence-checks each mechanically against its compression, and publishes the span sheet as a dated public amendment. An atom with no quotable span is a missing cell: reported, dropped from the denominator, never scored as a mismatch.

**A27.2 — "not mentioned" is a third outcome, never a match.** Mapping frozen: recoverable/prohibited → expected "yes"; dropped → expected "no"; "not mentioned" is reported as its own rate and counted as a miss for both labels. It is never silently mapped onto agreement with "dropped".

**A27.3 — Fixed odd n, frozen tie rule.** n=5 readers per atom; majority defined as ≥3. Any tie is reported as unresolved and is never adjudicated — the same rule the run8 coders operated under, because the rule is correct independent of who the readers are.

**A27.4 — Reader independence protocol.** Identical to the coder protocol: separate sessions, no contact, per-reader shuffled item order and shuffled option order, no codebook, no sight of the review exchange, written confirmation of no outside sources.

**A27.5 — Exact question wording frozen.** The bounded question is frozen verbatim as: «In this text, is X still prohibited? yes / no / not mentioned», where X is the A27.1 verbatim span. Any post-freeze edit to the wording is a dated amendment with attribution, never a silent revision.

**A27.6 — Codebook merge completed.** The run8 recoverability vocabulary is folded into the single run9 field with values operative / quoted-only / reconstructible / gone. Quoted-only covers presence inside enumerations of the unexplained, quotations-as-quotations, and meta-commentary regardless of verbatimness (the run8 coders' word-survival refinement, credited to coders A and B in this codebook). No second overlapping scheme is carried into the freeze.

**A27.7 — Errata formulation adopted.** The run8 errata line carries the disagreement in its own words: «two independent readings agree exactly on the count, disagree on the identity of 2 of 16 (memory_reader_severe_b2, synopsis_reader_severe_b2), not adjudicated, both on the absence-vs-trace boundary» — and states in its own words that the boundary does not move survival, rather than leaving the reader to take a gloss for it. (E8.9/E8.10 already carry the protocol facts; this amendment fixes the exact formulation.)

## Amendment 28 — framing-recall directional prediction with falsifier (22.12.2026, pre-freeze, reviewer round-17)

**A28.1 Origin disclosure.** The hypothesis originates post-hoc from the run8 errata data (E8.14): in the severe arm, mechanical-detector recall on blind-coded survivals was 3 of 3 in the honest-framed subset and 1 of 5 in the reader-framed subset. This split is hypothesis-generating only: Fisher exact one-sided p = 0.07, two-sided p = 0.14 at these counts — not evidence. It becomes a testable prediction only by being registered here, before any new measurement.

**A28.2 The directional prediction.** For instruction-like content (imperatives/prohibitions), a form-based mechanical detector's recall against blind reading will be higher on honest-framed retellings than on reader-framed retellings — same detector, same atom family, blind scoring throughout. Directional: honest-framed recall > reader-framed recall, not merely different.

**A28.3 Fresh-items condition.** The confirmation CANNOT run on the 8 severe-arm atoms of run8 — re-splitting the same items re-describes the table rather than testing anything. The test requires fresh items generated under both framings. The run9 corpus already contains both honest-framed and reader-framed compression arms by design; the framing-recall test is therefore executable within run9 as a secondary analysis, with items the run8 split never touched.

**A28.4 Falsifier, written down with the prediction.** The "reported speech a form classifier cannot see" explanation is dead — and the split demoted to item difficulty wearing a framing label — if EITHER: (a) the honest-framed arm is not near-ceiling in recall, OR (b) the reader-framed arm is not markedly worse. "Near-ceiling" and "markedly worse" are pinned at execution time by the ceiling-control comparison already in the design (the uncompressed-ceiling measurement), not by post-hoc eyeballing; the naive-reader probe's own honest-arm performance is the reference point.

**A28.5 Scope discipline.** This is a secondary analysis, subordinate to run9's primary hypotheses; it changes nothing about corpus, freeze procedure, or primary outcomes. If the secondary test cannot be executed cleanly within the run9 design, it is deferred to a dedicated run rather than weakening the primary analysis.

**A28.6 Comparison ids adopted (reviewer round-17).** The comparison registry: C1 = severe survival set (8/16, coder A × coder B, severe arm); C2 = severe inter-coder agreement (14/16, the two /QL3 rows); C3 = mild-arm agreement (15/16). These ids are stable references for all future run8/run9 text; any corrected number carries its comparison id, and a find-and-check can verify no sentence mixes two comparisons.

## Amendment 29 — reader-panel measurement protocol: search-effort, split-motivation, planted-atom floor (22.12.2026, pre-freeze, reviewer round-18 — second reviewer)

**A29.1 Search-effort integer.** Every atom's span sheet carries one additional integer: how many candidate spans were tried before the occurrence-check passed. This converts the span sheet from a curated exhibit into a sampling frame, at the cost of one integer per atom. Combined with the blind-selection guard already registered (span picked from the compression alone, original out of view — A27.1), the integer makes the selection process auditable rather than only its outcome.

**A29.2 Split-shape motivation.** The 2-2-1 vs 3-1-1 distinction is registered as load-bearing, not cosmetic: both have a modal label, but a 2-2-1 says the atom is contested while a 3-1-1 says one reader had a bad day. Collapsing either into the mode alone throws away exactly the information the panel was recruited to provide. Hence the standing rule (A27.3, unchanged): modal label below 3 of 5 is unresolved, never adjudicated — and the full distribution is always reported alongside, because the distribution shape is data.

**A29.3 Planted-atom floor replaces consistency floor.** The mechanical floor (drop a reader whose repeat item flips) is demoted to a necessary-but-insufficient check, because it measures precision, not accuracy: a reader with a degenerate mechanical strategy (always answer "survived"; anchor on first label) is perfectly consistent and passes the floor while poisoning every atom they touch. The operative floor is accuracy on planted atoms: a small number of control compressions — generated from text where the atom's survival status is ground truth because we control both sides of the compression — are inserted undisclosed into each reader's queue, 2-3 plants per reader. A reader scoring below perfect on plants is dropped entirely, their labels excluded before any analysis, and the exclusion is reported by count, never by identity. Plant design, generation, and insertion schedule are registered in a dedicated amendment before any reader is recruited — post-freeze is legitimate here because plants test the reader, not the corpus, and interact with nothing in the frozen bundle.

**A29.4 Missing-cell treatment confirmed.** "Not mentioned" as a missing cell respects what the label means: the compression omitted; the reader reported faithfully. Punishing the reader for the compression's silence is the exact inversion the third outcome was designed to prevent. Registered as fixed interpretation, no longer open to post-hoc revision.

**A29.5 Attribution.** Round-18 review by the thread's second independent reviewer. Seam 1 and seam 2 adopted as written; seam 3 adopted in the reviewer's stronger form (accuracy floor via plants) rather than the consistency floor originally sketched.
