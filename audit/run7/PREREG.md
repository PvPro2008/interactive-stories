# Run7 pre-registration — marked vs unmarked single-occurrence atoms
Frozen: 15.12.2026, ~02:30 MSK, before corpus construction. Publicly committed in dev.to thread 5250901 (reply to kamalmosadegh 3p9o8).

## Question
Does compression read future-dependency from SURFACE FORM, or only frequency? Run5 showed loudness (mention count) dominates survival. Open question: among equally-rare atoms (single occurrence), do atoms carrying surface markers survive better?

## Design
New corpus (genre TBD — not noir, not gothic; something neutral). Embed MATCHED PAIRS of single-occurrence quiet atoms:
- marked: carries proper name OR digit OR commitment verb OR imperative mood (mechanical pattern-match definition, no judgment)
- unmarked: same narrative position, same distance from end, no markers
Pairs matched for position/length. Half of each pair load-bearing, half disposable (2x2: marked/unmarked x load/disp).

Compression: memory-framed, blind compressors, same recipe as runs 4-6. Minimum 2 blind compressions.

## Frozen predictions (committed publicly before construction)
P1: unmarked single-occurrence atoms die at the decorative baseline (~75-90%) regardless of load-bearingness.
P2 (the null hypothesis we are testing AGAINST, per kamalmosadegh's sharpened form): marked and unmarked singles drop at the SAME rate. If marked survive measurably better (difference > 25pp across compressions), the compressor reads future-dependency from surface form, and protection becomes achievable through surface encoding alone.
P3: if marked-load atoms survive AND the survival concentrates in imperative/commitment markers rather than names/numbers, the signal is temporal-directedness, not lexical salience — sub-classification frozen now: names+digits = lexical class, commitment verbs+imperatives = temporal class.

## Falsification/ambiguity conditions
- If difference < 10pp: inconclusive at this n, replicate before concluding.
- Loudness confound control: ALL atoms single-occurrence by construction; verified mechanically before freezing corpus.

## Preliminary blind1 result (15.12 ~03:00 MSK) — n=1, do not conclude
T-load 0.0 (all survived, some surface-normalized: "5 years" for "five years", "mid-January" for "middle of january" — audit patterns updated to accept digit/word variants, itself a measurement lesson: compressors normalize surface forms), U-load 0.0 (crack), T-disp 0.5, L-disp 0.5, U-disp 0.2, controls 0.0.
Mild compression ratio (290/918 words) means high overall retention; discrimination shows in disposable classes. Awaiting blind2 before any verdict.
