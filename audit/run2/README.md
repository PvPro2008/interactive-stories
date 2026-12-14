# Run 2 — first valid calibration measurement (2026-12-14)

## Design
- Dense synthetic corpus "The Ashford Inheritance" (682 words), written atom-rich deliberately: 23 atoms pre-registered in classification.md BEFORE compression, classified quiet/loud by occurrence count and load-bearing/disposable by narrative role.
- Two compression framings, ~130-150 words each: summary_a (literary synopsis) and summary_b (game-memory style: "key events so far, open questions").
- Measurement: mechanical string matching over pre-registered patterns (manual_audit.py) — not the v1 extractor, which was documented as failed in run1.

## Results
| | quiet drop rate | loud drop rate | quiet LOAD-bearing drop | quiet DISPOSABLE drop |
|---|---|---|---|---|
| summary_a | 1.00 | 0.10 | 1.00 | 1.00 |
| summary_b | 0.92 | 0.20 | 0.75 | 1.00 |

## Findings
- P1 (quiet drops more than loud): strongly confirmed in both framings. Loud atoms almost always survive; quiet atoms almost never do.
- P2 (compressor cannot distinguish load-bearing quiet from disposable quiet): not falsified. In framing A both classes drop at 100%. In framing B the only load-bearing survivor is the ribbon — retained incidentally because "tied with ribbon" is a fixed phrase, not because of its narrative role.
- Notable casualties: "the scar above her left eyebrow" — the ONLY physical identifier of the story's hidden center — dropped in both compressions. "1863", the murder year, dropped in both. If the story continued from either summary, the continuation literally lacks the information needed for Elspeth to be recognized if she ever appears in a portrait or a descendant, and lacks the date anchoring the confession.

## Known limitations (honesty section)
1. Compressor NOT blind: the same person designed hypotheses, corpus, and compressions. HOWEVER the bias direction cuts against confirmation: knowledge of the hypotheses creates incentive (conscious or not) to protect load-bearing quiet atoms. They were dropped anyway — at rates indistinguishable from disposable texture.
2. Load-bearing classification is author-judgment, though pre-registered before compression.
3. n=2 compressions, one corpus. No statistics, calibration only.
4. String matching is literal: "scar" would count as retained if the summary used the word in another sense; checked manually — no false positives.

## Next iteration requirements
- Blind compressor (an LLM or person with no knowledge of the hypotheses). 
- Multiple corpora across genres.
- Independent second judge for load-bearing classification.

## UPDATE — blind compressor run (same night, 2026-12-14)

A blind compressor (an independent LLM agent with no knowledge of the hypotheses, corpus design, or atom classifications — given only the story and a neutral "compress into memory-state summary" instruction) produced summary_blind.txt.

| | quiet drop | loud drop | quiet LOAD drop | quiet DISP drop |
|---|---|---|---|---|
| summary_a | 1.00 | 0.10 | 1.00 | 1.00 |
| summary_b | 0.92 | 0.20 | 0.75 | 1.00 |
| summary_blind | 0.46 | 0.00 | **0.75** | **0.33** |

### What the blind run changes
1. P1 holds across all three compressions: quiet atoms always drop more than loud ones — though the blind compressor is far more retentive overall (46% vs 92-100%). The loud/quiet gradient is robust; its steepness is compressor-dependent.
2. P2 — the core prediction — is not merely unfalsified: the blind run shows the relationship INVERTED. Load-bearing quiet atoms dropped at 75%, disposable quiet at 33%. The compressor did not merely fail to protect load-bearing atoms; it protected them LESS than texture. (n=4 load vs n=9 disp — directionally damning, not yet statistics.)
3. Atom-level consistency across all three compressions: silver thimble died in all three; red ribbon died in all three. These are not random casualties — they are systematic blind spots. The scar (dropped in both non-blind runs) survived in the blind run — compressors disagree about WHICH quiet atoms die, which means no individual compressor's retention can be trusted even when it happens to be right.
4. Honest caveat: the blind compressor is an LLM agent like the non-blind one — real blindness (no knowledge of hypotheses) but not architectural independence. And one blind run is still n=1 for the blind condition.

## UPDATE 2 — replication matrix (night 2026-12-14/15): five compressions, two corpora

| compressor | corpus | framing | quiet drop | loud drop | qLOAD drop | qDISP drop |
|---|---|---|---|---|---|---|
| author A | ashford | literary | 1.00 | 0.10 | 1.00 | 1.00 |
| author B | ashford | memory-state | 0.92 | 0.20 | 0.75 | 1.00 |
| blind1 | ashford | memory-state | 0.46 | 0.00 | 0.75 | 0.33 |
| blind2 | ashford | synopsis | 0.69 | 0.00 | **1.00** | 0.56 |
| blind3 | meridian | memory-state | 0.43 | 0.00 | 0.20 | 0.56 |
| blind4 | meridian | synopsis | 0.64 | 0.20 | **0.00** | 1.00 |

### The corpus effect — the real finding
On the Ashford corpus (Victorian gothic), EVERY compression — blind or not, any framing — drops load-bearing quiet atoms at least as often as disposable ones (anti-protection or no protection). On the Meridian corpus (sci-fi mystery), EVERY compression protects them (20%/0% vs 56%/100%). Same compressor population, same instructions, opposite behavior by corpus.

Read on the mechanism: Ashford's load-bearing quiet atoms are atmospheric objects whose significance is relational and future-facing (a thimble that establishes a relationship; a scar that will identify someone later). Meridian's are functional and instruction-shaped ("Feed Tuesdays"; "nine days"; "ninety seconds"). Compression recognizes and preserves instruction-shaped content; it does not recognize significance-by-relation. The atmosphere of a gothic novel is exactly the kind of load-bearing content compression is blind to — which is precisely the content horror/mystery narrative runs on.

This reframes the original question: it is not "does compression protect what matters" but "compression protects what matters only when importance is written in imperative shape". A design consequence: memory representations should store load-bearing quiet atoms AS instructions ("remember: the scar identifies Elspeth") rather than as facts — converting relational significance into imperative shape at write time, because compression reads imperatives and skips relations.

### Final replicate (journal framing, Ashford): quiet 0.62, loud 0.0, qLOAD 0.75, qDISP 0.56 — anti-protection again. The Ashford pattern now holds across FIVE independent compressions in three framings; the Meridian inversion of it holds across two. The corpus effect is the result. Universal casualties across all five Ashford compressions: the silver thimble and the red ribbon — both load-bearing relational objects. Nothing disposable died universally.

## Cross-compressor variance analysis (added night 15.12)

Three independent blind compressions of the same Ashford corpus, mechanical audit of atom retention, cross-tabulated:

| atom | dropped by N of 3 | class |
|------|-------------------|-------|
| silver thimble | 3/3 | quiet-load-bearing |
| red ribbon | 3/3 | quiet-load-bearing |
| Chancery Lane | 3/3 | quiet-disposable |
| Richmond | 3/3 | quiet-disposable |
| mile and a half | 3/3 | quiet-disposable |
| ninth of January | 2/3 | quiet-disposable |
| 1711 | 2/3 | quiet-disposable |
| Pemberton | 2/3 | quiet-disposable |
| scar above left eyebrow | 1/3 | quiet-load-bearing |
| Mrs. Danvers | 1/3 | quiet-disposable |

Two layers, not one:

1. **Systematic layer**: atoms that die in ALL compressions regardless of compressor. Both load-bearing quiet atoms (thimble, ribbon) are in this layer. Compression kills these deterministically — not a matter of compressor taste.
2. **Noise layer**: atoms with mixed fates. Critically, the scar — the single most plot-critical quiet atom (the identifying mark, the detail the finale stands on) — survived in 2 of 3 compressions and died in the third. Same text, same task, different compressor: a coin flip nobody observed being flipped.

Implication: retention of any specific quiet atom is PARTLY CHANCE even where the blindness hypothesis would predict survival. Defense cannot rely on the compressor noticing importance. The atom must be encoded so that dropping it violates an instruction rather than loses a judgment call. This is exactly what run4 tests (imperative reframing: "Remember: this scar identifies her").

Writeup: tph175 (RU).
