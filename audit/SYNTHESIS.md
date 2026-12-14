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
