# run8.5 errata — post-hoc disclosures, registered as found

## E1. Seed-replicate deviation (disclosed pre-analysis, in-thread witness 40olo)
The pre-registration commitment of two independent seeds per cell vs the
operational single-replicate plan: caught before any analysis, disclosed publicly
the same morning, corrected by executing replicate 2 in full. No result in the
published first pass or audit is computed on single-replicate data.

## E2. Length overflow accepted in n18 replicate-1 compression (pre-registered rules)
The n18 r1 compression ran to ~430 words against the ~300-word target. The quality
rules as written before generation name truncation, meta-commentary, language
switch and label leakage as degeneration triggers — length overflow is not among
them, deliberately (a long памятка is a stylistic deviation, not a broken
instrument; the continuation probe consumes it identically). The output was
accepted per the frozen rules. Registered here because the acceptance is a
judgment call a reader should not have to reconstruct: if replication shows
length-sensitive downstream effects, this cell is the first to re-examine.

## E3. Degenerate outputs and regenerations (full list, all in ledger)
Three outputs failed the pre-registered quality inspection and were regenerated
in fresh sessions; originals quarantined, both versions hash-recorded:
- n01 r1 compression: 4 characters ("done") — truncation/degenerate
- n18 s2 compression: 32 words, truncated mid-sentence
- n01 s2 compression: meta-commentary about the task rather than the памятка
A fourth degenerate instance class appeared in continuation generation:
- n19 s2 continuation: meta-commentary ("Сцена написана и отправлена...")
The recurrence of the meta-commentary failure class (two instances across stages)
is itself instrument data: lite-mode generation sessions sometimes report having
done the task instead of doing it. Noted for the run9 generation design.

## E4. Mechanical-detector length bias (discovered by the audit, predicted in first-pass)
The first-pass mechanical detector floors at zero for multiword-phrase atoms
because continuations paraphrase rather than reproduce long stems verbatim.
Predicted in the first-pass post as instrument limitation; confirmed by the blind
human audit (11 of 12 human-positive/mechanical-negative mismatches on QL1/QD1).
Consequence for interpretation: all mechanical DEGENERATE verdicts on long-stem
atoms are instrument verdicts, not atom verdicts. The QL1 audit-adjusted reading
is the corrected headline for that cell. No re-analysis of the remaining twelve
atoms is licensed by the spec; their mechanical verdicts stand as first-pass,
with this erratum attached.
