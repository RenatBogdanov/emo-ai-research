# NDP-010 — первичный landscape аудит измерений и новизны

**Статус:** exploratory evidence map, не систематический обзор  
**Дата первичной разведки:** 2026-12-25  
**Issue:** [NDP-010 #11](https://github.com/RenatBogdanov/emo-ai-research/issues/11)  
**Протокол:** [NDP-010 measurement validity protocol](research-tracks/NDP-010-measurement-validity-audit.md)

## 1. Решение по научной новизне

Широкая идея «разработать естественного, человекоподобного ИИ» не уникальна. В доступной литературе уже есть:
- validated user-experience instruments for artificial social agents (ASAQ);
- cross-domain conceptual synthesis of human–AI dialogue quality (HADQ);
- validated behavioural self-report of collaborative engagement (CI-Tex);
- multi-domain agent benchmarks (T1-Bench);
- longitudinal studies of developer workflows and human outcomes;
- NPC personality consistency architectures and multi-seed evaluation.

В частности, proposed NDP-009 Capacity × Alignment framing имеет прямое концептуальное сходство с HADQ Capacity × Alignment matrix. Карта 12 конструктов также пересекается с 19 ASAQ constructs/dimensions. Эти совпадения нельзя скрывать или подавать существующие идеи как открытие проекта.

**Следствие:** NDP-009 12-construct framework должен оставаться набором кандидатов, который нужно сверить, сократить, объединить или отказаться от него. Его не следует представлять как новую taxonomy без сравнения с ASAQ, HADQ и доменными инструментами.

## 2. Наиболее обоснованная потенциальная ниша

Вместо новой общей шкалы предлагается проверить переносимость и критериальную валидность существующих измерений:

> Какие меры взаимодействия сохраняют смысл и предсказательную полезность, когда интерактивный ИИ действует в разных ролях, и добавляют ли наблюдаемые поведенческие traces объяснительную/предсказательную ценность поверх субъективной оценки пользователя?

Три профиля остаются отдельными:
- developer/work agents — совместное решение рабочей задачи, общий контекст, correctness инструментальных действий, проверка и исправление;
- general assistants — прагматическая/социальная уместность, память и актуализация предпочтений, ремонт непонимания, автономия пользователя;
- NPC — характер/мотивы, continuity, lore/world-state grounding, player steering и игровые outcomes.

Потенциальный вклад, который ещё нужно доказать:
1. прозрачная карта валидированных измерительных инструментов с property-level psychometric/benchmark evidence;
2. cross-context transfer map между этими тремя ролями (а не только generic IVA/social-agent use);
3. bridge-validity protocol, который связывает воспринимаемое качество взаимодействия, наблюдаемое поведение агента и реальные task/player outcomes;
4. повторные/продольные сценарии там, где они содержательно нужны, не смешивая human psychological outcomes и agent behavioral properties.

Это research hypothesis, не установленный факт о приоритете.

## 3. Начальная карта ключевых работ

| Работа | Что уже закрывает | Какие ограничения важны для нашей задачи |
|---|---|---|
| Fitrianie et al. (2025), ASAQ, DOI 10.1016/j.ijhcs.2025.103482 | 19 constructs; long form 90 items, short form 24; covers believability (в т.ч. perceived human-like/natural behaviour), usability, performance, likeability, sociability, personality, acceptance, enjoyability, engagement, trust, alliance, attentiveness, coherence, intentionality, social presence, emotional experience, interplay. Reliability/validity/cross-validation examined. | Целится в человеческий опыт взаимодействия с artificial social agent. Авторы явно выводят из scope то, что предшествует/следует за interaction, включая context-specific process/outcomes. Responsiveness was not evaluated. Универсальность для developer tools/tool-using agents и реального поведения NPC нельзя предположить без проверки. См. §2 и discussion. |
| Marconi, Longo & Cabitza (2026), HADQ, DOI 10.3390/make8020028 | Integrative review 125 empirical studies (2017–2025); pragmatic, social-affective, accountability/inclusion dimensions; Capacity × Alignment × Levers × Outcomes; highlights turn-taking, repair, explanation and role framing. | Это ближайший conceptual overlap с NDP-009. Авторы прямо говорят, что framework is interpretive and not prospectively validated. Search was iterative/integrative, no fixed retrieval counts, not PRISMA-style; after initial co-author alignment coding done by one reviewer. Имеется agenda для longitudinal/cross-context field studies. Поэтому простое расширение HADQ до 3 product profiles не будет сильной новизной. |
| Zabel et al. (2025), CI-Tex, DOI 10.1016/j.ijhcs.2025.103587 | Behavioural self-report scale for user collaboration intensity with text conversational agents; two studies, total N=599; IRT; empirical reliability 0.87/0.84; cross-sample validation and convergence with voice-assistant collaboration. | Меряет поведенческую вовлечённость пользователя в совместную работу, не полноту/естественность поведения самого агента. Не заменяет logs/trace metrics и не доказывает перенос на NPC/gameplay. |
| Winata et al. (2026), T1-Bench, DOI 10.18653/2026.findings-emnlp.1929 | Multi-turn benchmark for interleaved agent tasks in 25 customer-facing domains; evaluates agent behavior, tool use and conversational quality; includes human judgments. | Сильный конкурент для широких multi-domain agent benchmarks. Нужно отделять task/capability evaluation от longitudinal identity, naturalness, relationship/context continuity и outcomes in deployed settings. До полного текстового извлечения эти границы предварительные. |
| Mitchell et al. (2026), Long-term Measurements, arXiv:2608.02491 | Argues for longitudinal human-outcome measurement; compares RCT, field-study and simulation paradigms; advocates measuring impact of interactions on people over time. | Это preprint/conceptual methods paper, не готовая валидированная scale или benchmark. Важная рамка: human outcomes — эффект воздействия системы, а не психологическое свойство самой модели. |
| Vella & Blincoe (2026), DOI 10.1145/3861343 | Six-month mixed-method longitudinal study of professional developers using AI coding assistants; 158 initial, 101 follow-up, 95 matched; task focus, productivity and developer experience. | Исследует влияние инструментов на workflow/experience разработчика, не naturalness/interaction quality конкретного agent. |
| Hamza, Siemon & Awan (2026), DOI 10.4230/LIPIcs.ESEM.2026.67 | Longitudinal behavioural study: 669 developers in 103 repositories, 228 controls, 11 metrics, difference-in-differences analysis of coding, tests and review around agent adoption. | Сильный пример объективных user/workflow outcomes и causal comparison; не measure of perceived agent naturalness or persona. |
| Damastuti et al. (2026), DOI 10.1016/j.entcom.2026.101257 | Ten-seed NPC simulation, personality profiles, pre-decision constraints and player nudges; objective measures of trait compliance and across-day decisions. | Авторы прямо заявляют, что ни один человек не оценивал traces. Это сильный architecture/behavioural compliance study, но не evidence of perceived believability or player experience. |

## 4. Начальный crosswalk: NDP-009 C1–C12 against existing instruments

Это не финальная оценка coverage. Она фиксирует гипотезы, которые надо проверить по полным текстам и item/metric definitions. **Partial** означает семантическое пересечение, но не эквивалентность операционализации.

| Candidate from NDP-009 | ASAQ overlap | HADQ overlap | What still needs direct measurement |
|---|---|---|---|
| C1 Pragmatic competence | Partial: usability, performance | Direct: capacity/task effectiveness/conversational competence | correctness of tool actions, constraint adherence, completion without hidden user repair |
| C2 Dialogue mechanics / synchronization | Unclear/partial: user-agent interplay and attentiveness | Direct: turn-taking, repair, handover, timing | event-level interruptions, latency decomposition, repair success, turn-yield traces |
| C3 Socio-pragmatic appropriateness | Partial: sociability, attentiveness, coherence | Direct/partial: alignment, contextual appropriateness, role framing | pragmatic violations and context-sensitive appropriateness in three distinct role types |
| C4 Stable/distinctive identity | Partial: personality presence/type, perceived human-like behaviour | Partial: role framing and coherent dialogue; not a dedicated longitudinal identity measure | trait/commitment stability and discriminability across sessions and context changes |
| C5 Memory/temporal continuity | Partial: coherence is adjacent, not a memory measure | Partial: continuity discussed, not operationalised as one validated memory construct | factual/temporal precision, preference updates, stale-memory error, source attribution across sessions |
| C6 Affective calibration | Partial: emotional experience / perceived emotional intelligence | Partial: social-affective layer, warmth | over/under-empathy, affect appropriateness, false emotional inference, user outcomes |
| C7 Agency/initiative/curiosity | Partial: intentionality, sociability, interplay | Partial: levers/alignment and dialogic initiative | useful initiative vs interruption cost, user override and acceptance, unrequested action rates |
| C8 Contextual evolution/adaptation | Partial: personality and coherence can be affected | Partial: alignment/adaptation discussed | stable-core vs adaptation, change-point response, preference update, role-context transfer |
| C9 Task/world grounding | Partial: performance, usability | Direct/partial: capacity and task effectiveness | state grounding, action-dialogue consistency, lore/state correctness, tool receipts |
| C10 Multimodal coherence/embodiment | Partial: human-like appearance, believability | Modality/voice are levers | speech/gesture synchrony, audiovisual coherence, modality-specific latency |
| C11 Reliability/recovery/boundaries | Partial: trust, coherence | Direct/partial: honesty, explanation, transparency, reliability | factual/action reliability, calibration, rollback, recovery and disclosure comprehension |
| C12 Collaboration/shared understanding | Partial: alliance, attentiveness, interplay | Direct/partial: alignment, coordination, role framing | shared-context accuracy, plan agreement, constraint carry-over, handoff and correction uptake |

Предварительный вывод crosswalk: несколько NDP-009 конструкций, вероятно, следует объединить или перевести из латентных construct-ов в наблюдаемые facets/metrics. Нет основания сохранять 12 как независимую факторную модель.

## 5. Ключевое различие: что именно измеряется?

Во избежание category errors, для каждой работы нужно определить target of measurement:

1. **Perceived agent properties:** например, believability, perceived personality, attentiveness.
2. **User interaction experience:** social presence, trust, engagement, perceived naturalness.
3. **Interaction process:** turn-taking, repair, clarification, collaboration traces.
4. **Agent/task performance:** правильность действий, memory retrieval/update, state grounding, tool correctness.
5. **Downstream human/product/game outcomes:** task completion, user effort, workflow change, player agency/enjoyment, retention.

Оценка одного уровня не заменяет остальные. Например:
- высокий ASAQ score не доказывает корректность tool actions;
- высокий agent benchmark score не доказывает, что пользователь чувствует взаимодействие как естественное;
- стабильность NPC traits в simulation не доказывает, что игроку персонаж кажется правдоподобным;
- изменение developer productivity не означает, что coding agent стал более естественным.

## 6. Что выглядит потенциально недоисследованным

На основании текущего seed set (не полной систематической выборки) наиболее перспективны следующие вопросы:

- **Criterion validity:** предсказывают ли perceived-quality шкалы конкретные task/player outcomes, а не только намерение продолжать взаимодействие или общий симпатичный образ агента?
- **Trace + rating triangulation:** дают ли observable traces (repair, context carry-over, initiative cost, verified action results) дополнительную объяснительную/предсказательную ценность сверх self-report?
- **Cross-role transfer:** какие меры, разработанные для ASA/IVA/chatbots, сохраняют определение и predictive validity в developer tools и NPCs?
- **Time and state transitions:** меняются ли результаты после нескольких сессий, ошибок, изменения preference/world state и смены задач?
- **Human vs synthetic criterion:** насколько LLM judge agreement относится к человеческому восприятию и реальному качеству взаимодействия?

Эти пункты являются кандидатами для дальнейшего поиска и экспериментальной проверки, не доказанными отсутствующими областями.

## 7. Что не следует заявлять как новизну

До завершения NDP-010 запрещено заявлять:
- что проект первым предложил общую теорию natural interactive AI;
- что 12 конструктов — новая или исчерпывающая taxonomy;
- что новая единая шкала нужна;
- что multi-domain agent benchmark-ов нет;
- что longitudinal HAI evidence отсутствует;
- что human-like behaviour само по себе повышает качество взаимодействия;
- что AI can be indistinguishable from human across contexts based on current evidence.

## 8. Предлагаемый путь к оригинальному результату

1. Завершить воспроизводимый scoping/evidence map по протоколу NDP-010.
2. Сократить/перегруппировать candidate constructs на основе existing instruments и operational definitions.
3. Выбрать общий набор измерений и по одному domain-specific module для каждой роли.
4. Предварительно зафиксировать bridge-validity design:
   - human perception instrument(s);
   - objective agent behaviour traces;
   - context-specific task/player outcomes;
   - repeated sessions or state changes;
   - independent human and automated evaluation separated;
   - one baseline and mechanism ablations.
5. Выбрать пилотный домен по доступности reproducible environment and ground truth; не пытаться валидировать все три профиля одним малым экспериментом.
6. Только после пилота решать, нужна ли новая метрика/шкала или существующих инструментов достаточно.



## 10. Supplemental reconnaissance: direct counterexamples and a narrower novelty boundary

**Supplemental search date:** 2026-12-25.  
**Status:** targeted web-index/citation reconnaissance after protocol freeze, not a formal database search. The following items are added to the pre-screen seed set and must be excluded from database-search retrieval counts unless explicitly recorded as citation-chased/web-discovered.

### 10.1 Developer/work agents: the gap is smaller than initially expected

**Dialogue-SWE-Bench (King & Flanigan, 2026; arXiv:2606.13995)** directly evaluates coding agents through multi-turn dialogue over repository tasks, using a persona-grounded simulated user. It includes dialogue naturalness and coherence metrics, plus human ratings of 360 dialogues. The LLM judge achieved weighted Cohen's kappa 0.70 for naturalness and 0.51 for coherence against human ratings. The benchmark also validates the goal-oriented behaviour of its user simulator using human annotation of 120 dialogues. Crucially, the authors report no clear relationship between dialogue naturalness and task resolution rate: capability and naturalness are not interchangeable. Its main limitation is domain coverage inherited from SWE-Bench Verified, which is skewed toward Python repositories and a limited set of issue types. See [methods/results](https://arxiv.org/abs/2606.13995).

**SWE-chat (Baumann et al., COLM 2026; DOI 10.52202/087202-0773)** provides real-world coding-agent traces rather than only curated benchmark tasks. The current proceedings snapshot reports 13,000 sessions, more than 138,000 user prompts and 893,000 tool calls; 49% of turns include corrections, failure reports or interruptions. The earlier arXiv v1 abstract reports smaller corpus counts (6,000 sessions; 63,000+ prompts; 355,000 tool calls; 44% pushback). These are two snapshots of an evolving corpus, not independent datasets. SWE-chat offers behavioural traces from real developer workflows, but the record is not itself a validated naturalness scale and does not provide a matched naturalness rating for every user turn/session. Coverage is limited to public/open-source repository activity; access, privacy and dataset terms require separate auditing before any data reuse.

### 10.2 NPC/game agents: human/player outcomes are already studied

**Poivet, Pelachaud & Auvray (2025; DOI 10.1109/TAFFC.2025.3590486)** report two experiments on NPC coherence/consistency and players' perceived intelligence/believability, combining questionnaires with behavioural and physiological measures. This directly contradicts any broad statement that player evaluation of NPC coherence/consistency has not been studied. Its transfer to generative LLM-NPCs is still uncertain because the study concerns controlled NPC design in a military-shooter context, not an open-ended LLM agent.

**Symbolically Scaffolded Play (Figueiredo & Elumeze, 2025; arXiv:2510.25820)** combines a small player-centred usability study (N=10; about 30 minutes per condition) with a synthetic LLM-judge evaluation. It reports role-dependent trade-offs: constraints can stabilise a quest-giver but reduce improvisational believability for suspects. The authors explicitly caution that the small student sample, multiple comparisons and first-play-only design make the study formative rather than definitive.

**Gholami & Yousefzadeh (CoG 2026; DOI 10.1109/CoG67430.2026.11778571)** compared two prompt-conditioned NPCs with 30 participants in a Unity escape-room task, collecting perceived intelligence, trust, believability, engagement and behavioural task logs. One character was rated higher in intelligence/believability, while the other was higher in trust, engagement and task success (26/30 vs 6/30). This is direct evidence that perceived intelligence/believability is not a sufficient proxy for user/player outcomes. However, conditions also differed in exit code, conversational policy and generation settings, so the contrast is confounded and cannot isolate one mechanism.

**Quach (2025 master's thesis)** evaluated 32 dialogue samples from four LLMs with 50 participants across coherence, personality expression, engagement, tone appropriateness and overall quality. Human and AI ratings showed weak positive correlations. This is useful grey literature, not peer-reviewed evidence; it is also based on short sample dialogue, not extended play.

**Sasaki et al. (Electronics 2026; DOI 10.3390/electronics15102030)** evaluated 32 OCEAN configurations across five scenarios and three models, with a human validation subset of 105 responses rated by 18 annotators. Most evaluation is automated/classification-based; human distinctions between stronger models are less clear. It measures personality cues in short generated dialogue, not in-game, longitudinal player experience.

### 10.3 Persona, memory and the evaluation of evaluators

**HEART-Bench (Peng et al., 2026; arXiv:2605.30058)** is a memory-grounded persona-consistency benchmark with 11 synthetic Big-Five characters, 1,000 autobiographical memories per character, 64 decision scenarios and 673 MCQs. Domain experts adjudicate candidate responses. On a matched 150-item subset, human annotators scored 80.8% vs 64.0% for the strongest model. It provides a meaningful synthetic criterion for memory-grounded persona decisions, but it is not a live user-agent conversation and does not validate downstream human experience.

**PersonaEval (Zhou et al., COLM 2025; arXiv:2508.10014)** evaluates whether an LLM judge can identify who is speaking in context, a prerequisite for assessing role fidelity. In a controlled comparison with 20 volunteers, humans reached 90.8% while the best model was around 69%. The authors note hard-case curation bias associated with a Qwen-family confidence filter; the dataset is based on short dialogue context. This is evidence against assuming that LLM-as-judge scores are human-equivalent.

### 10.4 Updated interpretation of the research gap

The new evidence changes the candidate gap in four ways:

1. **Dialogue naturalness in coding agents is already benchmarked.** We cannot claim that developer agents lack dialogue-naturalness evaluation. What remains unresolved is how well benchmark dialogue scores transfer to deployed human workflows and predict downstream outcomes.
2. **Player experience and NPC consistency are already linked experimentally.** We cannot claim that perceived believability, coherence, player behaviour or physiological responses have not been studied. The narrower question is how these measurements compare with LLM-NPC-specific state, memory and action traces, and whether results generalise across roles and game contexts.
3. **Persona/memory consistency has dedicated benchmarks.** We cannot claim that longitudinal persona-grounded decisions or memory-conditioned consistency are unmeasured. However, benchmark correctness on synthetic MCQs is not equivalent to perceived believability, successful dialogue, or sustained play.
4. **Human-versus-LLM evaluator validity is a distinct measurement issue.** Agreement is construct- and task-specific: Dialogue-SWE-Bench reports stronger agreement for naturalness than coherence; PersonaEval shows weak role-identification performance for LLMs; NPC theses report weak correlations in sampled dialogue ratings. No universal judge-validity conclusion should be inferred from one result.

**Revised candidate contribution:** a carefully delimited *cross-role validity and criterion-linkage map*, rather than a claim to invent a new naturalness framework. For each instrument/benchmark, determine which construct and unit it measures, whose judgement it represents, how its reliability/validity was tested, and whether it is linked to independent behavioural traces and downstream outcomes. The candidate gap is whether any common measurement core has demonstrated comparable meaning and criterion/predictive validity across developer agents, general assistants and game NPCs. This remains a question to test, not a finding that no such work exists.

The strongest initial signal is not "there is no evaluation". It is that **many evaluations exist, but they measure different layers and are not interchangeable**: agent capability, interaction process, user perception, task outcome, player experience, and temporal persona/memory consistency. NDP-010 will test this claim with explicit coverage and validity evidence rather than assume it.

### 10.5 Implication for the first empirical pilot

Do not begin with a new universal scale or a single "human-likeness" score. If the evidence map confirms a cross-role criterion gap, a tractable first pilot could use the developer-agent profile because interaction transcripts, tool/action traces and task resolution can be logged. Its primary question should be whether dialogue-process indicators (clarification, correction uptake, context carry-over, handoff/repair) add predictive information about verified task outcome and user effort beyond subjective naturalness ratings. Such a pilot would require a separate protocol, sample-size plan, human-participant review where applicable, and a real-user or defensible reference criterion. The result would not automatically generalise to assistants or NPCs.

## 11. Ограничения этого документа

- Это targeted web-index reconnaissance на 2026-12-25, не завершённый systematic/scoping review.
- Seed set заранее известен и не является результатом полного database search.
- Полнотекстовая глубина различается; точные extraction page locators и screening decisions должны быть записаны во время NDP-010.
- Не проводились новые human-subject studies, benchmark runs или репликации.
- Нельзя делать глобальный novelty claim по одному search engine или нескольким ключевым публикациям.
