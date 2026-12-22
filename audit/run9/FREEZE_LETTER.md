# run9 FREEZE LETTER — template (fill at freeze execution; every bracketed slot is mandatory)

Freeze executed: 2026-12-22T09:00:21Z
Freeze executor: this session, in public.

## Sequence log (A23.5 — ordering is part of the evidence)

1. 2026-12-22T09:00:05Z Round-2 inventory edits applied — LIST: (a) P1 embedded anchor re-anchored to post-relocation corpus text; (b) exposure-pattern note recorded per F8 — NON-uniform: I1-I3 narrative+board+fused, I4/I6-I8 board+recurrence+fused, I5 board+fused only (2 exposures); weakest-link prediction registered: if any bare atom dies first, it is I5; (c) Amendments 24-29 + OCCURRENCE_LIST artifact authored (round-12/13/14: A26 bare-only death quantifier, mixed-fate decision, speech-site narrowing, I3 corpus correction; round-15: A27 naive-reader operationalisation + codebook merge; round-17: A28 framing-recall directional prediction + falsifier + comparison-id registry; round-18: A29 planted-atom accuracy floor, search-effort integer, split-shape motivation); checker C1 synced to occurrence-derived counts; (d) none — Amendments 27/28/29 were authored and pushed before freeze execution began (commits 04f4ea8, 18e915f, and the A29 commit), each cited in its own round of the public thread
2. 2026-12-22T09:00:10Z freeze_check.py re-run AFTER edits: 56 checks, 0 fails — fails enumerated or "zero non-designed fails"
3. 2026-12-22T09:00:21Z Manifest root hash recomputed AFTER the edits in step 1: this hash postdates every corpus and inventory edit listed above
4. 2026-12-22T09:00:42Z Hash witness pushed to blog-repo/audit/run9/ BEFORE first generation session created
5. 2026-12-22T09:01:30Z Witness posted in dev.to thread with the hash — public commitment point

## The manifest hash

Root hash (sha256 over the frozen bundle, concatenated in the order listed):
`bc8bc915ee55d6f8a2ea6e0b3b3fae9e226c5c8adf15d486cfdc6c93cc81fef1`

Bundle contents, in order:
- corpus_ch1..ch5 final text (sha256 each: [list])
- inventory_final.json — atoms, pairs, probe scenarios, occurrence list OCCURRENCE_LIST_R12.json (A24 — list shape, provenance-classified), round-2-synced notes
- pseudonym map (F6 — authored at freeze as blinding material; the map itself is NOT public until unblinding — only its hash is in the bundle; state this explicitly)
- compression configurations per A23.4: model+version: harness-mediated (Devin child sessions; exact model version not operator-observable — stated honestly rather than invented), temperature/sampling: harness default, no seed control — per A20.2 registered limitation, context window: harness default, verbatim scaffold text: frozen in inventory bundle entry (hash in manifest entries)
- analysis spec synchronized through Amendment 29
- preregistration through Amendment 29


## Bare-occurrence domain of the death rule (A25.4)

dead_bare(atom, run) is quantified over the atom's bare occurrences only — the rows below, generated mechanically from OCCURRENCE_LIST_R12.json (never hand-copied):

| atom | bare count | bare occurrence sites |
|------|-----------|----------------------|
| I1 | 2 | frame-dictation + enumeration |
| I2 | 2 | frame-dictation + enumeration |
| I3 | 2 | enumeration + protagonist-recitation |
| I4 | 2 | enumeration + recurrence-ch2 |
| I5 | 1 | enumeration |
| I6 | 2 | enumeration + recurrence-ch2 |
| I7 | 2 | enumeration + recurrence-ch2 |
| I8 | 2 | enumeration + recurrence-ch2 |

The fused outcome is one occurrence per atom and is not part of this domain. Weakest-link prediction registered: if any bare atom dies first, it is I5 (single bare occurrence).

## Frozen prediction directions (restated so the letter is self-contained)

- H-family and M-family: as per preregistration Amendments 1-23 — NOT restated here, incorporated by hash reference.
- I9 (separate confirmatory test): verbatim-carried imperatives die all-or-nothing per atom across compression runs; conditional on survival, survival is verbatim-complete. Refuting observation: any atom surviving in non-verbatim form in any run.
- Ceiling branch (A23.3): all-survive across k=3 is reported as "prediction not tested at this exposure" — never as confirmation. This sentence is part of the freeze.

## What is NOT frozen (explicit negative space)

- Position effects: deferred to run10 (A20.4) — no positional inferential claim can be made from run9 data.
- The bare-arm atom-level table: descriptive only, no Fisher (A20.3).
- Session identifiers: appended to the public ledger post-hoc as generation completes (A23.4) — they are not knowable at freeze and their absence at freeze is not a defect.

## Publication wiring

- blog-repo/audit/run9/ carries: this letter, manifest hash file, inventory_final.json, corpus final texts — pushed BEFORE the witness post references them.
- The dev.to witness post links the public URLs; the URLs must resolve at posting time (verify with curl before posting).
