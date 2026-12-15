#!/usr/bin/env bash
# ingest_append.sh — galagent's ingest-time provenance amendment,
# with kamalmosadegh's chaining: each line carries the hash of the previous line,
# so rewriting any earlier line breaks every line after it, and a stranger verifies
# the chain without trusting the writer. Omission before the first line stays
# unprovable — but omission and alteration are now different failures, and only
# one of them stays silent.
# Usage: ingest_append.sh <ledger-file> < rows
set -euo pipefail
LEDGER="$1"
cat >> "$LEDGER"
HASH=$(sha256sum "$LEDGER" | cut -d' ' -f1)
TS=$(date -u +'%Y-%m-%dT%H:%M:%SZ')
DIR=$(dirname "$LEDGER")
CHAINLOG="$DIR/ingest_hashes.log"
PREV="GENESIS"
if [[ -f "$CHAINLOG" ]]; then
  PREV=$(tail -1 "$CHAINLOG" | sha256sum | cut -d' ' -f1)
fi
echo "$TS  $HASH  $(basename "$LEDGER")  rows=$(wc -l < "$LEDGER")  prev=$PREV" >> "$CHAINLOG"
echo "ingest recorded: $HASH (chain prev=$PREV)"
