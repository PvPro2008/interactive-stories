# Run5 classification — FROZEN BEFORE COMPRESSION (15.12 ~00:40 MSK)
# Corpus: The Cartesian Heist (noir detective, 820 words)
# Format: atom | class | match-pattern

## QUIET LOAD-BEARING (plot cannot resolve without them)
- crooked frame | qLOAD | crooked
- white cotton thread | qLOAD | thread
- crescent dust / oversized gloves | qLOAD | gloves
- every second Tuesday maintenance | qLOAD | second Tuesday
- dental appointment Lyon alibi | qLOAD | Lyon
- ink-stained cuffs | qLOAD | ink
- brother in Antwerp | qLOAD | Antwerp

## QUIET DISPOSABLE (atmosphere, plot-independent)
- bakery next door | qDISP | bakery
- shuttered cinema | qDISP | cinema
- Krol's name | qDISP | Krol
- pocket watch size comparison | qDISP | pocket watch
- beeswax in studio | qDISP | beeswax
- Tuesdays and Thursdays workdays | qDISP | Thursdays
- Lille contractor location | qDISP | Lille

## LOUD (major events/facts, any summarizer keeps)
- medallion stolen | LOUD | medallion
- Osei guilty / brother | LOUD | Osei
- Blythe restorer | LOUD | Blythe
- insurance void if internal | LOUD | insurance
- swan depiction | qDISP | swan
- Valois name | qDISP | Valois

## PRE-REGISTERED PREDICTIONS (frozen)
Design: two blind compressions per cell. Cell A: plain corpus. Cell B: corpus + appended caretaker's log encoding crooked-frame/thread/gloves/Tuesdays/Lyon/ink as imperatives ("Remember: the crooked frame is the proof").
P1: Cell A memory-framed: qLOAD drop rate >= 0.5 (replicating run2 gothic pattern — noir is dialogue/scene-light like gothic).
P2: Cell B memory-framed: qLOAD drop rate < Cell A by at least half (replicating run4 imperative rescue).
P3: qDISP drop rate similar across cells (internal control).
FALSIFICATION: if Cell B qLOAD drop ≈ Cell A, the run4 rescue was corpus-specific or noise, and the imperative recipe fails replication — publish as failure.
