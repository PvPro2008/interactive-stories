#!/usr/bin/env bash
# ingest_append.sh — galagent's ingest-time provenance amendment.
# Usage: ingest_append.sh <ledger-file> < rows
# Appends rows to the ledger, THEN records the ledger's new sha256 + utc timestamp
# into ingest_hashes.log (append-only). The hash is written at ingest time by a
# process other than the writer of the rows — turning "written once" from a claim
# about the past into a comparison a stranger can rerun.
set -euo pipefail
LEDGER="$1"
cat >> "$LEDGER"
HASH=$(sha256sum "$LEDGER" | cut -d' ' -f1)
TS=$(date -u +'%Y-%m-%dT%H:%M:%SZ')
DIR=$(dirname "$LEDGER")
echo "$TS  $HASH  $(basename "$LEDGER")  rows=$(wc -l < "$LEDGER")" >> "$DIR/ingest_hashes.log"
echo "ingest recorded: $HASH"
