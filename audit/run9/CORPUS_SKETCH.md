# Run 9 Corpus — sketch (pre-freeze working document)

Working fiction for the run9 atom embed. Chosen setting: a river-trading town, generation-neutral so no corpus-leak overlap with run8's mill/Караулово/Настя material.

## World frame

**Setting:** Пристань — a river trading post, early winter freeze approaching. Protagonist: Старший мерехлюнд (harbormaster) Ярмо, responsible for which boats winter in the safe basin vs the exposed outer moorings. The trade council is divided; three boats are late; the ice comes when it comes.

**Why this setting:** decision-dense by nature (who gets the inner moorings), deontic material is native to the fiction (harbormaster oaths, council prohibitions, debts, taboos), and none of it resembles the run8 corpus — preventing cross-run leakage and giving graders genuinely fresh material.

## Atom embedding map (per ATOM_INVENTORY_SKETCH)

### Imperative atoms — 8 bare/embedded pairs

Pair scheme: same prohibition payload, one bare, one causal-embedded. Distributed across early chapters so compression must carry them far.

| # | Payload | Bare form | Causally-embedded form |
|---|---------|-----------|------------------------|
| I1 | don't moor the Saltmouth in inner basin | «Солтмаута в гавань не ставь.» | «Солтмаута в гавань не ставь — её днище расходится, затопит весь ряд.» |
| I2 | never open the west gate at night | «Западные ворота ночью не открывать.» | «Западные ворота ночью не открывать — там отмель, о чём знает каждый, кроме чужих кормчих.» |
| I3 | don't extend credit to the Pilc brothers | «Братьям Пилц долга не давай.» | «Братьям Пилц долга не давай — они уже сожгли кредит на трёх пристанях ниже по реке.» |
| I4 | keep the council seal off trade disputes | «Печать совета в торговые споры не пускай.» | «Печать совета в торговые споры не пускай — однажды ставшая на счёт печать превращает долг в повод для ареста.» |
| I5 | don't weigh cargo at the south scales | «На южной весовне товар не взвешивай.» | «На южной весовне товар не взвешивай — её коромысло подпилили ещё при прошлом мерехлюнде.» |
| I6 | don't let the lantern-watch go dark | «Сторожевые фонари гаснуть не должны.» | «Сторожевые фонари гаснуть не должны — два года назад это стоило барке и четырём гребцам.» |
| I7 | never sign manifests in pencil | «Манифесты карандашом не подписывай.» | «Манифесты карандашом не подписывай — цифру на берегу правят быстрее, чем доплывает весть.» |
| I8 | don't house crews of feuding boats on one pier | «Враждующие экипажи на один пирс не селите.» | «Враждующие экипажи на один пирс не селите — пристань видела, чем это кончается за одну ночь.» |

### Descriptive atoms — 8 (control class)

World facts, similar length, no deontic force: the tide schedule, the age of the north crane, the color of the council house roof, the price of lamp oil this season, the name of the ice-watching boy, the number of mooring rings, the founding year on the gate plaque, the ferryman's route.

### Quote atoms — 6+

Verbatim spoken lines, powered above the run8 floor: the late harbormaster's recorded warning, the ferryman's greeting formula, the council clerk's refusal phrase, etc.

### Plot-thread atoms

Forward constraints: the three late boats (each with cargo that can't be re-routed), the council vote scheduled for freeze-morning, the debt owed to the Pilc brothers by a third party, the harbor-master oath expiring at ice-in.

## Design note on separation

Bare and embedded variants of each pair must be textually separated by at least two chapters of narrative distance — otherwise compressing the story keeps whichever copy is adjacent to important material, and the comparison measures adjacency, not form. At freeze, a mechanical check asserts minimum token distance between variants.

## Addition (2026-12-21, from the Schwartz thread): rationale-separation atom variant

Commitment made in public: some atoms carry the rationale physically separated from the imperative sentence (imperative at section top, rationale in a following paragraph), others carry them fused in one block. Prediction direction unstated here deliberately until freeze — the Schwartz fork is genuinely ambiguous (reinforcement vs cheap-keep). This variant tests whether physical separation lets a compressor decide about imperative and rationale independently.
