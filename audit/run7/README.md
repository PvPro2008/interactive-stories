# Run7 — marked vs unmarked single-occurrence atoms — COMPLETE (2 blinds)

Corpus: «The Last Winter at Verkhnee», 918 words, literary fiction. All test atoms mechanically verified single-occurrence. Compressors blind, memory-framed, max 300 words. Compression ratio achieved: mild (~32% of source length) — itself a measurement outcome.

## Aggregate results (2 blind compressions; each cell = drops/measurements)

| class | load-bearing | disposable |
|---|---|---|
| T (temporal markers: dates/deadlines/commitments) | 0/6 = 0.0 | 2/4 = 0.50 |
| L (lexical markers: proper noun/number) | — (not in design) | 1/4 = 0.25 |
| U (unmarked) | 0/2 = 0.0 | 2/10 = 0.20 |
| loud controls | 0/7+0/7 = 0.0 | — |

## Verdicts against frozen predictions

**P1 (unmarked singles die at decorative baseline ~75-90% regardless of load): FALSIFIED.** Unmarked singles dropped at 20% (disp) and 0% (load). Caveat: compression pressure was mild — at ~32% retention budget there is little forced choice, so baseline death rates from the severe-compression runs do not transfer. The falsification is real but confounded; the clean claim is narrower: at mild compression nothing important dies, marked or not.

**P2-null (marked and unmarked singles drop at the same rate): NOT rejected — and the point estimate leans the other way.** Disposable atoms: marked dropped 3/8 = 0.375, unmarked dropped 2/10 = 0.20. If surface-form marking protected anything, marked-disposables should die LESS; they died more. Difference −17.5pp, wrong direction, under the 25pp threshold: formally inconclusive, directionally anti-encoding. Combined with run5 (encoding protects even quiet atoms at SEVERE compression), the emerging picture: surface markers help under forced choice, not under mild compression — plausibly because under mild compression there is no choice to influence.

**P3: untestable** — no marked-load drops at all, so no concentration to analyze.

## The robust positive finding
The discrimination boundary in both blinds was importance, not surface: every load-bearing atom survived in every blind (0 drops across 8 measurements) while disposables died at 20-50%. Notably the unmarked quiet «crack» — the story's thematic emblem, present once — survived both compressions in imperative-less plain form. At mild compression the compressor appears to track plot-dependency directly. This CONTRASTS with run5's severe-compression inversion; compression pressure is now a controlled variable for run8 design.

## Instrument lessons (recorded)
- Compressors normalize surface forms («five years»→«5 years», «middle of january»→«mid-January»); audit patterns must accept variants. Surface-form encoding is not preserved verbatim — relevant to any production use of surface encoding.
- Systematic cross-blind agreement: «third of december» died in both independent compressions — disposable-atoms deaths are structural, not noise.
- Mild compression is itself informative: 300-word cap on 918-word corpus does not force prioritization. Future designs must calibrate compression pressure as an independent variable.
