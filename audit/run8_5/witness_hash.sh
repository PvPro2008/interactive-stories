#!/usr/bin/env bash
# witness_hash.sh — one file in, one hash out.
# Emits the sha256 of the file's LAST LINE, newline included when the file
# includes it (bytes as written). This is the witness-posting primitive:
# the published head hash of an append-only ledger must be reproducible by
# any stranger holding the same file, with no trust in the publisher's tooling.
# Usage: witness_hash.sh <ledger-file>
set -euo pipefail
if [[ ! -e "$1" ]]; then
  echo "ERROR: file does not exist: $1" >&2
  exit 4
fi
if [[ ! -s "$1" ]]; then
  echo "ERROR: file is empty — no last line, no head hash" >&2
  exit 5
fi
tail -n1 "$1" | sha256sum | cut -d' ' -f1
