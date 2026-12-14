# Run5 — noir factorial replication, COMPLETE (15.12 ~03:10 MSK)

Corpus: «The Cartesian Heist» — 820-word noir detective. Load-bearing quiet atoms: the clues (crooked frame, restoration thread, oversized gloves, brother in Antwerp, Blythe's perfectionism, Osei's ink-stained cuffs, second Tuesday).

## Full factorial matrix (2x2: encoding × compression purpose)

| cell | qLOAD drop | qDISP drop |
|---|---|---|
| plain-mem | 0.143 | 0.889 |
| plain-syn | 0.286 | 0.889 |
| imp-mem | **0.0** | 0.778 |
| imp-syn | 0.143 | 0.889 |

## Pre-registered predictions — verdicts

- **P1 (plain-mem qLOAD >= 0.5): FALSIFIED.** 0.143. Inversion does not replicate in noir.
- **P2 (imp-mem <= plain-mem/2): CONFIRMED.** 0.0 vs 0.143. Rescue replicates cross-corpus perfectly.
- **P3 (controls at baseline in all cells): CONFIRMED.** qDISP 0.78-0.89 everywhere.

## Root cause of P1 falsification (measured, post-hoc)

Mention counts in noir corpus: crooked frame 9x, thread 4x, gloves 4x, perfectionism 2x, ink 2x, second Tuesday 2x, brother 1x. Detective craft repeats its clues — atoms classified quiet by design intent are loud by measurement. **Quietness is a measurable property of the text, not of experimenter intent.**

## Secondary findings

- Encoding halves casualties even in synopsis compression (0.286 plain vs 0.143 imp) — direction consistent with theory, small-n caveat.
- Memory compression gentler than synopsis for plain atoms (0.143 vs 0.286) — same direction as gothic.
- In noir, plot-synopsis cannot afford to drop clues: they ARE the plot. Genre structure interacts with compression purpose.
