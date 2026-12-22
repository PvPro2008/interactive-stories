# Temporal/causal linker density under compression (run9 texture arm)

Mechanical measurement, no graders. Russian linker inventory (28 forms: когда, потому что, поэтому, затем, сначала, чтобы, если, иначе, прежде, после, потом, так как, из-за, пока, до того, после того, наконец, сперва, вслед, итак, значит, тогда, раньше, теперь, с тех пор, ведь, ибо).

## Results (linkers per 100 words)

| text | arm | words | linkers | per 100w |
|---|---|---|---|---|
| full corpus | baseline | 3029 | 52 | 1.72 |
| TEX-A | severe_r1 | 438 | 2 | 0.46 |
| TEX-B | severe_r2 | 450 | 5 | 1.11 |
| TEX-C | length_matched_r1 | 404 | 4 | 0.99 |
| TEX-D | length_matched_r2 | 414 | 0 | 0.00 |

Blind decode chain: T# → TEX-X → arm (tex_blind_mapping.json, seal 1550bbc5...).

## Reads

- Every compressed text below baseline density; lm-r2 has zero temporal/causal connectives in 414 words.
- Asymmetry with noun texture: inventory CONCENTRATES under compression (0.5 → 2.5/100w), connective DILUTES-TO-ERASES (1.72 → ≤1.11). Opposite directions under the same pressure.
- Replicate variance large (severe spans 0.46–1.11); n=2 per arm; single-digit counts — wide intervals, direction consistent.
- Confound registered: per-100w density across a 7x length gap mixes style with compression; length-matched arm is the control and lands in the same place.

## Verification note

TEX-D zero confirmed manual-read: pure register document ("мир, правила, итог"), events present, order mostly present, causal joints replaced by semicolons — grammatical marking that order MATTERS is gone.
