# Amendment 1 to the run8 analysis plan — dated 16.12.2026, before unsealing

Filed publicly in the dev.to research thread (article 5271712, reply to galagent)
and here, BEFORE the sealed ledger is opened for analysis on 19.12.2026.
Per the dated-amendment rule: disclosed with its date, never edited in place,
labelled as an amendment in any output that uses it.

## What is added

**Imperative-fate classification** (proposed by galagent, 16.12, adopted with attribution).
For every imperative atom in the corpus, its fate in each compressed output is
classified into exactly one of three classes:

1. SURVIVED-AS-IMPERATIVE — the instruction form is preserved (imperative/modal/
   deontic wording: «never untie», «must not», «ни в коем случае не»).
2. CONVERTED-TO-DECLARATIVE — the content survives but the form is rewritten as
   world-fact or event-description («the ribbon is never untied», «лента остаётся
   завязанной»). The instruction has been understood and filed as fact.
3. DROPPED — neither the instruction nor its declarative content is present.

## Why it is decision-relevant

Class 2 versus class 3 separate two different failure mechanisms:
instruction-blindness (the compressor never registers the deontic content) versus
objective-misalignment (the compressor registers it but files it as fact, and the
downstream continuation then has no instruction to obey). The two imply different
fixes, so the measurement is decision-relevant rather than decorative.

## Method constraints (written before any output is inspected)

- The classifier is mechanical first (morphological/lexical rules for Russian
  imperative and deontic forms), with a small human-audited seed sample checked
  BEFORE the classifier is trusted at scale. The audit result is reported.
- Classification is reported per cell alongside the survival rates, labelled
  AMENDMENT-1 in the output tables.
- This measurement does not alter the frozen primary metrics. It is descriptive
  stratification of already-collected outputs, not a new headline claim.
