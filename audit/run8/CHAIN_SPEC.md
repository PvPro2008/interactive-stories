# Ingest hash-chain specification (galagent round-8 amendment)

The ingest log `ingest_hashes.log` is append-only and hash-chained. This document is the
complete specification: a stranger can re-implement the verifier from this text alone
and check any published log without trusting any tooling of ours.

## Line format

Each line is exactly:

```
<UTC timestamp 'YYYY-MM-DDTHH:MM:SSZ'>  <ledger sha256 hex>  <ledger basename>  rows=<N>  prev=<hex|GENESIS>
```

Fields separated by two spaces. The line ends with a single trailing newline (\n).

## Chain rule

- The first line ever written carries `prev=GENESIS` literally.
- Every subsequent line carries `prev=` the lowercase hex of the SHA-256 of the **entire
  previous line including its trailing newline**, computed as bytes exactly as written.
- Verification: read the log line by line; for line 1 require prev=GENESIS; for line k>1
  require prev == sha256(line k-1 with its newline). First mismatch names the line number
  and the verifier exits nonzero. Reference implementation: verify_chain.sh in this
  directory (20 lines of bash); it is one implementation, not the definition — this
  document is the definition.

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
the head hash is witnessed externally. The head hash of the log will be posted to the
dev.to thread (article 5250901) when the first line is written, giving the chain's start
a date nobody local controls.
