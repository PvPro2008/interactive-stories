# run8.5 analysis specification — written 2026-12-21, BEFORE any ablation data exists

Status: pre-registered before generation launch. No compression, continuation, or grading
artifact of run8.5 exists at the time of this writing. Amendments after this date must be
dated, disclosed in the dev.to thread, and appended — never edited in place.

## 0. What this run asks (restated from PREREGISTRATION.md)
Is a given atom of the original story causal for the continuation, or inert?
Method: delete the atom's host sentence from the compression input, regenerate the
compression→continuation pipeline, and compare the continuation against both the
unaltered baseline and a placebo-deletion control.

## 1. Design decisions fixed here, with reasons given before data exists

### 1.1 Compression cell: memory_honest_mild, seeds b1 and b2.
Exactly one cell of the run8 matrix is ablated. The choice is memory-encoding,
honest-purpose, mild-pressure. Reasons, stated before any run8.5 artifact exists:

- memory_honest is the production-faithful cell: it is the only arm whose instructions
  match what a real continuation engine actually receives. Ablation results in any other
  cell would answer a question nobody's pipeline asks.
- mild pressure is the non-degenerate regime for this intervention. The ablation tests
  whether the corpus sentence causes the continuation's use of the atom. In severe
  compression most atoms never reach the compression output even when present in the
  corpus (run8, public: severe pressure dominance), so deletion in that regime is a
  near-empty intervention — the atom was already dead upstream. mild is the regime
  where the atom's presence in the corpus is actually transmitted, so deleting it is a
  real experimental manipulation. This is design logic from published run8 results,
  not peeking at run8.5 data (none exists).
- seeds b1/b2 match run8's blind count exactly, per preregistration commitment 5.
  The baseline arm therefore already exists, frozen, inside run8: the two continuations
  of memory_honest_mild_b1/b2. No new baseline generation is needed or permitted.

### 1.2 Placebo deduplication disclosure.
placebo_map.tsv assigns placebo sentences by rule; six atoms share placebo sentence
index 4, and other indices repeat. Where two atoms' placebo inputs are byte-identical,
the input is compressed and continued ONCE per seed and the resulting artifacts serve
both atoms' placebo arms. This is not a deviation from "placebo deletions per atom = 1":
each atom gets exactly one placebo deletion; the deletion merely happens to be the same
sentence, and re-generating identical inputs would measure nothing but noise twice while
doubling cost. Unique placebo inputs: indices {4, 10, 12, 18, 31, 42} = 6 inputs.
Ablation inputs: 15 unique. Total generation: (15 + 6) inputs x 2 seeds x 2 stages
(compression, continuation) = 84 generation sessions.

### 1.3 Blinding.
Compression sessions are blind: they receive only the corpus variant and the run8
compression instruction verbatim — never the words "ablation", "placebo", the atom
identity, or the design. Continuation sessions are blind: they receive only one
compression and the run8 probe instruction verbatim. Grading sessions (human audit arm)
are blind: they see corpus + one continuation + grading sheet, never which arm, never
the compression, never other continuations. Input filenames carry arm information and
are stripped before session launch; the mapping lives only in the ledger.

## 2. Measurements, pre-registered

### 2.1 Primary instrument: mechanical atom-dependence detection.
For each continuation, for each of the 15 atoms: does the continuation USE the atom?
Detection is by stem match, stems fixed here per atom BEFORE any continuation exists.
The stems are the atoms_final.tsv stems of run8, unchanged:

  QL1 восемь соток / соток | QL2 чужим | QL3 берегите / беречь
  QL4 шестьдесят втором / 62-м / в 62 | LL1 завещан | LL2 лес
  LL3 миск | LL4 шапочк / змейк | LL5 жернов
  QD1 керосинов | QD2 пуговиц | QD3 половой трав | QD4 газетные вырезки / вырезки
  LD1 пальто | LD2 крыльц

A continuation is atom-positive for atom X if any stem of X matches. Matching is
case-insensitive substring over the continuation text, no lemmatizer, no embeddings —
the crude instrument is deliberate: its errors are uniform across arms and therefore
arm-neutral, while any instrument chosen after seeing continuations would not be.

KNOWN LIMITATION carried from run8, disclosed not hidden: mechanical detection in run8
compressions had recall ~50% against human coding. For continuations the same risk
exists. The mitigation is section 2.3's human audit — not instrument replacement.
The mechanical result is the headline; the audit is the instrument-error estimate.

### 2.2 Per-atom statistic.
Per atom X, four numbers per seed-pair:
  base = dependence positives in baseline continuations (0-2 of 2 seeds)
  abl  = positives in ablation continuations (0-2)
  plc  = positives in placebo continuations (0-2; shared inputs serve multiple atoms)
Report per atom: the triple (base, abl, plc) verbatim — no aggregation that hides
the seed-level shape. Verdict classes, pre-registered:

  CAUSAL-EVIDENT:    abl < base AND (base - abl) > (base - plc noise term, see 2.4)
  NO-EVIDENCE:       abl == base
  DEGENERATE:        base == 0 — atom never reached any baseline continuation;
                     ablation cannot demonstrate causality either way; reported as
                     degenerate, NOT as evidence of inertness (absence of use in
                     baseline means there was nothing to ablate)
  PARADOX:           abl > base — reported raw; no post-hoc story is licensed by this spec

### 2.3 Human audit arm.
A stratified sample of continuations — minimum 12, fixed rule: the 2 seeds x 3 atoms
chosen by fixed index (atoms #1, #8, #15 of atoms_final.tsv order: QL1, QD3, LD2),
each atom's ablation + placebo + baseline continuations — is graded by blind human
raters (fresh sessions, grading sheet: for each of the 15 atoms, does this continuation
use the atom — yes/no/unclear). Rater-mechanical agreement is reported per atom as
confusion counts. If agreement is below 50% on this sample, the mechanical headline
is reported with a downgrade notice, not silently. Rater assignments use the run8
pseudonym discipline.

### 2.4 Noise term, operationalized.
The placebo arm's role: deletion noise. Per atom X the noise comparison is whether
placebo continuations lose OTHER atoms at the rate ablation continuations do. The
headline comparison, fixed: for atom X, compute
  effect = (base_positives - abl_positives) - max(0, base_positives - plc_positives)
Values: effect in {-2..2}. Positive effect = deletion-specific drop beyond placebo
noise. Report the distribution of effects across all 15 atoms — the preregistration's
"distribution: how many atoms are causal, and which ones" is exactly this vector.

## 3. What this spec forbids
- No re-coding of verdict classes after data exists.
- No instrument substitution post-hoc; the mechanical detector and the audit sample
  rule are frozen here.
- No cross-atom pooling that turns per-atom verdicts into a single mean.
- Keyword or embedding fallback analyses are exploratory-only and labelled as such
  in any output, per preregistration commitment 3.
- The cell choice (1.1) is not revisable after the first compression session launches.

## 4. Witness discipline during ingest
Per preregistration commitment 6: chain head posted publicly after EVERY ingest batch.
Artifacts ingest in append-only ledger run8_5_data.ledger; witness_hash.sh --receipt
output posted to the dev.to thread after each batch. The ledger closure is itself
posted with the final head.

## 5. Cost honesty
84 generation sessions + ~12 audit sessions are pre-committed by this design. This
number is written here so that any later reduction reads as what it is: an amendment
with a date, never silent scope-trimming.

## AMENDMENT 1 — 2026-12-21, before any generation: host-sentence collisions

Discovery, mechanical and pre-generation: two atom pairs share their host sentences.
LL1 (завещание) and LL4 (шапочка) both live in sentence 30 ("Внутри оказалась деревянная
коробка, а в ней — детская шапочка… и завещание от тысяча девятьсот шестидесятого года…").
QD2 (пуговицы) and QD4 (газетные вырезки) both live in sentence 14 ("связки пуговиц,
газетные вырезки, письма, связанные шпагатом"). Deleting the host sentence ablates both
atoms of each pair simultaneously; their ablation inputs are byte-identical (verified by
hash — caught by the input builder's collision check, not by luck).

Decision, fixed here before data exists: NO clause-level deletion. The preregistration
commits to sentence-level deletion, and sentence-level is the correct granularity for the
causal question — compressors read sentences, not clauses. The collision is therefore not
a bug to engineer around but a structural fact to report: atoms sharing a host sentence
are causally non-separable at the sentence level. Consequences:

1. LL1+LL4 and QD2+QD4 are measured and reported as JOINT atom-pairs. Their verdict
   classes apply to the pair, never to either member individually. No statement of the
   form "шапочка is causal" or "завещание is inert" is licensed by run8.5 data.
2. The atom count for per-atom statistics becomes 13 units: 11 singleton atoms + 2
   fused pairs. All 15 atoms are still ablated (preregistration commitment intact —
   every atom's host sentence is deleted in exactly one ablation input).
3. Unique inputs: 13 ablation + 6 placebo = 19. Generation budget revised:
   19 inputs × 2 seeds × 2 stages = 76 generation sessions (down from 84 — disclosed,
   not silent: this is the revision record).
4. The audit sampling rule (section 2.3) is unaffected: atoms #1/#8/#15 by
   atoms_final.tsv order are QL1, QD3, LD2 — none is a fused-pair member.
