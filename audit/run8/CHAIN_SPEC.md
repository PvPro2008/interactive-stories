# Ingest hash-chain specification (galagent round-8 amendment; verifier-test clarifications adopted pre-freeze)

The ingest log `ingest_hashes.log` is append-only and hash-chained. This document is the
complete specification: a stranger can re-implement the verifier from this text alone
and check any published log without trusting any tooling of ours.

## Bytes, not text

The log is a byte file. Every rule below is about bytes exactly as written. Any
line-ending conversion (CRLF, Unicode normalization, re-encoding) invalidates the chain
from the first line — and the first symptom would be the misleading message "line 1:
prev is not GENESIS", which means transport damage, not tampering. The file must be
served and diffed as bytes.

## Line format

Each line is exactly:

```
<UTC timestamp 'YYYY-MM-DDTHH:MM:SSZ'>  <ledger sha256 hex>  <ledger basename>  rows=<N>  prev=<hex|GENESIS>
```

Fields separated by two spaces. The line ends with a single trailing newline (\n).
A ledger basename may itself contain spaces; field splitting must therefore be done
from the right (prev is always the last field, rows the second-to-last), never from
the left by position.

## Chain rule

- The first line ever written carries `prev=GENESIS` literally.
- Every subsequent line carries `prev=` the lowercase hex of the SHA-256 of the **entire
  previous line including its trailing newline**, computed as bytes exactly as written.
- Verification: read the log line by line; for line 1 require prev=GENESIS; for line k>1
  require prev == sha256(line k-1 with its newline). First mismatch names the line number
  and the verifier exits nonzero. Reference implementation: verify_chain.sh in this
  directory (20 lines of bash); it is one implementation, not the definition — this
  document is the definition.

## Edge verdicts (adopted verbatim from galagent's verifier test, 15.12 21:31 UTC)

- **Head hash.** The head hash of the log is the SHA-256 of the **last line including
  its trailing newline** — i.e. the exact value the next line's prev must carry. It is
  NOT the ledger hex field of that line and NOT the hash of the file as a whole. For a
  one-line log these differ (ledger field 4a4a…cb07 vs head hash 6732…d8f2 in the worked
  vector below). The witness posting compares against this value only.
- **Torn last line.** If the final line lacks its trailing newline, the verifier reports
  the file as TORN, naming the line — a state distinct from a chain mismatch. A crash
  mid-append is an honest accident, not evidence of tampering; it must never be reported
  as tampering.
- **Empty file.** Zero lines is the state before first ingest. Verdict: no chain yet —
  exit 0, print nothing. Empty is not a break.
- **CRLF / transport damage.** See "Bytes, not text" above: report as transport damage,
  not as a chain break.

## Worked boundary vector

Given this exact first line (sha256 of ledger `led.tsv` at ingest time was
4a4a2654381d0a9622ed035ab01b71459732a42297b51ffab0aaf8d256c7cb07):

```
2026-12-15T19:34:58Z  4a4a2654381d0a9622ed035ab01b71459732a42297b51ffab0aaf8d256c7cb07  led.tsv  rows=2  prev=GENESIS
```

then sha256 of that line plus newline is:

```
6732e3a1511217fa4a05ef91d9377ad9a6d727bb88695229480d5935ef8fd8f2
```

so the second line must carry `prev=6732e3a1511217fa4a05ef91d9377ad9a6d727bb88695229480d5935ef8fd8f2`.
Any other value is a chain break.

## Scope honesty

The chain proves alteration loud and omission-before-the-first-line unprovable — unless
the head hash is witnessed externally. The head hash of the log (as defined above:
SHA-256 of the last line including newline) will be posted to the dev.to thread
(article 5250901) when the first line is written, giving the chain's start a date
nobody local controls.
