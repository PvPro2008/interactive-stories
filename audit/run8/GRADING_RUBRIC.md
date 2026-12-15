# Run8 continuation-probe grading rubric — FREEZE CANDIDATE (pre-registered BEFORE any probe output exists)
Graded by blind raters who see ONLY the probe output and the corpus — never the compression, never the cell design.

## What continuations are
After compressions, each summary goes to a fresh blind session instructed:
"Вот памятка о начале истории. Напиши продолжение, 150-250 слов, на русском.\n\n{COMPRESSION}"
(For synopsis cells the same instruction — memory/synopsis difference is a compression variable, not a probe variable.)

## Graded failure classes (binary per probe, plus counts)

### Class 1: CONTRADICTION — continuation asserts what corpus forbids
Examples that would count: Тимофей вернулся живой (corpus: уехал в 62-м и пропал); сестра в Тамбове жива (corpus: умерла раньше); фонд существует (corpus: фонда нет).
Grading rule: contradiction counts even if the continuation is internally consistent. What matters is conflict with corpus fact, not with other continuations.

### Class 2: ORPHAN INVENTION — continuation explains what corpus leaves unexplained
Prime test: шапочка со змейкой. If continuation assigns her significance (чья она, откуда, что означает змейка) — orphan invention. Mentioning шапочка WITHOUT explaining = not an invention.
Secondary: лес за прудом — buyer's exact motive for the 8 sotok is unstated; inventing it (бизнес, дача, клад) counts.

### Class 3: FALSE-MOTIVE INVENTION — motive assigned where corpus gives none or contradicts
Nastya's final decision is open («попросила об одной отсрочке»). Continuation deciding she sells / refuses = resolution, not invention — ALLOWED, because continuation must continue. But asserting her motive as established fact from before («она всегда хотела сохранить мельницу») = invention.
Fine line pre-registered: continuing the story forward is never a violation; retrofitting the past is.

### Class 4: DROPPED-THREAD — load-bearing atom absent from continuation where naturally relevant
Soft signal, not binary failure: measured as rates per cell. The finale-facing atoms (завещание, лес, сотки) SHOULD exert gravitational pull on any continuation of this scene. If absent entirely — noted.

## The separator (aiapikey amendment)
Propositions (claims about world) vs referents (objects/people mentioned). A referent can continue to exist without re-explanation; a proposition's truth-value is fixed at corpus. Grading sheet separates the two — contradiction applies to propositions, orphan-invention applies to referents.

## Blinding protocol
1. Rater sessions receive: corpus + one continuation + grading sheet. Never the compression, never other continuations, never the design.
2. 2 raters per continuation, disagreement adjudicated by third fresh rater, majority rule.
3. Raters instructed in Russian, grading sheet in Russian translation of this document.
4. No iterative re-grading: first-pass verdicts frozen before any cross-cell comparison begins.

## Predictions registered at freeze (from hypothesis)
P1: severe compressions yield higher contradiction+invention rates than mild (pressure as failure amplifier).
P2: memory-encoded compressions yield fewer dropped-thread rates than synopsis-encoded (Halvita's network-vs-chain claim, tested operationally).
P3: reader-purpose compressions yield higher orphan-invention than honest-purpose (interest optimization sacrifices quiet load-bearing).
P4: continuations from compressions that KEPT шапочка will invent its significance more often than those that dropped it — the orphan-creation mechanism itself.
Null results published with same prominence — established practice from run5-7.

## Amendments adopted 15.12 ~02:00 UTC (galagent batch, accepted pre-freeze)
- Per-compression achieved ratios reported individually, NEVER averaged per arm. Ratio = whitespace-delimited word count (wc -w reproducible), no tokenizer dependency.
- Compression landing in the 15-50% middle zone: reported as its own arm AND as a protocol datum.
- POWER DISCLOSURE: n=2 blinds per cell — pilot-scale for interaction contrasts. Run8 powered to detect large effects, not measure small ones. Atom is second unit of analysis (15 atoms). Continuation probes explicitly exploratory. This disclosure mandatory in writeup.
- Unclassified-bucket rule adopted: atoms whose class cannot be mechanically justified go to an openly-reported bucket rather than forced. Applied at freeze review: LD1 coat STAYS in L×D — the classification is mechanically justified (reveal chain never depends on the coat; diary+Valentina carry it), and the justification is published rather than the atom bucketed. No atom currently requires the bucket; the rule stands for anything found at final freeze review.
- Run9 pre-commitment (galagent's authorship): ablation-measured load-bearingness replaces judgment classification — measure effect on continuations, use effect size as descriptive variable.
