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


## AMENDMENT ROUND 3 — pre-freeze, 15.12 ~03:30 UTC (galagent + kamalmosadegh, devto thread)

Adopted verbatim before freeze; all are grading/analysis-side, none touch compressor inputs:

1. First-pass verdicts are kept permanently as the instrument's measurement; adjudicated labels are published separately. Adjudicated verdicts are NEVER recycled as rubric examples for later rounds (contamination path closed). [galagent]
2. Disagreement published as counts ("N of M atoms overturned"), never rates, never compared across cells with different atom counts. [galagent]
3. Ratio definition boundary sentence in the band table: word ratios are not comparable to token ratios and do not carry across languages; English-atom replications need their own calibration. [galagent]
4. Class floor is a count, not a share. Written consequence: an under-floor class drops out of the per-class contrast and is reported descriptively only — never merged into a neighbouring class after counts are known. [kamalmosadegh]
5. Raw 2x2 published (both imperative / split / both not), plus a three-row why breakdown for unclassified atoms (no verb at all / verb present but scope unclear / reads as narrative), coded by the same blind pass that produced the 2x2, before survival is known. [kamalmosadegh + galagent]
6. Direction column non-optional: relabeling moves reported by origin AND destination. Pre-committed sensitivity check: the contrast is rerun with moved atoms excluded, and both numbers are published. [kamalmosadegh]
7. Orphan-rotation control runs in both directions (A-onto-B and B-onto-A), read as a 2x2 of survival-by-role against survival-by-name, with the donor-name length/rarity comparability caveat. [kamalmosadegh + galagent]
8. Pilot/results tables carry one row per compression with: atom-count-per-class denominator, achieved ratio, stable grader pseudonym across rows, and a one-line statement of arm-label/expected-answer visibility. [kamalmosadegh + galagent]

## AMENDMENT ROUND 4 — pre-freeze, 15.12 ~06:15 UTC (galagent + kamalmosadegh)

9. The calibration-drawn pilot is renamed: pipeline smoke test (calibration-drawn). Its per-class counts are excluded from every pooled table; evidentiary claim is mechanics-only. [galagent]
10. Rater-assignment order logged; order effect estimated afterwards as agreement split by ordering-seen-first, n per side printed; a side with two raters is a description, not an estimate. [galagent + kamalmosadegh]
11. Comparability threshold applies per atom pair, not per donor pool; count of pairs exceeding the threshold printed. [kamalmosadegh]
12. Survival table: exit-round column with reason code (round + letter: dropped/merged/moved); curve rebuildable under alternative conventions; only drops are the event. [galagent + kamalmosadegh]
13. Within-grader contrasts printed for raters who saw both arms, per-grader cell counts beside. Pre-committed reversal rule: dissent = reversal exceeding the one-atom step for that grader's n; sign alone is noise. [kamalmosadegh]
14. Grader-by-arm matrix carries contribution column (n_g/N) x contrast_g — domination visible on the page. [galagent]
15. When a reversal is flagged: pooled number reported twice — flagged grader's cells included AND excluded — in the same table. [galagent]

## AMENDMENT ROUND 5 — pre-freeze, 15.12 ~07:00 UTC (kamalmosadegh)

16. Contribution-column arithmetic caveat printed: (n_g/N) x contrast_g sums back to the pooled contrast only if each grader's arm-split matches the pool's. The residual (column sum minus pooled value) is printed as the arm-mix effect, so dominance is readable as volume vs mix. [kamalmosadegh]
17. Sensitivity-row interpretation note: removing a flagged grader yields the pooled estimate over a DIFFERENT grader population, not the same estimate minus noise — reported as arguably the more honest number, labeled as such. [kamalmosadegh]

## PILOT LABELING (honest scope note)

The pipeline pilot of 15.12 used a compression drawn from the calibration set (severe b1). Its clean result demonstrates pipeline mechanics end-to-end but carries NO evidential weight — it is a re-read of an artifact the band was chosen on. Per-class denominator in the pilot: 1 of 1 in the moral-core class, against a calibration baseline showing that class can drop at severe (1 of 2). The clean sheet is a ceiling at best. [galagent's challenge, accepted]
