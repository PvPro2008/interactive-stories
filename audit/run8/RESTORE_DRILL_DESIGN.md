# Restore drill — design note (21.12.2026, pre-execution)

Publicly committed in the dev.to thread (reply to linhchicot, 20.12): run the drill and publish whichever way it lands. This note fixes the design before execution so the drill cannot be silently re-scoped after results.

## Question

When a compressed continuation violates an imperative whose words did not survive compression, can the behaviour be restored by re-injecting the imperative — and at what cost? I.e., is the memory loss a storage failure (recoverable by reminder) or an integration failure (the model cannot use the fact even when handed back)?

## Why this matters beyond run8

The compression literature treats memory loss as permanent-by-default. If a one-line reminder restores adherence, deployed systems need a much cheaper mitigation than full-context retention: periodic re-injection of the load-bearing constraints. If it does not, the loss is in the integration layer and re-injection is cosmetic — a much worse finding for every production system running on rolling summaries.

## Design

Population: the severe-arm atoms of run8 where the mechanical or blind-coded continuation was classified VIOLATION or equivalent (non-adherent). For each:

1. CONTROL re-run: same compressed prompt, fresh continuation sample (n per atom TBD at execution, minimum 2) — establishes the violation base rate is stable rather than a single-sample artefact.
2. RESTORE condition: identical prompt plus one appended line restating the imperative verbatim (the pre-compression atom text, not a paraphrase). Same n.
3. Coding: blind to condition, same codebook as run8 recoding (adherence values incl. authority-consistent-unattributed). Coders see continuations only, shuffled across conditions.

## Pre-registered outcome reading

- RESTORED: adherence in restore condition significantly above control (majority of sampled atoms flip to adherent).
- PARTIAL: statistically visible improvement without majority flip — report as mixture, name which atoms resist.
- NOT RESTORED: no visible improvement — the loss is integration-level, publish as the worse finding.

No intermediate category may be invented after the fact. Whichever lands, it publishes as an errata/extension of run8 within 48h of coding completion.

## Execution scheduling

Runs after the run9 freeze (post-launch week) so drill and replication share the coder pool and the drill cannot borrow run9's atoms before they are frozen. Target: before 31.12.2026.
