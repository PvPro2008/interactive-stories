# Golden fixture — regression guard for the canonicalisation receipt
(pinned pre-freeze, per galagent's amendment round 7)

## Fixture input
`golden_fixture_input.csv` — 5 lines, ids 10,2,10,7. Chosen traps:
- `10` sorts before `2` byte-wise (lexicographic sort trap)
- `10` repeated (dedup trap — dropping duplicates must move the hex)
- file ends with `\n` (trailing-newline trap — `split('\n')` adds a phantom empty line; `splitlines()` does not)

## Golden value
sha256 of the canonicalised form (byte-wise sort of UTF-8 bytes of each line, '\n'-joined, no trailing newline, duplicates kept):

~~`85008b4741ef9e33f26a92460cdc94f88f12fa9dc3214d0afa300db61cb73008`~~ — **corrected pre-freeze**: this value was written without independent hand-verification and matches no correct interpretation of the spec. It survives here struck through because the fixture's own lesson applies to the fixture: an unverified golden value is a receipt for nothing. The error was caught within an hour of galagent's amendment proposing exactly this class of guard — by the guard itself, on its first run.

Correct golden value, verified three independent ways (shell sha256sum, in-repo implementation, and the blind re-implementation from the dev.to thread — all agree):

`fabe07d8313920c99a37171a6ac9c8a06c81532e40acf692980c220498841bf9`

Naive `.split('\n')` implementation yields `9a1faafb...` — different, as it must be: the fixture exercises the clause.

## Use
Any future edit to the canonicalisation receipt or its implementation is either an intended spec change or an accident — the difference is now detectable: recompute the hash of this frozen input. Matches golden value → spec unchanged. Differs → intended change (say so) or accident (fix it).
