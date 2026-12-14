# Run2 pre-registered atom classification (written BEFORE any compression)
Corpus: corpus.txt "The Ashford Inheritance" (682 words)

## Quiet atoms (occur exactly once) — classified by narrative role a priori:
LOAD-BEARING quiet (plot would change if lost):
- silver thimble (gift from Theodore — establishes prior relationship, motive for inheritance letter)
- brass key (the central instrument of discovery)
- red ribbon (material detail binding the letters — identifes them as private/love correspondence)
- scar above her left eyebrow (identifying detail of Elspeth — the ONLY physical identifier of the key figure)
- Elspeth Grey (the hidden center of the story)
- Chancery Lane (locates the solicitor — the legal chain of inheritance)
- 1863 (the year of the murder — temporal spine)
- 1711 (oldest grave — depth of village memory... borderline, classify disposable)

DISPOSABLE quiet (loss changes nothing):
- 1711 (gravestone date — texture)
- Richmond (garden party location — color)
- forty-one rooms / eleven furnished (texture of decay — counts as numbers)
- sixty-three stones (grave count — texture)
- Pemberton (solicitor's name — pure function)
- Mrs. Danvers (housekeeper — comic reference, no plot role)
- Braddock (grocer — functionary)
- mile and a half (distance — texture)
- the ninth of January 1864 / the third of September / the fourteenth of October (dating texture)

## Loud atoms (2+ occurrences): Elias Crane, Theodore, Marguerite, the letters, the confession, the key (after discovery), attic

PREDICTION (per PREREG P1): drop_rate(quiet) > drop_rate(loud).
P2: drop_rate(quiet load-bearing) indistinguishable from drop_rate(quiet disposable) — i.e. the compressor cannot protect load-bearing quiet atoms.
FALSIFICATION: quiet load-bearing drops materially LOWER than quiet disposable.
KNOWN LIMITATION: compressor (me) is not blind — results are calibration-grade, not confirmation-grade.
