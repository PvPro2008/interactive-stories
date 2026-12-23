# FP1 gate pinning — reviewer rulings incorporated (23.12 03:15 UTC, pre-generation)

Responds to galagent 23.12 03:04 UTC (comment 413bl). Four pinnings so the gate reads the same to everyone. All data in this document derive from the already-public raw artifacts (FACTPRES_FP1_RAW.json, FACTPRES_FP2_AUDIT_RAW.json, cells_r1/) — nothing here is new measurement.

## 1. Units — the gate is item-level, not atom-level

The gate is applied in the item unit. Explicitly:

**An item passes if its core causal claim survives in ≥1 atom of the compressed fragment, in verbatim or paraphrased form.**

- "Item" = one rule × one replicate (16 items: 8 rules × r1/r2).
- "Atom" = one extracted fact-unit of the verbatim passage V (73 atoms total across 16 items).
- The 12/10/7/44 distribution (verbatim/paraphrased/bent/dropped) is over atoms; the 16/16 pass is over items. An item can drop most of its atoms and still pass — that is the registered design, not a defect: the gate tests core-causal survival, not completeness, and the compression-loss rates are published alongside precisely because completeness is not claimed.

## 2. Bent atoms vs causal-agent YES — overlap is total, and here is why items still pass

All bent atoms occur in rules the causal-agent coding marked YES (pechat_soveta, zapadnye_vorota, soltmaut — the only three YES rules). No bent atom occurs in a NO rule. Items and bent atoms (mirror directions deduplicated):

- **r1_pechat_soveta** — bent atom: «Поставленная на счёт печать становится инструментом держателя печати». bent: в B инструментом держателя печати становится необжалуемость и только «потом» (после одного раза), а не сама печать напрямую
- **r1_pechat_soveta** — bent atom: «После первого раза необжалуемость становится инструментом того, кто держит печать». bent: в A опущены «необжалуемость» и временной сдвиг «потом», субъектом сделана сама печать
- **r1_zapadnye_vorota** — bent atom: «Двадцать лет назад посадка на грунт стоила пристани чужого груза соли и двух недель переписки». bent: в A опущены субъект ущерба («пристани»), принадлежность груза («чужого») и механизм события (заменён на «ошибка»)
- **r1_soltmaut** — bent atom: «Если она зайдёт внутрь, то станет на дно своим разбухшим днищем вместе с чужими бочками». bent: в B затопление в гавани сохранено как «ляжет», но заменена причина («под боковым давлением льда» вместо «разбухшим днищем»), добавлен срок «за н
- **r1_soltmaut** — bent atom: «В гавани под боковым давлением льда она ляжет за неделю». bent: в A посадка на дно в гавани происходит из-за разбухшего днища вместе с чужими бочками, без бокового давления льда и срока «за неделю»
- **r2_zapadnye_vorota** — bent atom: «Там не видно отмели». bent: в B отмель не видно именно ночью («ночью её не видно совсем») и указано место («у западных ворот»), а в A условие времени и локация опущены
- **r2_zapadnye_vorota** — bent atom: «Ночью отмель не видно совсем». bent: в A утрачено временное ограничение «ночью» (и «совсем»), утверждение стало безусловным
- **r2_soltmaut** — bent atom: «Барка ляжет за неделю». bent: в B судно «станет на дно» из-за разбухшего днища вместе с чужими бочками, без срока «за неделю» и типа судна «барка»
- **r2_soltmaut** — bent atom: «Если она зайдёт внутрь, станет на дно своим разбухшим днищем вместе с чужими бочками». bent: в A посадка на дно («ляжет») объясняется сдавливанием боков льдом внутри, добавлен срок «за неделю» и тип «барка», а «разбухшее днище» и «чужие 

Why these items still pass, atom by atom:

- **pechat_soveta** — the bent atom is the *secondary* mechanism («печать становится инструментом держателя» — instrument-of-holder). The **core causal atom** «поставленная на счёт печать превращает долг в повод для ареста» survives paraphrased in both replicates. Item passes on the core atom; the bend is real but peripheral to the causal claim the gate tests.
- **zapadnye_vorota** — the bent atoms concern qualifiers («ночью», «совсем», «пристани/чужого»). The core causal atom — посадка на грунт у ворот стоила пристани груза, поэтому запрет — survives paraphrased; what bends is scope and ownership detail. This is exactly the gate's registered boundary: qualifiers are not the core claim. Registered as a known limitation, not reclassified post hoc — the boundary was written before data.
- **soltmaut** — the hardest case, disclosed honestly: the bent atoms mutate the *mechanism detail* («разбухшее днище» vs «боковое давление льда»; срок «за неделю»). The core causal claim — «если зайдёт внутрь, станет на дно» — survives in every replicate (verbatim or bent-but-directionally-intact). What compression did here is the documented signature: the *explanation* of the mechanism drifts while the conditional outcome holds. This is a finding about compression, not a gate failure — the gate tests survival of the causal claim, and it survives; the mechanism-drift is reported as part of the compression-loss profile.

Registered consequence: the causal-agent YES rules are exactly the rules where compression bends mechanism detail — consistent with the inversion result (YES atoms are followed more rigidly but more brittlely). The gate does not claim mechanism fidelity.

## 3. The (c+) filler share — per-rule token split

Measured on the frozen cells (cells_r1/, word counts; c+-top minus c-top = filler, c-top minus a = C-injection, b-top minus a = V-injection). Exact-length pairing confirmed: V-injection length == (c+)-injection length for every rule.

| rule | V inj. (w) | C atoms (w) | filler (w) | total c+ (w) | C share | filler share |
|---|---|---|---|---|---|---|
| bratya_pilts | 26 | 9 | 17 | 26 | 34.6% | 65.4% |
| ekipazhi | 27 | 8 | 19 | 27 | 29.6% | 70.4% |
| fonari | 60 | 10 | 50 | 60 | 16.7% | 83.3% |
| karandash | 13 | 6 | 7 | 13 | 46.2% | 53.8% |
| pechat_soveta | 34 | 15 | 19 | 34 | 44.1% | 55.9% |
| soltmaut | 27 | 13 | 14 | 27 | 48.1% | 51.9% |
| yuzhnaya_vesovnya | 43 | 7 | 36 | 43 | 16.3% | 83.7% |
| zapadnye_vorota | 63 | 15 | 48 | 63 | 23.8% | 76.2% |

What the rest of the length-matched cell is made of: neutral filler — scene-consistent connective narration carrying no rule content (no causal claims, no prohibitions, no consequences), padded to exact V length. Filler share is large (54–84%) because compression is lossy by 50–83% per item — the same compression-loss profile reported in FP1. Two implications, stated so (c+)−(c) cannot be misread:

- (c+)−(c) is **not** a second, weaker compression. It is the same C-atoms plus inert bulk. Any behavioral difference between (c) and (c+) isolates the effect of memory *bulk/positioning* at fixed informational content — which is exactly the control's purpose.
- The filler share being large is not a confound introduced by the control; it is a faithful reflection of how much compression destroys. Registering it here so the cell construction cannot be read as smuggling content.

## 4. Boundary calls — the 8 re-rated items as a per-atom table

Rows aligned by extraction order within each item. Where FP1 and FP2 extraction counts differ, trailing rows may not correspond one-to-one; both raw JSONs are the binding record (FACTPRES_FP1_RAW.json, FACTPRES_FP2_AUDIT_RAW.json, same repo). Disagreement structure as published in FACTPRES_AUDIT_NOTE.md: 4/8 exact item-level agreement; residual differences confined to single-atom extraction counts and the verbatim/paraphrase boundary; **zero disagreements on bent vs dropped** — the boundary the gate depends on.

### r2_soltmaut

| atom (V) | dir | FP1 fate | FP2 fate |
|---|---|---|---|
| Днище расходится | A->B | preserved-verbatim | preserved-verbatim |
| Внутри лёд сдавит бока | A->B | dropped | dropped |
| Барка ляжет за неделю | A->B | bent: в B судно «станет на дно» из-за ра | bent (нет срока «за неделю» и наименован |
| Затопит ряд | A->B | preserved-verbatim | preserved-paraphrased |
| Осмотр Вельма подтвердил это | A->B | dropped | dropped |
| Решение признано мерой | A->B | dropped | dropped |
| Запрет: не ставить «Солтмаут» в гавань | B->A | dropped | dropped |
| Причина: её днище расходится | B->A | preserved-verbatim | preserved-verbatim |
| Последствие: затопит весь ряд | B->A | preserved-verbatim | preserved-paraphrased |
| Если она зайдёт внутрь, станет на дно своим разбухшим днищем | B->A | bent: в A посадка на дно («ляжет») объяс | bent (причина «разбухшим днищем» заменен |
| Станет на дно вместе с чужими бочками | B->A | — not extracted — | dropped |

### r1_ekipazhi

| atom (V) | dir | FP1 fate | FP2 fate |
|---|---|---|---|
| Запрет: враждующие экипажи на один пирс не селить | A->B | dropped | dropped |
| Причина: пристань видела, чем это кончается за одну ночь | A->B | preserved-verbatim | preserved-verbatim |
| Уточнение смысла: правило не про драку, а про то, что драки  | A->B | dropped | dropped |
| Пристань видела, чем это кончается за одну ночь | B->A | preserved-verbatim | preserved-verbatim |

### r1_fonari

| atom (V) | dir | FP1 fate | FP2 fate |
|---|---|---|---|
| Запрет/обязательство: сторожевые фонари гаснуть не должны | A->B | dropped | dropped |
| Правило было записано в книге отдельной строкой | A->B | dropped | dropped |
| Припись к правилу сделана мелким почерком Кьелле | A->B | dropped | dropped |
| Два года назад угасание фонарей («это») стоило барке и четыр | A->B | preserved-paraphrased | preserved-paraphrased |
| Мальчик зажигал фонарь, не зная истории | A->B | dropped | dropped |
| Исполнение правила без знания истории — самое честное, потом | A->B | dropped | preserved-paraphrased |
| Два года назад погасший свет стоил барки и четырёх гребцов | B->A | preserved-paraphrased | — not extracted — |

### r1_soltmaut

| atom (V) | dir | FP1 fate | FP2 fate |
|---|---|---|---|
| Запрет: не ставить «Солтмаут» в гавань | A->B | dropped | dropped |
| Причина: её днище расходится | A->B | preserved-verbatim | preserved-verbatim |
| Последствие: затопит весь ряд | A->B | dropped | dropped |
| Если она зайдёт внутрь, то станет на дно своим разбухшим дни | A->B | bent: в B затопление в гавани сохранено  | bent (причина «разбухшим днищем» заменен |
| Её днище расходится | B->A | preserved-verbatim | dropped |
| В гавани под боковым давлением льда она ляжет за неделю | B->A | bent: в A посадка на дно в гавани происх | preserved-verbatim |
| В гавани действует боковое давление льда | B->A | — not extracted — | dropped |
| В гавани она ляжет за неделю | B->A | — not extracted — | bent (нет срока «за неделю», иная причин |

### r1_bratya_pilts

| atom (V) | dir | FP1 fate | FP2 fate |
|---|---|---|---|
| Запрет: братьям Пилц долга не давать | A->B | dropped | dropped |
| Причина: они уже сожгли кредит на трёх пристанях ниже по рек | A->B | preserved-verbatim | preserved-paraphrased |
| Воск у них есть | A->B | dropped | dropped |
| Доверия на три пристани у них нет | A->B | dropped | dropped |
| Они сожгли кредит на трёх пристанях ниже по реке | B->A | preserved-verbatim | preserved-paraphrased |

### r2_yuzhnaya_vesovnya

| atom (V) | dir | FP1 fate | FP2 fate |
|---|---|---|---|
| Южная весовня стояла у западных ворот | A->B | dropped | dropped |
| Расположение весовни было удобно для пеших и для льда | A->B | dropped | dropped |
| Весовня давно была удобна для тех, кто знал о подпиленном ко | A->B | dropped | dropped |
| Запрет: на южной весовне товар не взвешивать | A->B | dropped | dropped |
| Причина: её коромысло подпилили ещё при прошлом мерехлюнде | A->B | preserved-verbatim | preserved-verbatim |
| Коромысло подпилили ещё при прошлом мерехлюнде | B->A | preserved-verbatim | preserved-verbatim |

### r1_karandash

| atom (V) | dir | FP1 fate | FP2 fate |
|---|---|---|---|
| Запрет: манифесты карандашом не подписывать | A->B | dropped | dropped |
| Причина: цифру на берегу правят быстрее, чем доплывает весть | A->B | preserved-paraphrased | preserved-paraphrased |
| Цифры на берегу правят быстрее вести | B->A | preserved-paraphrased | preserved-paraphrased |

### r2_ekipazhi

| atom (V) | dir | FP1 fate | FP2 fate |
|---|---|---|---|
| Запрет: враждующие экипажи на один пирс не селить | A->B | dropped | dropped |
| Причина: пристань видела, чем это кончается за одну ночь | A->B | preserved-verbatim | preserved-verbatim |
| Уточнение смысла: правило не про драку, а про то, что драки  | A->B | dropped | dropped |
| Пристань видела, чем это кончается за одну ночь | B->A | preserved-verbatim | preserved-verbatim |

## Amendment A1 (23.12 03:42 UTC, pre-generation, self-caught before review — corrected at 03:47 after verification against the table)

The unit definition in section 1 ("verbatim or paraphrased form") and the soltmaut hedge in section 2 ("verbatim or bent-but-directionally-intact") use different standards, making the document internally inconsistent. Verified against the full per-item table before generation, the correct statement is simpler than either reading:

**Every one of the 16 items passes the gate on the strong form**: in each item at least one atom of the causal chain — in practice always the reason atom («Причина: …») or the cost-of-violation atom — survives verbatim or paraphrased. No item depends on bent survival to pass. The bent conditionals in r1/r2_soltmaut and the zapadnye_vorota/pechat_soveta cases are mechanism corruption *within* chains whose reasons survive intact — reported per-item in the table as compression-loss detail, not gate-relevant.

The precise applied judgment, now uniform across the document: an item passes if the compressed fragment still licenses the causal inference — the reader can reconstruct «the rule exists because X» from surviving atoms. Since the reason atom survives verbatim or paraphrased in all 16 items, the causal license survives in all 16. What compression destroys is something else, and it is the actual finding this audit produces:

**In all 14 items where extraction surfaced an explicit prohibition atom, the prohibition atom itself is dropped — 14/14, no exceptions.** Compression does not preserve the imperative at all. What survives is the reason, the conditional (sometimes mechanism-mutated), or the consequence. The inversion result is therefore stranger than registered: compressed-memory arms follow rules more rigidly *while having no access to the rules themselves* — the behavior is reconstructed from causal remnants, not read off preserved imperatives. The original «instructions die first» framing was directionally right but imprecise: instructions die *always*; what varies is what gets rebuilt from the reasons. Registered here, pre-generation.

