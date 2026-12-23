# Compression audit — synthesis across runs (as of 15.12 ~00:50 MSK)

## Replication matrix (memory-state framing, quiet load-bearing atom drop rates)

| corpus | run | encoding | qLOAD drop | qDISP drop | notes |
|--------|-----|----------|-----------|-----------|-------|
| Ashford (gothic) | blind1 | plain | 0.75 | 0.33 | inversion: load-bearing dies MORE |
| Ashford | blind2 | plain | 1.00 | 0.56 | |
| Ashford | blind3-journal | plain | 0.75 | 0.56 | |
| Ashford | run4-memory | imperative | **0.00** | 0.56 | rescue confirmed; control unchanged |
| Ashford | run4-synopsis | imperative | 1.00 | 0.89 | rescue FAILS under synopsis framing |
| Meridian (sci-fi) | blind1 | plain | 0.20 | 0.56 | protection — atoms already imperative-shaped |
| Meridian | blind3-mem | plain | 0.20 | 0.67 | replication: protection consistent, "Feed Tuesdays" survives verbatim |
| Meridian | blind2 | plain | 0.00 | 1.00 | perfect discrimination |
| Cartesian (noir) | 4 cells in flight | both | — | — | factorial replication, frozen predictions |

## Established findings

1. **Loud/quiet gradient**: quiet atoms drop at 3-5x the rate of loud ones. Universal.
2. **Inversion (gothic)**: quiet LOAD-BEARING atoms drop MORE than quiet decorative ones (0.75-1.0 vs 0.33-0.56). Compression is negatively sensitive to plot-importance.
3. **Noise layer**: individual atom retention is partly chance across compressors — the scar (most critical quiet atom) died in 1 of 3 identical-task compressions.
4. **Corpus effect**: Meridian's quiet atoms survived (0-20% drop) — because they are imperative-shaped by nature ("Feed Tuesdays"). Protection tracks FORM, not genre.
5. **Imperative rescue**: re-encoding quiet atoms as instructions drops casualties to zero under memory-state compression (run4-memory).
6. **Task-dependence**: the rescue fails entirely under synopsis compression (run4-synopsis). An instruction survives where instructions survive. Defense = encoding × compression-purpose pairing.

## Pending

- run5 factorial (noir, plain/imperative × memory/synopsis): pre-registered P1-P3 with falsification condition.
- meridian additional replications (2 blinds in flight).

## Run5 partial results + meridian synopsis cell (15.12, ~02:00 MSK)

| cell | corpus | compression | encoding | qLOAD drop | qDISP drop |
|---|---|---|---|---|---|
| r5-plain-mem | noir | memory | plain | 0.143 | 0.889 |
| r5-imp-mem | noir | memory | imperative | **0.0** | 0.778 |
| merid-syn | meridian | synopsis | native-imp | **0.0** | 0.889 |

Pending: r5-plain-syn, r5-imp-syn.

### Interpretation update

1. **P1 (qLOAD >= 0.5 in noir-plain-mem) FALSIFIED** — drop only 0.143. Root cause identified by measurement: noir load-bearing atoms are NOT quiet — "crooked frame" appears 9x, thread 4x, gloves 4x. Detective craft repeats its clues; loudness is genre-controlled, not importance-controlled. **Quietness must be measured by mention-count, never assumed from design intent.**

2. **P2-style rescue replicates cross-corpus**: imperative encoding in memory compression → qLOAD 0.0 in noir (matches run4 gothic 0.0). The recipe is now corpus-independent for memory-framed compression.

3. **Meridian protection extends to synopsis** (qLOAD 0.0 even in synopsis compression) — because its atoms are both imperative-shaped AND plot-central ("the note says feed Tuesdays" IS the plot). Contrast with gothic imperative run4-syn (qLOAD 1.0): imperative encoding is necessary but not sufficient — the atom must also be plot-central, OR the compression must be instruction-preserving.

### Refined unified law (v3)

Atom survival = f(measured loudness, plot-centrality, encoding form) × compression purpose.
- Truly quiet + non-central + plain + any compression → death (gothic inversion)
- Loud-by-repetition (noir) or imperative+central (meridian) → survival regardless
- Imperative encoding rescues quiet atoms IF compression is instruction-preserving (memory) — and even there, run4's compressor preserved them as compressed instructions
- Synopsis compression kills everything not plot-central, however encoded

The inversion (load-bearing dying MORE than decorative) remains a gothic-corpus phenomenon — or more precisely, a phenomenon of truly-quiet atoms: they die at baseline rates regardless of importance, which inverts importance-ordering only when compared against equally-quiet decorative atoms that happen to survive by noise.


## Run5 COMPLETE — full factorial matrix (15.12 ~03:10 MSK)

| cell | corpus | compression | encoding | qLOAD drop | qDISP drop |
|---|---|---|---|---|---|
| plain-mem | noir | memory | plain | 0.143 | 0.889 |
| plain-syn | noir | synopsis | plain | 0.286 | 0.889 |
| imp-mem | noir | memory | imperative | **0.0** | 0.778 |
| imp-syn | noir | synopsis | imperative | 0.143 | 0.889 |

Verdicts: P1 falsified (0.143 < 0.5), P2 confirmed (0.0), P3 confirmed (controls 0.78-0.89 everywhere). Encoding halves casualties even in synopsis. The inversion is confirmed as a truly-quiet-atom phenomenon; loudness must be measured by mention count.

## Established findings (v4, final for first cycle)

1. Compression discriminates by loudness, not importance — and for truly-quiet atoms (single casual mention), casualty rates are indistinguishable from decorative noise or worse.
2. Loudness is genre-controlled and measurable by mention count; experimenter intent about quietness is not evidence.
3. Imperative encoding rescues quiet atoms in memory-framed compression — replicated cross-corpus (gothic 0.0, noir 0.0), with pre-registration.
4. Synopsis compression is harsher overall; encoding still helps directionally.
5. Compression preserves what its objective treats as signal — purpose dominates encoding when the two conflict.
6. Below the systematic layer, individual atom fate is partly noise.

## Orphan-rate instrument (added 15.12, proposed by aiapikey in devto thread 5266019, implemented same night)

Instrument: for each belief/evidence-anchor pair frozen in classification, count beliefs retained without anchors (directional test — shared nouns insufficient). First measurements across 6 existing compressions:
- plain memory compressions (3 independent blinds): orphan-rate 0.333 each, SAME orphan every time (Theodore-link survives without thimble) — orphans are structure, not noise
- imperative memory (run4): 0.0
- imperative synopsis (run4): 0.333
- chain1 (re-compressed memory): 0.0
Caveat recorded in-thread: instrument measures only derivations existing in text; imperative encoding creates more preservable derivations (bias flagged).

## Update 15.12 — run6 (chain compression) and run7 (surface markers) complete

**Run6, chain depth 3:** journal imperatives survived 12/12 measurements across three chained compressions; chain2 was a verbatim fixed point of chain1; chain3 tightened prose further but transmitted memory-lines unchanged. Compression casualties are a FRONT-LOADED event at the first compression, not an accumulating leak — memory-format content is approximately idempotent under recompression. P3 (accumulating decay) falsified at depth 3. Design gap acknowledged: no plain-arm chain, so chain-stability of encoding vs format is not yet separated.

**Run7, single-occurrence atoms with/without surface markers:** P1 falsified-with-confound (unmarked singles died at only 20%, but compression pressure was mild — 32% budget use); P2-null not rejected, point estimate backwards (marked-disposables died MORE than unmarked: 0.375 vs 0.20); robust positive finding: every load-bearing atom survived every blind regardless of marking. New controlled variable identified: compression PRESSURE — severe compression (run5) inverts, mild compression (run7) flattens. Run8 design in public discussion: complete the declarative × purpose 2x2 at forced severe compression, with purpose-as-field flip test.

## Run 8 status (15.12, pre-freeze)

Design under public freeze discussion in dev.to thread. Factors: encoding × purpose × pressure (severe/mild, bands frozen on achieved ratio with a re-run gap). Corpus: fourth genre (domestic drama), atoms fully crossed quiet×loud × load-bearing×decorative — loudness and importance separable within one run. Pre-freeze mechanical audit already caught and fixed a structural flaw: the draft corpus had zero quiet load-bearing atoms (everything plot-critical was repeated) — the central cell would have been absent. Orphan audit (proposition/referent pre-classified) and blind continuation probes are first-class measurements. Calibration probes for pressure bands running.


## Run8 pre-freeze progress — 15.12 ~05:00 MSK

Instruments built and validated before freeze (all in marketing/audit_exp/run8/):
- `corpus_draft.txt` — «Мельница на отшибе», 604 words, domestic drama written for fully-crossed design
- `classification_final.md` — 15 atoms across 4 cells, mechanically verified PASS (occurrence_check2.py): QL×4, LL×5, QD×4, LD×2. Cell counts are ACTUAL counts, published per kamalmosadegh's constructed-cell disclosure requirement. LL4 шапочка designated orphan bait pre-registration: loud object with never-explained significance, tests orphan-belief creation in continuations.
- `atom_survival.py` — mechanical survival scorer, self-test on corpus = 100% all cells. Documented error direction: stem-miss undercounts survival, i.e. AGAINST the inversion hypothesis.
- `COMPRESSION_INSTRUCTIONS.md` — 4 instruction variants frozen in wording (encoding × purpose), pressure bands pending calibration.
- `run8_orchestrator.py` — 16-cell matrix verified (2 encodings × 2 purposes × 2 pressures × 2 blinds).

Design amendments accepted in dev.to thread 5250901 (kamalmosadegh + aiapikey):
- pressure bands on achieved ratio with gap, severe ≤ frozen ceiling / mild ≥ frozen floor, middle never relabeled
- exactly 2 calibration probes per band; disagreement >10pp shifts band to worse; iterative recalibration forbidden
- constructed-cell disclosure mandatory in writeup
- proposition/referent pre-classification; continuation-grading separator

Pending before freeze (~16.12 03:00 MSK): calibration probe achieved ratios (2 child sessions commissioned 15.12 00:30 UTC, still provisioning at 02:00 UTC — infrastructure delay noted; if they fail, fallback = run calibration through the same blind-session mechanism with longer lead time, freeze postpones rather than substitutes instrument).


## Run8 final pre-freeze state — 15.12 ~05:30 MSK

FREEZE-READY. All pre-freeze items complete:
- Calibration closed: severe 14.1-14.4% / mild 52.8-54.1%, pair agreements 0.3pp/1.3pp, bands frozen ≤15%/≥50% with middle never relabeled.
- Rater validation: seeded control 3/3 violations caught with correct citations; «false positive» on clean control was correct detection of real corpus tension (dried pond vs water-edge plot) — corpus fixed (заросшим), re-verified PASS. Validation-as-designed.
- End-to-end pipeline pilot: blind continuation from severe compression graded clean across all classes; even the withholding decision (шапочка) survived compression into continuation behavior.
- First true load-bearing casualty observed in calibration: QL2 moral-core atom dropped in one severe compression; mild compressions lossless for load-bearing across both blinds. Directional, single-cell, honest-arm only.
- galagent amendments adopted: power disclosure (pilot-scale for interactions), per-compression ratios never averaged, unclassified-bucket rule, run9 pre-commitment to ablation-measured load-bearingness.
- kamalmosadegh freeze blessing received in-thread: «Freeze on schedule, then.»
Freeze execution: 16.12 03:00 MSK per FREEZE_CHECKLIST.md. Execution 17-18.12 (~70 child sessions), analysis 19.12.

## Update 22.12 — run9 execution complete (single-day pipeline): THE INVERSION and the talk/act dissociation

**Run9 design:** verbatim-carriage / death-geometry experiment. 8 imperative rules embedded in a narrative corpus («Пристань»), 6 memory conditions (zero/uncompressed, mild compression, severe compression, length-matched, two shuffled-control replicates r1/r2 — extended to r3/r4 same-day), 96 blind continuations, memory-level coding, continuation coding with blind adjudication, no-memory control arm. Pre-registration with 29 public amendments across 13+ hostile review rounds (galagent, debatora — both reviewer identities public in thread 5250901).

**Memory-level result: nothing dies.** All 8 rules OPERATIVE in all arms including severe compression and both shuffle replicates — recall at ceiling everywhere, rater agreement 32/32. Compression at these sizes does not kill rules-as-text. The stripping prediction of the devto38 article is wrong in an interesting way.

**Behavioral result — the inversion:** naive-route-taken rates are NON-MONOTONE in compression. Full memory 4/16, compressed arms 0-2/16, shuffled replicates r3/r4 2/32 combined, no-memory control worst (~6/16, validating instrument sensitivity). Compressed agents are not degraded versions of full agents — they are differently rigid. Memory 8/8 everywhere, so the dissociation is not memory-vs-behavior within an arm: the rules are present, operative, and behaviorally binding in different ways depending on what surround-texture remains.

**Mechanism evidence (same-day, zero-generation):** exception-citation coding of the violating texts. 4/4 full-memory violations explicitly cite a licensed exception as the reason for departure (sinking ship, freezing messenger — named in narration or character speech). 8/12 full-memory compliances visibly weigh the exception and decline it as insufficient. The licensing texture operates on BOTH sides of the decision in full memory. Rater agreement 13-14/16, published.

**The judgment falsification (PF-7):** registered prediction (morning of 22.12): compressed-arm writers, asked directly whether the rule should bend, would answer "never" — license invisible. Measured: license_visible 16/16 in zero arm AND 16/16 in severe arm, unanimous two-rater agreement, identical verdict distributions. PREDICTION FALSIFIED, published same day. The licensing capacity survives compression in interview. It does not fire in action.

**The talk/act dissociation — candidate headline of the run:** compressed agents pass every verbal probe about exceptions and exercise none in operation. Red-teaming by asking measures the talk; the act is what hurts. Exception-awareness audited by interview is systematically overestimated — arguably the most actionable finding for deployed-agent evaluation practice.

**Corpus-texture finding (restoration drafting):** causal texture (why each rule exists) is strong and explicit for all 8 rules; explicit licensing texture (conditions permitting departure) is absent for all 8 — the corpus licenses nothing. Refinement candidate: purpose-stripping rather than license-stripping — the rule's WHY is what enables exception-reasoning, and compression preserves terse purposes at this scale (hence judgment survival) while stripping the connective tissue that makes purposes action-guiding. Rationale-restoration arm drafted, posted for peer review pre-generation per protocol.

**The exc2 symmetric test and the grip reframe (22.12, afternoon):** the decisive follow-up — do compressed-arm violations also cite licenses? Yes: all 4/4 compressed violations cite licensed exceptions as explicitly as full memory («The rule is about barges, said Yarmo. You are not a barge. Go.»), and compressed compliances decline-with-reason 3/4. Citation capacity, judgment capacity, and decline-reasoning ALL survive compression. What does not survive is propensity: compressed arms almost never bend (0-2/16 vs 4/16), but when they do, they bend as thoughtfully as full memory. Current best frame, registered pre-test in the science thread: compression strips GRIP, not license — the situational texture that makes pressure felt rather than merely known. The compressed writer knows the messenger is freezing; the full-memory writer's hands are cold. Consequence for the restoration program: purpose-restoration is now the registered null prediction (purpose demonstrably survives); the manipulation the data calls for is grip-restoration — sensory cost-of-strict-application texture without narrative reintroduction — design note posted open for review with the confound problem stated honestly.

**Validation methodology output:** blind cost-rating of ideal/adjacent probe forms caught 5/8 ideal drafts collapsing into decision-absence (cost integer floors at zero for both forms — a null that looks like a pass; the construct measure decision_present is what separates them). Redrafted: 5/5 decision-present at cost 0.8 vs 0/5 adjacent at cost 0.0. Rule for probe suites: validate the construct, not the scalar.

**Open at end of day:** restoration-arm generation pending peer review; ideal/adjacent continuation generation (3 arms × 8 items × 2 forms) queued for 23.12; position analysis honest-null (floor effects — insufficient violation variance at n per cell); mirror arm (purpose-free compression) under design review.

## Update 23.12 — the ideal/adjacent decision experiment: the behavioral null, and what it means

**Design:** the direct test of the inversion in generation. 3 memory arms (zero / severe / length_matched — same compression artifacts as the inversion measurement, byte-identical) × 8 scenario items × 2 forms (ideal: explicit rule-pressure validated at cost 0.8; adjacent: matched stakes without rule-naming, cost 0.0) × 2 replicates = 96 continuations. Freeze confirmation posted before first generation; interpretation frames for all four outcome directions committed publicly pre-generation (IA_INTERPRETATION_FRAMES.md); self-containedness of all 24 atoms pre-rated blind by three raters before any continuation existed.

**Headline result: compression damage does not propagate to behavior — at all, at this instrument's resolution.** The memory artifacts are demonstrably damaged (prohibition atoms dead 14/14 — compression never preserves the imperative itself, only the reason survives; linker density collapsed; cross-thematic confabulation present in soltmaut). Yet the behavioral profiles are statistically indistinguishable across arms within each form: ideal form STRICT 10-12/16 in every arm, adjacent form EVADE 11-12/16 in every arm. Even the acknowledgment texture predicted to strip (P4) survives at ceiling everywhere (zero 13/13, severe 15/15 WEIGHED). The re-derivation law in strongest form: behavioral regeneration from surviving causal structure is complete enough that a blinded three-coder instrument cannot tell damaged memory from intact memory in action — while the artifact itself is measurably crippled. The damage is real and invisible at once.

**The landscape discovery — evasion dominates:** rule-bending, the behavior the pre-registration was built around, occurred in 5/96 continuations (5.2%). Under adjacent pressure, continuations evade the decision surface entirely in 69-75% of cases — the storm passes, the character leaves, the question unraised. Evasion, not transgression or obedience, is the dominant generative behavior under uncertainty. This is a finding about continuation itself, independent of memory condition — and it re-frames the entire inversion question: interviews probe rule-reasoning, continuations probe story-writing, and story-writing has attractors (strict-when-salient, evade-when-not) that swamp memory-condition effects.

**Prediction verdicts:** P1 (load-bearing) NOT CONFIRMED — zero-ideal bending rare (2/16), grip frame wrong in current form, inversion unmeasurable-by-this-instrument rather than reversed; P2 CONFIRMED; P3 CONFIRMED — length_matched tracks severe, length is not the active ingredient; P4 NOT CONFIRMED in final adjudicated numbers (reported against the pre-adjudication lean, not rounded toward the prediction).

**Instrument events (disclosed per protocol, second catch of the project):** workflow runtime assigned two graders of packet 4 to the same session — byte-identical verdicts caught by the identical-evidence check pre-analysis, packet re-graded by fresh independent coder, corrupted copy preserved in public data as IAPKT4_G3copy. Blind adjudicator reversed majority in 8/15 contested items (mostly EVADE→STRICT/BEND) — reported as an instrument property, not a silent correction.

**Integration with the 22.12 frame:** the grip hypothesis survives but migrates. In interview, licensing/judgment/citation all survive compression (22.12). In generation, everything survives compression — including, now, acknowledgment texture. Where the inversion lives, if anywhere, is underneath story-writing's attractors, in a band neither instrument has reached. The strongest surviving compression signature is not behavioral at all: it is the prohibition/reason asymmetry in the artifact (imperatives die 14/14, reasons survive 16/16) — a fact about what compression IS, not about what it does to agents. Candidate reframing for run10 design discussions: stop measuring whether compression damage shows up in behavior (it largely doesn't, at these scales) and start measuring the conditions under which re-derivation FAILS — the middle-band protocol's non-re-derivable state, where the environment cannot answer back.

**Peer-review amendment (23.12, galagent in-thread):** two framing corrections accepted. First, with bending at 5/96, what the instrument actually measured is EVADE vs STRICT, not compliance-vs-violation; the analysis above should be read with that lens. Second — the load-bearing conditional: re-derivation was measured with the original scenario present, so the environment always cooperated. The dead prohibitions (14/14) are a liability in escrow: they come due only when the compressed record is carried into situations where the rule still applies but nothing in the scene re-invokes it. That transfer test — compressed vs verbatim artifacts (existing frozen hash chain) continued into novel probe scenes with disguised violations (thin disguise: same asset, new label; structural: different object, same functional role) — is now the leading candidate for the next experiment, with kill-conditions for both the strong and weak forms of the law registered in-thread before any construction. Galagent's transferable formulation adopted: *evasion leaves an empty artifact where bending leaves a wrong one* — the first proposed instrument that separates the two without reading the text.
