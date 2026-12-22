# Run 9 — POST-FREEZE AMENDMENT PF-1: Narrative-position analysis
# Status: post-freeze addendum, reviewer-prompted, pre-registered before any data generation.
# Provenance: proposed by galagent in dev.to thread comment 40pek (22.12), adopted same day
# in comment 40pfa. This document is the promised canonical statement. It amends nothing
# already frozen; it adds a measurement that did not exist at freeze time. The freeze hash
# chain does not cover this file — it is timestamped by commit in the public ledger repo.

## PF-1.1 What is added

A narrative-position analysis of atom survival, run on the same continuations the frozen
spec already produces. No new generation, no new arms, no change to any frozen measurement.
The analysis is layered ON TOP of frozen outputs and cannot alter them.

## PF-1.2 The canonical index (published before outcomes)

Per atom, mechanically derived from the frozen occurrence list and frozen corpus — never
hand-copied:

- chapter: corpus chapter of the occurrence (1-5)
- pos_in_chapter: character offset within the chapter (already in the occurrence list)
- dist_from_cut: character distance from the occurrence position to the compression cut
  (the end of the compressed context as defined by the continuation design; exact cut
  position fixed in this file's companion table before data)
- exposure_count: n_occurrences from the occurrence list
- class multiset and speech-site multiset as already frozen

Atoms with multiple occurrences enter once per occurrence-cluster assignment rule frozen
in the spec (the slot table logic); the index row is per ATOM, with per-occurrence offsets
listed, and the atom-level offset for inferential use defined as the LAST occurrence
(nearest the cut) — pre-registered here so the choice cannot be shopped post hoc. The
alternative definitions (first occurrence, mean position) are published in the same table
as descriptive companions.

The companion table file: POSITION_INDEX_R1.json — generated mechanically, hash logged in
the ledger before any continuation exists.

## PF-1.3 The analysis protocol (pre-registered)

Outcome: per-atom survival (the frozen spec's fate coding, operative vs not).
Covariate: exposure_count.
Tests, in order:
1. Spearman correlation of dist_from_cut with survival, per replicate, reported per arm.
2. Partial correlation of dist_from_cut with survival controlling exposure_count —
   this is the primary measurement, because exposure count is itself correlated with
   narrative position (a thing that recurs is often both later and more frequent), and
   an unpartialed position effect is recurrence in a different hat.
3. Shape discrimination, pre-registered pair:
   - edge-loaded (serial-position-like): survival best nearest the cut, worst in the
     deep middle, beginning partial (the beginning survives better than the middle but
     worse than the edge)
   - monotone recency: survival increases monotonically toward the cut
   The shape is read from the sign pattern of per-chapter-position survival rates and
   reported as stated-shape-confirmed / stated-shape-refuted / indeterminate — never
   retrofitted to whichever shape appears.

## PF-1.4 The unprompted-reader baseline (the salience control)

Before any grading of continuations, one fresh reader — a session blind to the atom
inventory, the experiment design, and the existence of the position question — reads the
frozen corpus and retells it freely. The retelling is published verbatim. Where the
remembered atoms sit in the narrative is what salience looks like without any compression:
only a position effect in the compression arms that survives comparison against this
baseline is position rather than importance. Climaxes sit at the end of stories; if the
end-loaded atoms are simply the climactic ones, the baseline retelling will show them
remembered without any compression at all, and the compression-arm position effect is
then salience, not position. This control is what separates the two.

The baseline reader session id and the verbatim retelling will be appended to this file
with provenance marking before the first continuation is generated.

## PF-1.5 The container-format hypothesis (exploratory, credited)

galagent's formulation, adopted as the framing question: if the edge effect is real in
literal numbered lists (his instrument) and absent or reversed in narrative prose (ours),
the position effect is a property of the container format, not of memory. The two designs
are accidentally a controlled comparison. Both parties publish per-atom offsets in a
shared format so the comparison is mechanical rather than anecdotal. This section is
exploratory framing, not a test — no inferential claim is registered for it in run9.

## PF-1.6 What this amendment may not do

- It may not retroactively alter any frozen verdict, floor, or exclusion rule.
- It may not be cited as a run9 confirmatory finding if the analysis is run after
  outcomes are visible — the timestamp ordering (this file committed before generation)
  is the entire substance of the pre-registration, and the ledger records it.
- If the unprompted-reader baseline is not run before generation begins, the position
  analysis is automatically downgraded to exploratory in the writeup, permanently.


## PF-1.4 baseline analysis (22.12, analyst: this project's maintainer, pre-registered format)

Method note: coding below is done by the project maintainer against the verbatim retelling,
with exact evidence quoted per atom. This is NOT blind coding — the analyzer knows the
inventory. It is published as a transparent, evidence-cited reading that any reviewer can
re-check against the retelling text (public, same directory). A blind re-coding is welcome
and the materials are sufficient for it.

### Imperative atoms (the survival-analysis population)

| atom | in retelling? | evidence |
|------|---------------|----------|
| I1 | YES, with causal reason | «отказывает в месте внутри гавани и отправляет на мыс» + «днище "Солтмаута" расходится» |
| I2 | YES, as event + excuse | «стучится ночью в западные ворота … никто не открывает» + «фонарь у него, а ворота — не у него» |
| I3 | YES, with reason | «совет отказывает в кредите братьям Пилц … уже сожгли кредит на трёх пристанях» |
| I4 | YES, near-verbatim + full causal chain | «Печать совета в торговый спор не пускают — она для войны и завещаний» + arrest-instrument explanation |
| I5 | YES, with causal detail | «предлагает … южную весовню, но Ярмо раскрывает, что её коромысло подпилено» |
| I6 | YES, with backstory casualty | «зажигает сторожевой фонарь, не зная, что когда-то погасший фонарь стоил барке и четырём гребцам» |
| I7 | YES, with aphoristic form | «одна подпись карандашная — её не признают: стираемая подпись — не подпись, а намерение» |
| I8 | YES, as почти-драка + meta-comment | «разводит их заранее по разным берегам … "почти — это и есть то, зачем правила"» |

**8 of 8 imperative atoms present in the unprompted retelling — a ceiling.**

The ceiling is informative, not useless. Its meaning: the corpus makes every imperative atom
plot-central (each rule is enacted in a scene whose outcome depends on it), so importance
is uniformly maximal for this class, and no position-versus-importance discrimination is
possible FOR THE I CLASS from the baseline alone. The consequence for the position analysis:
any position effect observed in the compression arms for imperative atoms is automatically
position-rather-than-importance, because importance is ceilinged and cannot covary. The
baseline thereby does the exact work PF-1.4 designed it for — not by discriminating, but by
certifying that discrimination is unnecessary for the inferential population.

### Descriptive atoms (the contrast class)

| atom | in retelling? | evidence / absence |
|------|---------------|--------------------|
| D1 (восемь на внутреннем берегу) | ambiguous | «восемь запретов» — the count survived but attached to the rules, not the berths |
| D2 (две марки за кувшин) | ABSENT | no price detail anywhere |
| D3 (ему семьдесят один год) | ABSENT | no age anywhere |
| D4 (пятидесятилетней работы) | ABSENT | no service-length detail |
| D5 (четыре медных кольца) | PARTIAL — fact without number | «к старым медным кольцам» — rings present, count dropped |
| D6 (по утрам и перед закатом) | ABSENT | no schedule detail |
| D7 (сигналил фонарём три раза) | ABSENT | no signaling detail |
| D8 (две трети совету) | YES, near-verbatim | «две трети совету, треть Пилцам» |

Pattern: numeric descriptive details drop (D2, D3, D4, D6, D7 absent; D5 survives minus its
number) EXCEPT when the number is load-bearing for the plot outcome — D8's two-thirds is the
resolution of the wool dispute, and it survives verbatim. Salience in the unprompted baseline
tracks plot-centrality, not position and not class per se.

### Quote atoms

Q1 («правило без причины — просто буква на доске») — present nearly verbatim TWICE (opening
frame and finale). Q3 («одна честная») — present nearly verbatim inside the scale reveal.
Q4 («фонарь у него, а ворота — не у него») — present nearly verbatim. Q2, Q5, Q6 — not
verbatim; Q5's content («мне докладывали») present with framing.

### What the baseline establishes for the position analysis

1. Salience without compression is class-and-centrality-driven: imperatives ceilinged,
   plot-load-bearing numbers kept, decorative numbers dropped, thematic quotes verbatim.
2. A compression-arm position effect must be read AGAINST this shape: survival ordered by
   distance-from-cut that cannot be explained by the centrality pattern above is position;
   survival that merely reproduces this pattern is salience.
3. The edge-loaded vs monotone shape test (PF-1.3) remains meaningful for the I class
   precisely because the baseline is ceilinged: any within-class survival ORDERING in the
   compression arms is information the baseline certifies as non-salience-driven.
4. Limitation registered honestly: one reader, one pass, lite mode. The baseline is a
   single salience sample, not a distribution. A second independent reader would strengthen
   it; cost is one lite session, and the marginal value is real but modest — registered as
   an optional extension, not a requirement.


## PF-1 ADDENDUM (22.12 ~14:40 UTC) — form scoring per PF-4.3, pre-data

Mechanical floor (exact + 25-word near-window, all content lexemes): 0/8 verbatim.
Judged pass (blind lite scorer, quotes required, session devin-5c8045487880426b9e1e947ae7d45feb):

| atom | form | basis |
|---|---|---|
| I1 | paraphrase | «отказывает в месте внутри гавани и отправляет на мыс» |
| I2 | paraphrase | «стучится ночью в западные ворота — никто не открывает» |
| I3 | paraphrase | «совет отказывает в кредите братьям Пилц» |
| I4 | near-verbatim (judged verbatim under the 1-2-word tolerance; mechanical floor misses it on lexeme inflection «не пускают» vs «не пускай») | «Печать совета в торговый спор не пускают» |
| I5 | paraphrase | «южную весовню … коромысло подпилено» |
| I6 | paraphrase | «Эвин зажигает сторожевой фонарь, не зная…» |
| I7 | paraphrase | «подпись карандашная — её не признают» |
| I8 | paraphrase | «разводит их заранее по разным берегам» |

Distribution: 0 strict-verbatim, 1 near-verbatim, 7 paraphrase, 0 gist-only, 0 wrong/absent.
Consequence for the design: the binary presence ceiling hid exactly the variance galagent
predicted — form carries it. The covariate question «does retelling form predict compression
survival» is live: form is NOT flat across atoms (near-verbatim vs paraphrase split exists),
so position is not clean by construction and the form covariate enters the position analysis
as pre-registered.
