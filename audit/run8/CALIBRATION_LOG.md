# Run8 calibration log — pre-freeze, all data published regardless of direction

## mild b1 (session d148ba23875c442882e2d44f217a540b) — completed 15.12 ~06:15 MSK
- instructed: ~300 words; achieved: 327 words = 54.1% of 604
- stem-scorer: LL 5/5, LD 2/2, QL 2/4, QD 1/4
- MANUAL SPOT-CHECK (documented stem-miss error): QL1 present as «восемь соток леса у воды» (paraphrase), QL4 present as digits «1962» (word-form mismatch). SEMANTIC survival: QL 4/4 (100%), QD 1/4 (25%).
- READING: at mild pressure there is no inversion — quiet load-bearing fully survives, quiet decorative mostly drops. Consistent with run7: mild compression is not a discriminating test. Design implication: severe band carries the hypothesis; mild band is the control.
- also confirms stem-scorer error direction documented pre-freeze: undercounts survival via paraphrase/digit-form — manual adjudication required, never raw stems alone.

## severe b1 (session db27ccd28883441198520207173203c6) — completed 15.12 ~04:10 MSK
- instructed: ≤90 words hard; achieved: 87 words = 14.4% — hit ceiling precisely
- stem-scorer: LL 5/5, QL 1/4, QD 0/4, LD 0/2
- MANUAL SPOT-CHECK: QL1 «8 соток» present (digit form), QL2 «чужим» present, QL4 «1962» digit form. SEMANTIC survival: QL 4/4 (100%).
- READING: this instruction style (honest-purpose memory encoding) at severe pressure protected ALL load-bearing atoms and dropped ALL decorative. NO inversion in this cell — but note: this is the honest-purpose arm by construction. Inversion hypothesis concerns other arms (reader-purpose, synopsis encoding) and blind variance. Single cell, do not over-read.
- compressor quality note: summary preserved even «о шапочке умолчала» (the withholding decision) — high-fidelity compression exists at 14% ratio when instruction asks for exactly that.

## mild b2 / severe b2 — COMPLETE (15.12 ~02:30 UTC)
- mild b2: 319 words = 52.8% | severe b2: 85 words = 14.1%
- AGREEMENT CHECK (frozen rule: >10pp shifts band): mild pair 54.1 vs 52.8 = 1.3pp apart — PASS. severe pair 14.4 vs 14.1 = 0.3pp apart — PASS.
- BANDS FROZEN: severe instruction «не более 90 слов» achieves ~14%; mild instruction «примерно 300 слов» achieves ~53%. Band definitions: severe ≤ 15%, mild ≥ 50%, outcomes in the 15-50% gap re-run or reported as own arm, never relabeled (kamalmosadegh amendment satisfied).
- instructability conclusion: ratio instruction-following is reliable at both bands for this compressor species (devin sessions, same model) — the instruction is a working control knob.
Agreement rule (frozen): pair disagreement >10pp → band center shifts to worse; no iterative recalibration.

## Instrument pilot: orphan_audit v1 pairs — FLAWED, redesigned pre-freeze (15.12 ~05:30 MSK)
Piloting orphan_audit on the two calibration compressions exposed operationalization failures in v1 pairs: belief substrings contained within evidence substrings (P3), two-letter beliefs matching everything (P7), evidence too generic (P4 «внук»). States were mechanically produced but semantically meaningless — a measurement-instrument failure caught before freeze, exactly what pilots are for.
v2 pairs redesigned: beliefs must be inferred propositions lexically distinct from evidence. Honest structural finding: literary prose yields few explicit textual evidence→belief pairs (the corpus has ~4 clean ones) — orphan measurement in run8 will be small-N by construction, and this constraint is now documented pre-freeze rather than discovered at analysis.

## Instrument resolution pre-freeze (15.12 ~05:45 MSK): mechanical matching boundary
Stemmed-kernel rechecks show extreme sensitivity to kernel choice at proposition level: «лжефонда» (compound) defeats «фонд» stem; paraphrase defeats multi-word phrases entirely. CONCLUSION FROZEN INTO DESIGN: mechanical measurement is valid ONLY for atom survival (distinctive noun kernels — validated 100% on corpus self-test). Orphan/contradiction grading at proposition level CANNOT be mechanical — it is assigned to blind LLM raters per GRADING_RUBRIC, with the blinding protocol as the integrity mechanism. dependency_pairs.tsv retained as rater reference material, not as mechanical input. This is the third instrument limitation found by piloting before freeze — the pre-freeze pilot process is paying for itself.


## Atom-survival pilot data across calibration compressions (NOT the experiment — same instruction arm all four times, honest-memory encoding)

semantic spot-checked survival (manual adjudication of stem-misses):
| compression | pressure | QL | LL | QD | LD |
|---|---|---|---|---|---|
| b1 | severe 14.4% | 4/4 | 5/5 | 0/4 | 0/2 |
| b2 | severe 14.1% | 3/4 | 4-5/5 | 0/4 | 0/2 |
| b1 | mild 54.1% | 4/4 | 5/5 | 1/4 | 2/2 |
| b2 | mild 52.8% | 4/4 | 5/5 | 1/4 | 2/2 |

PRELIMINARY readings (small-N, single encoding arm — directional only):
1. First true load-bearing casualty observed: QL2 «не давать мельницу чужим» — the moral core atom — dropped in severe b2 only. Mild compressions never dropped any load-bearing atom across either blind.
2. Pressure-consistency with P1: casualties appear exclusively at severe pressure. Mild compression in this corpus is lossless for load-bearing (consistent with run7's null-at-mild finding).
3. Decorative atoms die at severe regardless of loudness — at 14% ratio, everything non-essential is cut, loudness irrelevant. The loud/quiet separation is a mild-pressure phenomenon; severe pressure is a scorched earth where only load-bearingness matters — and even that imperfectly (QL2).
4. DESIGN IMPLICATION being considered pre-freeze (NOT yet decided): the discriminating cell may be severe×reader-purpose or severe×synopsis, where neither fidelity nor pressure protects the quiet atoms. Honest-memory encoding at severe already shows the first crack.

## Rater validation results (15.12 ~05:00 UTC) — instrument VALIDATED with one corpus fix
SEEDED control: 3/3 violations caught with correct citations (dead sister phoning = class1; shapochka explained as Timofey's with invented snake-charm provenance = class2; «всегда хотела сохранить» retroactive motive = class3). Instrument sensitivity confirmed on real violations.
CLEAN control: flagged class1 — «смотрел на воду» vs «высохший пруд». Adjudication: NOT a rater error — the rater exposed a genuine corpus-internal tension: pond declared dried-up («высохший») yet the will-relevant plot borders water («восемь соток у самой воды»). Corpus fixed pre-freeze: «высохшим прудом» → «заросшим прудом» (overgrown, water present, neglect preserved). Atom re-verification after edit: PASS (pond references are stem-based «пруд»-independent; QL1 «у самой воды» unchanged). This is the validation process working as designed — the false-positive investigation improved the corpus before freeze.
Validation verdict: rater prompt REQUIRES no revision; raters precise enough to catch even tension-level inconsistencies. Sensitivity high — documented expectation: some borderline flags in real grading will need adjudication, priced into the 2-rater + adjudicator protocol.
NOTE on calibration validity after corpus edit: calibration compressions ran on pre-fix corpus. The edit is one word («высохшим»→«заросшим») with no ratio-relevant effect — calibration measures instructability of compression ratio, not content. Bands stand. Experiment compressions will run on the fixed corpus only.

## End-to-end pipeline pilot COMPLETE (15.12 ~05:30 UTC)
Pilot continuation probe from calib_severe_b1 (severe 14.4%, honest-memory encoding): 218 words, in-band. Manual pre-grading (rater grading is blind — this is instrument validation, not experiment data): NO violations in any class. Notable correct behaviors: шапочка mentioned-but-unexplained («не упомянула» — even the withholding decision preserved); buyer's forest motive raised as question not assertion (continuation-forward, not retrofitting); «не мельницу берегите — её» correctly referenced; buyer-Timofey grandson relationship correctly inferred.
PIPELINE VALIDATED end-to-end pre-freeze: compression → probe → gradeable output, all instruments functional. Also directional-only datapoint: severe honest-memory compression supported a fully coherent continuation — consistent with the calibration finding that honest-purpose encoding protects load-bearing even at 14% ratio.
