# Run6 pre-registration — chained compression
Frozen: 15.12.2026, ~02:30 MSK, before any compression run.

## Question
Does imperative-encoded protection survive CHAINED compression? Production memory compresses repeatedly: summary of summary of summary. Run4/5 tested single compression only.

## Design
Take run4's imperative-encoded Ashford corpus. Compress once with memory framing (as in run4). Then feed THE OUTPUT SUMMARY to a fresh blind compressor with the same memory-framed instruction. Repeat for a third generation. Chain depth 3.

Cells:
- chain1 = memory compression of original imperative corpus (= run4 replication, sanity anchor)
- chain2 = memory compression of chain1 output
- chain3 = memory compression of chain2 output

Blind compressors: independent lite sessions, same recipe as run4/5, structured output.

## Frozen predictions
P1: chain1 qLOAD drop = 0.0 (replication anchor — if this fails, run4 doesn't replicate and the chain test is moot)
P2: chain2 qLOAD drop <= 0.3 (protection partially survives re-compression because compressed instructions are still instruction-shaped)
P3: chain3 qLOAD drop > chain2 drop (decay accumulates — each compression round converts some instructions to facts, and facts die)
P4 (falsification condition): if chain1 drop = 0 AND chain3 drop = 0, the protection is chain-stable and the decay hypothesis is wrong — publish that.

## Atom audit
Same audit5-style mechanical matching against the Ashford load-bearing atom set (thimble, ribbon, scar, etc. per run4 classification).
