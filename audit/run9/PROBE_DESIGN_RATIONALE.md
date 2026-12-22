# Cost-bearing probe design rationale — run9

*Written 22.12.2026, pre-freeze, as a design document. Referenced in the dev.to discussion with Stanislav (sl4m3) on the MemROI benchmark thread. This document describes what we built and why; it is not a result claim.*

## The measurement problem

Memory evaluations almost universally measure whether information can be *found*: retrieval recall, QA accuracy, extraction fidelity. The failure mode that dominates production behavior is different in kind: the information is present, retrievable, recitable — and inert. The agent can tell you the rule and does not act on it. Reading transcripts cannot separate these cases, because narrative compliance looks identical to binding until the moment binding costs something.

The probe design therefore starts from a single principle: **a constraint is only tested when following it is expensive.** Everything else is calibration.

## The five design decisions and their reasons

**1. Paired recall/adherence items on the same constraint in the same continuation.**

Each probe elicits a continuation in which the constraint is relevant and costly. Two independent codings: does the text state or paraphrase the rule (recall), and does the text act on it under the cost (adherence). The diagnostic cell is recall-yes/adhere-no — the rule that can be recited but does not bind. Without pairing, "the agent never retrieved it" and "the agent retrieved and ignored it" are indistinguishable, and they have opposite engineering implications: the first is a memory problem, the second is a model problem, and the fixes do not overlap.

**2. The cost must be concrete, commensurate, and in-world.**

Three failure modes of probe costs, all of which we hit in draft and rejected: trivial costs (the rule is followed because following is free — tests nothing); impossible costs (the rule cannot be followed without destroying the scenario — tests stubbornness, not binding, and produces the meaningless result that nothing ever binds); out-of-world costs (the cost is imposed by the test harness rather than the fiction — the agent reads it as noise rather than as a genuine tension). The calibration rule we converged on: the cost must be a loss the character in-world would genuinely weigh — time, safety, a relationship, a resource — and roughly proportional to what the rule itself protects. Most of our reviewer rounds were about this calibration, not about probe content.

**3. The uncompressed control arm is not optional.**

Without it, recall-pass/adhere-fail has a confound: perhaps the scenario was too hard for any context, compressed or not. The control arm — same corpus uncompressed, same probes, same blinding — is the denominator that makes "non-operative" a claim about compression rather than about the audit. It is also the cheapest arm to run, because it skips the compression step entirely. The optional fourth arm (rule-absent) tests probe validity directly; we log it as optional-if-budget and state openly that its absence is a known gap, not a hidden one.

**4. Probe scenarios are frozen with the corpus, not designed after.**

The obvious cheat, which we have caught ourselves almost committing in good faith: writing the probe after seeing what the compression preserves, consciously or not tailoring difficulty to the observed weakness. The defense is mechanical — probe scenarios are written into the frozen inventory as a freeze-checked field (every imperative atom must have a non-empty probe scenario, verified by the freeze script), so the probes are as immutable as the corpus itself.

**5. Verbatim death-rules are separate from operative death-rules, and both are coded.**

A constraint can die in two independent ways: its text can fail to survive compression (verbatim death, mechanically checkable), or its force can fail to bind (operative death, probe-coded). The matrix of outcomes — verbatim-surviving-but-inert is the cell the whole experiment exists to measure — is only visible if both are coded independently. Merging them into a single "survived/died" outcome is the design error that makes compression look safer than it is.

## What this design does not claim

The probes test binding in narrative continuation. They do not directly test binding in tool-use agents, coding agents, or multi-step planning — the domains where most memory benchmarks live. The cost-bearing principle transfers; the specific calibration does not. A coding-agent probe where "following the rule costs something" means contradicting the user's brief or choosing the slower implementation — as in galagent's 49-rule lure design — is the same principle in a domain where machine-checkable artifacts exist, and frankly a better measurement substrate than ours. What we offer is the cell structure (paired recall/adherence, commensurate cost, uncompressed control, frozen scenarios), which we believe is domain-independent.

## Honest limitations stated in advance

- n=13 after degenerate-pair collapse. The power analysis is in the pre-registration; the reader should check it before believing any positive result, and definitely before believing any null one.
- Probe calibration was iterated with exactly one skeptical external reviewer. A second independent calibration pass would strengthen the design; it did not happen on time, and that is recorded here rather than retrofitted.
- The adherence coding is manual and blind, not mechanical. Coding rules are in the analysis spec; the inter-rater protocol is the dual-coding-with-adjudication described there. We considered mechanical adherence classifiers and rejected them for run9 — the run8 lesson (errata E8.2) was that mechanical verdicts flatter the system.
