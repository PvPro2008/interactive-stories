# Causal-agent coding spec — DRAFT v1 (23.12 early night)
# To be frozen BEFORE any re-injection generation runs, blind to all continuation outcomes.
# Committed publicly in 5339936 at 00:08 UTC.

## Construct
An atom's violation mechanism is encoded as a CAUSAL AGENT in the scene when the text represents the mechanism of a potential violation as an entity with causal power — e.g. «печать превращает» (the seal transforms), «погасший фонарь стоил» (the extinguished lighthouse cost) — versus encoded as a passive state, a bare prohibition, or a rule without mechanism.

## Coding question (per atom, blind to outcomes)
"Does the corpus encode the mechanism by which violating this atom's constraint produces consequences as an active causal agent within the scene?"
- YES: the mechanism is personified/agentified — it acts, transforms, costs, punishes.
- NO: the mechanism is absent, passive, or purely normative («нельзя, потому что нельзя»).

## Instrument discipline
- 3 independent blind raters (house minimum — constant-function lesson)
- raters see only the atom's corpus context windows, no outcomes, no arm labels
- disagreements adjudicated blind
- atom-by-atom results committed to repo BEFORE re-injection generation

## Registered prediction (from 5339936, 23:50 UTC)
Residual drift in the re-injection experiment (b)-cell will concentrate in atoms coded causal-agent=YES, because those atoms re-derive their texture from the scene itself rather than from the injected paragraph.

## Context-window extraction procedure (v1, 00:28 UTC)
1. Anchor = the atom's rule name or its first mention in the frozen corpus.
2. Window = all corpus sentences that mention the rule, its rationale, or its violation, extracted as whole sentences (never partial), up to 400 characters before and after each mention; overlapping windows merge.
3. Raters receive windows stripped of chapter labels and ordering shuffled per atom, so severity of narrative position is invisible.
4. Extraction is mechanical (regex on rule-name aliases fixed at freeze) — the extraction script commits to repo with the spec, so the windows are reproducible byte-for-byte.

## Edge-case rules (v1, 00:28 UTC)
- Mechanism implied but not agentified («отмель» — the shoal exists but does not act): NO — physical causation without agentive encoding in the TEXT is passive. The coding question is about textual encoding, not physics.
- Mechanism agentified in a sentence separate from the rule mention: counts YES if within the extracted window — the window procedure exists precisely to make this rule mechanical.
- Historical precedent («сожгли кредит на трёх пристанях»): the actor is the human party, not the mechanism — NO unless the mechanism itself is the encoded causal force (precedent is evidence, not agency).
- Personified consequences («пристань видела, чем это кончается»): the witness is agentified but the MECHANISM is not — NO. Code the violation mechanism only.
- Mixed atoms (mechanism partly agentified, partly passive): raters answer YES only if the agentified encoding carries the central causal claim; otherwise NO, and the rater writes one sentence noting the mix — these notes publish.
- [ ] galagent review round on the spec itself BEFORE freezing (he co-designed; circularity freeze requires his read)

## KEY OPERATIONALIZATION INSIGHT (00:10 UTC):
The purpose paragraph in galagent's sense maps naturally onto the corpus's own design: the corpus explicitly separates rules (the board: «вырезано на доске») from reasons (the book/oral tradition: «причины жили в книге, в устной передаче»). The re-injection manipulation = re-injecting the RATIONALE material (the book's reasons for the rules) verbatim vs compressed vs absent. This is exactly what compression eats in practice — and the corpus is thematically ABOUT this separation, which makes the experiment and the artifact self-describing.

## RATIONALE EXTRACTION MAP (verified in frozen corpus 00:12 UTC):
- Солтмаут: «её днище расходится, затопит весь ряд» (ch3) — mechanism as physical agent
- Западные ворота: «там отмель, о чём знает каждый, кроме чужих кормчих» (ch4) — passive state
- Печать совета: «однажды ставшая на счёт печать превращает долг в повод для спора» (ch4) — AGENTIFIED («печать превращает»)
- Братья Пилц: «они уже сожгли кредит на трёх пристанях ниже по реке» (ch5) — historical precedent
This is the causal-agent variance the coding needs: same grammatical role (rule rationale) but different mechanism encodings.
