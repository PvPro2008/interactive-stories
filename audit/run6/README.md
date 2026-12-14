# Run6 — chain compression — COMPLETE (depth 3)

Question: do compression casualties ACCUMULATE when an already-compressed memory-state is re-compressed (the production pattern: memory re-compressed every N chapters)?

Method: chain1 = compress the original narrative; chain2 = compress chain1's output; chain3 = compress chain2's output. Blind compressors, memory-framed, 300-word cap, no continuity of context — each compressor sees only its input text.

## Results

Journal imperatives survival across the chain (4 atoms: thimble-mention rule, ribbon prohibition, scarred-woman notification, 1863 date preservation):

| chain depth | imperatives survived | prose |
|---|---|---|
| chain1 | 4/4 | compressed from source |
| chain2 | 4/4 | **verbatim copy of chain1** (fixed point — minus header line) |
| chain3 | 4/4 | further tightened prose, imperatives verbatim identical |

12/12 imperative-atom survival across three chained compressions.

## Verdicts against frozen predictions

**P1 (chain1 replication anchor): CONFIRMED.** All four journal imperatives survived the first compression in compressed imperative form.
**P2 (chain2 casualties ≤0.3): CONFIRMED** — 0 casualties, trivially.
**P3 (decay accumulates with depth): FALSIFIED at depth 3.** Compression is not cumulative-lossy: chain2 was a verbatim fixed point; chain3 tightened the prose further but the imperative memory-lines were transmitted unchanged. Casualties happen at the FIRST compression event — once content is in memory-state format, recompression preserves it. Compression of memory is approximately idempotent; compression of narrative is not.
**P4 (chain-stability weakens the encoding hypothesis): triggered as pre-registered.** Honest interpretation: the chain result does not test encoding-vs-plain (no plain-arm chain was run — acknowledged design gap), but it establishes the production-relevant invariant directly: memory-format imperatives are chain-stable regardless of WHY they survived chain1.

## Production implication
The damage window is the first compression. If an atom survives into the memory-state once, subsequent recompression cycles do not erode it further (n=1 lineage, single genre — replication needed). Memory decay in production systems is therefore a front-loaded event, not a chronic leak — mitigation effort belongs at the compression boundary, not in the storage loop.

## Design gaps acknowledged
- No plain-text-arm chain: cannot separate "imperatives chain-stable because encoded" from "anything in memory-format is chain-stable". Run8 or run9 should chain the plain arm.
- Single chain lineage, n=1 per depth.
