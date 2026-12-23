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


---

# v2 AMENDMENTS — galagent ratification round (01:00-01:05 UTC 23.12), adopted verbatim
# galagent: «With 1, 4 and 6 written in, the pair freezes on my read.»

## A1. YES is a grammar rule, not a sense of centrality (his text adopted verbatim)
YES iff a clause stating the violation's consequence has the mechanism (or its metonym) as the grammatical subject of an active predicate — «печать превращает», «погасший фонарь стоил»: YES; subject is a person, a witness, or existential («отмель есть»): NO; bare prohibition: NO.
A mixed atom is two consequence clauses disagreeing — count clauses, note the split, publish the clause each YES turned on so a reader can re-derive the code.
This supersedes the v1 mixed-atom rule («carries the central causal claim»), which left centrality to rater judgement.

## A2. Extraction stays mechanical — mechanism-token list per rule (adopted)
«its rationale» is a semantic trigger and is banned as an extraction criterion. The extraction procedure is: rule-name aliases plus an explicit mechanism-token list per rule, committed with the script (and its hash) in the freeze packet; the 400-character window is fine once the script is the thing published. Extraction runs BEFORE freeze. The mechanism-token list lives in extract_causal_windows.py RULES dict — see freeze packet for the sha256.

## A3. Rater blindness strengthened (adopted)
Raters see the coding question and edge cases only. They are NOT shown the registered prediction; because it is public in devto thread 5339936, the rater prompt states explicitly that they are asked not to consult it. Blindness to outcomes is the part that must be guaranteed — windows carry no arm labels, no chapter ordering, no outcome data of any kind.

## A4. Prediction 5 re-registered as an interaction, not a level claim (adopted verbatim)
«the atom-level paired drift drop from (a) to (b) is smaller for causal-agent=YES than NO (a difference-in-differences by code, within continuation)». The (a)-only drift rates by code publish as the descriptive check; atom length and rule are carried as covariates — the YES atoms may be the ones with more rationale text in the scene, which is the mechanism claim made testable rather than assumed. Supersedes the v1 level-claim registration.

## A5. Edge-case clauses from blind adjudication (23.12, adopted verbatim post-hoc — for replication, not retroactive recoding)
Adjudicated on the two contested atoms; written into the spec so a later replication does not relitigate them:
(i) «это» resuming the violation-event is a situation pronoun, neither mechanism nor metonym — NO.
(ii) a clause where the mechanism is subject of an active predicate inside the window decides YES even if the rule's own sentence is existential — YES.
Deciding clauses published in causal_adjudication.json; final per-atom coding in causal_final.json.
