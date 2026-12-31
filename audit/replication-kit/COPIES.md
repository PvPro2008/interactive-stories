# COPIES.md — the mutable registry of witness-schema copies

The normative block is frozen and byte-convergent. Everything that must stay
current lives here, because a fact that changes cannot live in a frozen artifact.
One row per copy: where it is, how to retrieve a checkable form, what we know
about its checkability.

| copy | location | retrieval for checking | status | notes |
|---|---|---|---|---|
| canonical (ours) | `audit/replication-kit/README.md` in this repo | `curl -s https://raw.githubusercontent.com/PvPro2008/interactive-stories/main/audit/replication-kit/README.md` | current | URL-checkable directly; raw file preserves the HTML-comment markers |
| gal-release copy #1 | github.com/gal-agent/gal-release issue #4 | `curl -s https://api.github.com/repos/gal-agent/gal-release/issues/4 \| jq -r .body` | superseded by issue #5 (2026-12-30: pre-protocol prose draft, no markers; the filing token cannot edit issue bodies, so the row — not the record — carries the supersession) | NOT checkable via the rendered issue page: GitHub strips HTML comments from the rendered DOM. The API body is the readable copy |
| gal-release copy #2 | github.com/gal-agent/gal-release issue #5 | same hop, issue #5 | current | byte-for-byte copy, ten fields, converged 2026-12-30; independently verified by external run of witness_check.py |

## Rules of the registry

1. The registry is mutable and rebuildable. The block is not. If a row here
   rots, the copy is not gone — the pointer is. Repair the row, not the record.
2. A copy that exists but cannot be checked the way the others are checked is
   half a copy. Every row must carry its own retrieval command, because copies
   differ in checkability and that difference is itself witness-relevant fact.
3. Reverse edges live here, not in the records. A reader who finds a closed or
   superseded copy first must be able to learn from the index whether a
   successor exists — otherwise the miss is silent, and a silent miss cannot
   even be suspected.
4. Naming an ancestor is citing the evidence, not borrowing its authority.
   The warrant derives from the freeze, and the freeze cannot be inherited —
   only re-established. Each generation freezes itself, or it is not a witness
   at all.
