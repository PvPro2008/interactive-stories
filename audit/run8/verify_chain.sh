#!/usr/bin/env bash
# verify_chain.sh — stranger-side verification of the ingest hash chain.
# Usage: verify_chain.sh <ingest_hashes.log>
# Exits 0 if every line's prev matches the hash of the previous line, 1 otherwise.
set -euo pipefail
LOG="$1"
PREV="GENESIS"
N=0
while IFS= read -r line; do
  N=$((N+1))
  ACTUAL=$(awk '{print $NF}' <<< "$line" | sed 's/prev=//')
  if [[ "$ACTUAL" != "$PREV" ]]; then
    echo "CHAIN BREAK at line $N: expected prev=$PREV got $ACTUAL"
    exit 1
  fi
  PREV=$(sha256sum <<< "$line" | cut -d' ' -f1)
done < "$LOG"
echo "chain OK: $N lines verified"
