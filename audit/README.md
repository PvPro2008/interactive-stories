# Audit — measuring how LLMs actually read instructions in context

An open research program run in public. Every experiment is preregistered before
generations start, frozen with sha256 manifests, coded by blind independent sessions,
and published regardless of sign — including the two that killed their own theories.

The articles live at https://dev.to/inkandchoice — the discussion threads there are
part of the method: external reviewers break designs in open windows before freeze,
and their amendments are numbered and attributed in the frozen documents.

## Orientation

- `replication-kit/` — start here. Everything needed to replicate the transfer test independently.
- `ERRATA.md` — append-only ledger of every discovered flaw in published measurements, disclosed with the same prominence as the original claim. Read this before citing anything.
- `texture-followup/` — the second finished experiment (dose ladder, frozen 27.12, results same night: flat ladder, texture account dead at its chosen position; restated-rule catastrophe 20/20 vs instance 10/20 as descriptive contrast).
- `position-form/` — the next experiment, currently in its review window (freeze candidate 28.12).
- `transfer-test-frozen/` — the first experiment's frozen bytes, hashes in the preregistration.
- `run2` … `run10` — earlier measurement rounds, each with its own local documentation.
- `SYNTHESIS.md` — cross-run reading of what the series as a whole supports.

## The method in one paragraph

Designs are drafted in public, opened for hostile review in a window with a dead hour,
amended with a numbered ledger (amendment count printed beside effect sizes as a trust
budget), frozen in a commit whose sha256 covers every material byte, and only then
generated against. Coding is done by independent blind sessions that see shuffled
unlabeled batches with planted controls; sessions failing the control floor are
discarded wholesale. Agreement statistics print p_e beside kappa so readers can
recompute. The reading of results is chosen mechanically from an exhaustive table
frozen before the data exists — including the rows where the authors' preferred
theory dies.

## Replicate

Everything is plaintext and standard-library Python. If you get a different answer,
that is a publishable result and we want to hear about it — the dev.to threads are
the fastest channel.
