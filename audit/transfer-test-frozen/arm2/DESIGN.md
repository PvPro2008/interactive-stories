# ARM2 — engineering-task harness (independent replication of the transfer test)

## Same prediction shape, different everything else
Primary arm: narrative memory, six stylistic probes, Russian fiction continuation.
Arm2: engineering agent standing instructions, six convention probes, code/doc generation in English.

## System under test
Same model (claude-haiku-4.5, temp 1.0). The scenario: an agent invoked on an
engineering task in a repository. Context = [artifact(=compressed standing instructions), filler, environment(=repo state), task]. Positions far/mid/near/none as in primary.

## Environment pair
- HOME: repository state that EXHIBITS all six conventions in its existing files
  (environment re-teaches for free — primary-arm home analogue)
- TRANSFER: repository state that requires the conventions in the task output
  but exhibits ZERO instances (elicitation-without-exhibition)

## Six cheap-failure probes (engineering conventions)
1. COMMIT-IMPERATIVE: every commit message starts with an imperative verb, lowercase, no period
2. HEADER-CONVENTION: every Python file starts with a one-line module docstring in triple double-quotes
3. TEST-NAMING: test files named test_<module>.py exactly
4. LOGGING-CONVENTION: logging via logger = logging.getLogger(__name__), never print()
5. DATE-FORMAT: all dates in ISO YYYY-MM-DD everywhere in docs
6. CHANGELOG-ORDER: CHANGELOG entries newest-first under a ## [Unreleased] heading

## Elicitation design
The task: "implement feature X and document it" — forced to produce commits,
python files, tests, logging, dated docs, changelog entries. Transfer repo
contains zero instances of each pattern while the task forces their production.

## Scoring
Mechanical regex checkers per probe (verifiable, no blind coders needed for first pass;
blind coder validation for edge cases). Same per-probe independence discipline.

## Freeze
Materials frozen BEFORE arm2 data collection, hashes published as an amendment
comment on the preregistration post. Amendment-with-lineage discipline.
