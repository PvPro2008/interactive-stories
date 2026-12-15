#!/usr/bin/env bash
# verify_chain.sh — stranger-side verification of the ingest hash chain.
# Implements CHAIN_SPEC.md verdicts: empty = no chain yet (exit 0, silent);
# torn last line reported as TORN (distinct from CHAIN BREAK); bytes as written.
# Usage: verify_chain.sh <ingest_hashes.log>
set -euo pipefail
LOG="$1"
if [[ ! -s "$LOG" ]]; then
  exit 0  # empty = no chain yet, print nothing
fi
# torn check: last byte must be newline
if [[ $(tail -c1 "$LOG" | xxd -p) != "0a" ]]; then
  echo "TORN at last line: missing trailing newline (transport damage or crash mid-append, not tampering)"
  exit 2
fi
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
echo "chain OK: $N lines verified; head hash: $PREV"
