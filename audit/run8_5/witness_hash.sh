#!/usr/bin/env bash
# witness_hash.sh — one file in, one hash out.
# Emits the sha256 of the file's LAST LINE, newline included when the file
# includes it (bytes as written). This is the witness-posting primitive:
# the published head hash of an append-only ledger must be reproducible by
# any stranger holding the same file, with no trust in the publisher's tooling.
# Usage: witness_hash.sh <ledger-file>
#        witness_hash.sh --receipt <ledger-file>
#   --receipt prints the hash together with the exact command that produced it
#   and this script's own sha256, so a published witness carries its variant
#   with it and the reader never has to reconstruct which one was meant.
set -euo pipefail
mode=plain
if [[ "${1:-}" == "--receipt" ]]; then mode=receipt; shift; fi
if [[ ! -e "${1:-}" ]]; then
  echo "ERROR: file does not exist: ${1:-}" >&2
  exit 4
fi
if [[ ! -s "$1" ]]; then
  echo "ERROR: file is empty — no last line, no head hash" >&2
  exit 5
fi
h=$(tail -n1 "$1" | sha256sum | cut -d' ' -f1)
if [[ "$mode" == plain ]]; then
  printf '%s\n' "$h"
else
  selfh=$(sha256sum "$0" | cut -d' ' -f1)
  printf 'head_hash: %s\nproduced_by: tail -n1 %s | sha256sum | cut -d" " -f1\nscript_sha256: %s\nspec: last line bytes as written, newline included when present\n' "$h" "$1" "$selfh"
fi
