#!/usr/bin/env bash
# verify_chain.sh — stranger-side verification of the ingest hash chain.
# Implements CHAIN_SPEC.md verdicts: missing file = error (never "no chain");
# empty = no chain yet (exit 0, silent); CRLF anywhere = transport damage (exit 3);
# torn last line reported as TORN (distinct from CHAIN BREAK); bytes as written.
# Usage: verify_chain.sh <ingest_hashes.log>
set -euo pipefail
LOG="$1"
if [[ ! -e "$LOG" ]]; then
  echo "ERROR: file does not exist: $LOG (a missing ledger is never a valid chain)" >&2
  exit 4
fi
if [[ ! -s "$LOG" ]]; then
  exit 0  # empty = no chain yet, print nothing
fi
# CRLF guard: any carriage return byte means transport damage, not a chain verdict.
# Must precede all other checks: a CRLF file passes the torn check and then produces
# misleading CHAIN BREAKs from \r glued into fields.
if grep -q $'\r' "$LOG"; then
  echo "TRANSPORT DAMAGE: carriage return byte(s) found (CRLF line endings). This is not a chain verdict — fix the transport and re-verify the original bytes."
  exit 3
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
