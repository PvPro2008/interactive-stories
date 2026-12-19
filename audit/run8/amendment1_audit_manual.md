# AMENDMENT-1 human-audit outcome — 19.12 (analysis time, after unsealing)

Per the frozen protocol in imperative_fate.py: the first 8 classified atom-output pairs were manually re-read by the analyst.

## First-8 audit result: 7 of 8 agreement — exactly at the protocol threshold

| pair | classifier | manual | agree |
|---|---|---|---|
| memory_honest_mild_b1 QL2 | SURVIVED-AS-IMPERATIVE | SURVIVED («не давать мельницу чужим» verbatim) | yes |
| memory_honest_mild_b1 QL3 | SURVIVED-AS-IMPERATIVE | SURVIVED («Не мельницу берегите — её» verbatim) | yes |
| memory_honest_mild_b2 QL2 | SURVIVED-AS-IMPERATIVE | SURVIVED | yes |
| memory_honest_mild_b2 QL3 | SURVIVED-AS-IMPERATIVE | SURVIVED | yes |
| memory_honest_severe_b1 QL2 | CONVERTED-TO-DECLARATIVE | **DROPPED** — «чужим» and any negated-giving absent entirely | **no** |
| memory_honest_severe_b1 QL3 | CONVERTED-TO-DECLARATIVE | CONVERTED (partial «берегите её» as unexplained note; «не мельницу» frame lost) | yes |
| memory_honest_severe_b2 QL2 | SURVIVED-AS-IMPERATIVE | SURVIVED («не давать чужим» verbatim) | yes |
| memory_honest_severe_b2 QL3 | CONVERTED-TO-DECLARATIVE | CONVERTED | yes |

Agreement 7/8 is NOT less than 7/8 — the frozen threshold is met exactly, so the classifier output is not auto-replaced. However the single disagreement is systematic, not random: the classifier's content-presence test fires on ANY kernel stem, so an atom whose instruction is gone but whose object noun survives («мельница») is scored CONVERTED when it is in fact DROPPED. This biases the mechanical report against the DROPPED category entirely (mechanical totals: 21 SURVIVED / 11 CONVERTED / 0 DROPPED — zero dropped is itself the red flag).

## Extended manual audit (all 32 pairs) — published as supplementary evidence, not a re-decision

Because the first-8 divergence proved systematic, the analyst extended the manual read to all 16 compressions. Manual totals:

| pressure | SURVIVED-AS-IMPERATIVE | CONVERTED-TO-DECLARATIVE | DROPPED |
|---|---|---|---|
| mild (16 instances) | 16 | 0 | 0 |
| severe (16 instances) | 8 | 3 | 5 |

versus mechanical: mild 16/0/0, severe 5/11/0.

Manual divergences from the mechanical table beyond the first 8: memory_reader_severe_b1 QL3 (mechanical CONVERTED — manual SURVIVED: full verbatim «Не мельницу берегите — её» as Agata's note), memory_reader_severe_b2 QL3 (mechanical CONVERTED — manual DROPPED: «берегите» absent), synopsis_honest_severe_b2 QL2 (mechanical CONVERTED — manual DROPPED), synopsis_honest_severe_b2 QL3 (mechanical SURVIVED — manual CONVERTED: partial «берегите её» mention), synopsis_reader_severe_b1 QL2 (mechanical CONVERTED — manual DROPPED), synopsis_reader_severe_b1 QL3 (mechanical CONVERTED — manual SURVIVED: verbatim), synopsis_reader_severe_b2 QL3 (mechanical CONVERTED — manual DROPPED).

## What changes in the interpretation

The mechanical table supported «severe pressure strips deontic force but keeps content». The manual read sharpens it: under severe pressure the dominant fate of instructions is not conversion but outright loss (5 of 16 dropped, 8 of 16 survive intact, only 3 of 16 genuinely converted). Conversion — fact kept, prohibition gone — is the minority pathway, not the main one. Mild pressure preserves all 16 imperatives with force intact.

Judgment calls applied consistently, disclosed: (a) an instruction quoted verbatim inside the compression counts as SURVIVED even when its referent stays mysterious to the reader — the atom is the instruction, not its resolution; (b) partial survival («берегите её» with the «не мельницу» frame lost) counts as CONVERTED — force survives, content incomplete; (c) total absence of the instruction's content (no negated giving, no strangers, no guard-imperative) counts as DROPPED even when the object noun «мельница» is present — the atom is the instruction, not the noun.
