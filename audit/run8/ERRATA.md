# RUN8 ERRATA — post-freeze log

Frozen at 16.12 00:00 UTC (tag run8-freeze). Compressor-facing materials are immutable.
This file is the ONLY post-freeze mutable document: every analysis-side change, disclosure
or discovered flaw is appended below with a timestamp. Never edit entries — append only.

Format: `YYYY-MM-DD HH:MM UTC — what changed or was discovered, and why`

---

(nothing yet — file created pre-freeze as the designated errata channel)

## Erratum 16.12.2026 (pre-unsealing, in response to external audit by Qingfeng in the dev.to thread)

1. CHAIN_SPEC under-specification: `rows=N` in ingest_hashes.log was undefined. Definition
   (now also on the package page): count of non-empty lines in run8_data.ledger at ingest
   time; all line types count, including verdict-batch entries. This erratum is dated and
   the spec text itself is not edited in place.
2. The package page did not state that artifact files referenced in the ledger are sealed
   until unsealing (19.12) rather than missing. Page corrected 16.12 with seal status,
   closing head 8ffce1c3b6c58906116c458f711c8deec21ccaad7c95aa82d7580d25615db74f, and the
   unsealing date.
3. Witness-protocol gap acknowledged: the rows=35 head was never posted when it superseded
   rows=26. Head-posting protocol for future runs adopted in run8_5/PREREGISTRATION.md
   commitment 6.
