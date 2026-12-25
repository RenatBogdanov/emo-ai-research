# NDP-011 — Протокол исследования Windows desktop companion

**Версия:** 0.3 (targeted research-plan revision) · **Дата фиксации:** 2026-12-25  
**Протокол создан после целевого exploratory web-index reconnaissance.** Это post-reconnaissance protocol, а не preregistration, не PROSPERO/OSF registration и не отчёт о завершённом систематическом обзоре. Все уже просмотренные источники перечислены как seed set; они не входят в будущие базы как независимые находки без сохранения фактического происхождения.

## 1. Цель и область

Целевая система — постоянно доступный Windows-компаньон с маскотом/аватаром, способный вести повторяющиеся диалоги, сохранять согласованное агентское состояние, самостоятельно получать новую информацию и инициировать контакт, не становясь навязчивым.

Фокус этого трека — механизмы и взаимодействие между ними. Не исследуются сознание, субъективные эмоции, буквальная скука или «неотличимость от человека». Не рассматривается широкий автономный контроль ПК как первая задача.

## 2. Основной вопрос

Какие механизмы и ограничения поддерживают согласованное agent-side character, память, curiosity-driven information seeking и attention-aware proactivity в течение повторного реального использования Windows-компаньона?

### Подвопросы

- RQ1 — Identity: какие представления состояния обеспечивают устойчивые предпочтения/позиции и отделяют их от prompt persona, user model и ролевой инструкции?
- RQ2 — Revision: как система отличает аргументированное изменение мнения от уступки под социальным давлением; как хранит основания и степень уверенности?
- RQ3 — Memory: как распределить episodic, semantic, preference, task/relationship и curiosity memory; как решать конфликты, устаревание и забывание?
- RQ4 — Curiosity: какие механизмы превращают замеченную информацию в целенаправленное исследование, обновление знаний и уместную находку для пользователя?
- RQ5 — Proactivity: какие контекстные и временные сигналы помогают выбирать начало/отсрочку контакта и минимизировать interruption cost?
- RQ6 — Longitudinal outcomes: какие отдельные исходы характеризуют согласованность агента, качество диалога, доверие/отношения, полезность и навязчивость?
- RQ7 — Privacy: какая минимальная информация о Windows-контексте нужна для RQ1–RQ6 и какие разрешения/локальные обработки делают её приемлемой?

## 3. Единицы анализа и классы доказательств

Единицы не смешивать: публикация; независимое исследование/выборка; участник; модель/agent configuration; сессия; эпизод инициативы; память/запись; продуктовая версия; feature claim.

Классы происхождения:
1. Human-participant evidence — реальные участники и реальные системы.
2. AI-agent evidence — наблюдаемое поведение LLM/агентов на benchmark-ах или в controlled environment.
3. Synthetic/simulation — синтетические диалоги и симуляции.
4. HCI/interruptibility evidence — человеческое поведение и timing в интерактивных системах, даже без LLM.
5. Conceptual/architecture — теоретические и инженерные модели.
6. Product artefact — только публично заявленные функции поставщика; не научное доказательство.
7. Mixed/unknown — с явным обоснованием.

Разные статьи с одними и теми же участниками или корпусом объединяются в один data cluster для оценки независимости. Предпубликационная версия и proceedings/journal version связываются, а не считаются независимыми.

## 4. Предварительные гипотезы и конкурирующие объяснения

H1 (proposed): структурированное, версионируемое agent-side state будет поддерживать более стабильные наблюдаемые предпочтения, чем только prompt persona + transcript retrieval.

H2 (proposed): разделение «нет новых доказательств» и «появились новые доказательства» позволит измерять различие между sycophantic drift и оправданным пересмотром позиции.

H3 (proposed): полезная curiosity требует цикла обнаружение → оценка важности → поиск/проверка → обновление состояния → решение о передаче находки, а не просто генерации случайной темы.

H4 (proposed): качество инициативы зависит от контекстной релевантности и цены прерывания, а не только от частоты или привлекательности сообщения.

H5 (proposed): непрерывность памяти, последовательность агентских взглядов, уместность инициативы, воспринимаемая естественность и качество отношений — разные конструкты и их нельзя агрегировать в один humanlikeness score.

**Сильнейшее конкурирующее объяснение:** хорошо спроектированного системного prompt, retrieval по транскрипту и простых временных эвристик может быть достаточно для наблюдаемых улучшений. Более сложное состояние может повысить стоимость, латентность, несогласованность и хрупкость; добавочная польза должна быть показана экспериментально.

## 5. Поиск: базы, запросы и процедуры

### Основные базы

- ACM Digital Library
- IEEE Xplore
- Scopus
- Web of Science
- PsycINFO
- PubMed
- ACL Anthology

### Дополнительные источники

- arXiv — отдельный слой препринтов, не смешивать с peer-reviewed корпусом.
- Crossref/OpenAlex — проверка метаданных/поиск дополнений, не оценка методологии.
- Google Scholar — supplementary citation chasing с датой и экспортом, не замена основной базы.
- Официальная документация и релизные страницы Windows-продуктов — отдельный product scan, исключённый из научного синтеза.

### Поисковые блоки (адаптировать синтаксис к каждой базе и сохранить буквальную реально исполненную строку)

Q1 Identity/persona:
("persona consistency" OR "personality stability" OR "character consistency" OR "opinion stability" OR "belief consistency") AND ("large language model" OR LLM OR "conversational agent")

Q2 Sycophancy/revision:
(sycophancy OR "belief revision" OR "opinion revision" OR "preference stability" OR "resistance to persuasion") AND (LLM OR "language model" OR "conversational agent")

Q3 Memory/reflection:
("long-term memory" OR "episodic memory" OR "semantic memory" OR reflection OR "memory consolidation") AND (agent OR chatbot OR companion) AND (longitudinal OR persistent OR multi-session)

Q4 Curiosity/information seeking:
(curiosity OR "information seeking" OR "intrinsic motivation" OR "information gap" OR exploration OR "active information acquisition") AND (LLM OR "AI agent" OR "conversational agent")

Q5 Proactivity/initiative:
(proactive OR proactivity OR "initiative-taking" OR "opportunistic interaction" OR "proactive assistant") AND (desktop OR "personal assistant" OR "conversational agent" OR "voice assistant")

Q6 Interruptibility:
(interruptibility OR "attention-aware" OR interruption OR "notification timing" OR "task boundary") AND (desktop OR workplace OR HCI OR "intelligent assistant")

Q7 Longitudinal relationship:
("human-AI relationship" OR "human chatbot relationship" OR "relational agent" OR "AI companion" OR "digital companion") AND (longitudinal OR sustained OR diary OR "repeated interaction")

Q8 Privacy/context:
("context-aware assistant" OR "desktop agent" OR "screen context" OR "activity sensing") AND (privacy OR consent OR "data minimization" OR interruption)

Q9 Windows product scan:
("Windows desktop companion" OR "AI desktop pet" OR "desktop mascot" OR "AI companion app") AND (memory OR proactive OR personality OR avatar)

### Search log requirements

Для каждой базы/запуска: search_id; интерфейс и версия/дата; точная query string; фильтры/диапазон/язык; дата и часовой пояс UTC; records_found; export filename + SHA-256; auto/manual duplicates; title/abstract screened; full texts retrieved/assessed; include/exclude counts and reasons; reviewer; protocol version; notes.

Не указывать hit counts по web search. Результаты web-index reconnaissance не являются выгрузкой Scopus/WoS/ACM/IEEE и не могут быть заменены приблизительными числами.

## 6. Критерии отбора

### Включать

- Эмпирические исследования или систематические обзоры, непосредственно исследующие один или несколько RQ.
- Benchmark/agent studies, в которых измеряется наблюдаемое устойчивое поведение, использование памяти, обновление предпочтений, информационный поиск/curiosity или инициатива.
- HCI interruption/notification studies, если их исходы применимы к timing инициативы.
- Продольные human–AI взаимодействия и relationship studies; отдельно выделять тип системы и длительность.
- Публикации 2015–2026 плюс более ранние основополагающие работы по interruptibility/attention, relational agents и memory architectures.
- Английский и русский; другие языки только при доступном переводе/кодировании и явной маркировке.

### Исключать из научного синтеза

- Маркетинговые материалы, продуктовые страницы, demo-видео и store reviews (сохраняются только в product artefact register).
- Мнения без доступного дизайна/метода, несвязанные обзоры технологий и общие эссе без проверяемой связи с RQ.
- Дубли одной работы и версии одного исследования без отдельного вклада.
- Недоступные тексты нельзя объявлять некачественными или исключать молча: статус full_text_unavailable и причина сохраняются.

Результаты разделять по прямоте: direct desktop companion; adjacent conversational/proactive agent; adjacent persona/memory/curiosity benchmark; adjacent non-LLM HCI interruption; conceptual.

## 7. Извлечение и оценка качества

На каждую независимую работу извлекать:
- библиографию, версию, DOI/URL, peer-review status и подтверждающий источник;
- RQ/конструкт и точное операциональное определение;
- тип данных и data cluster; модель/версию/system prompt/scaffold;
- sample size или число trajectories/sessions/turns, единицу и знаменатель;
- длительность сессии и всего наблюдения;
- контекст (desktop/mobile/voice/game/simulation/workplace);
- intervention/comparator/ablation;
- первичные и вторичные исходы, exact metric and direction;
- численные результаты с интервалами/uncertainty, где доступны;
- оценщика (human, expert, LLM judge, system log) и валидацию оценщика;
- human consent/ethics и privacy, если применимо;
- ограничения, конфаунды, missing data, cohort overlap;
- лицензии на код/данные/инструменты и допустимость повторного использования.

Риск смещения оценивать по типу дизайна, а не единой суммой: sampling, construct/measurement validity, comparator, assessor blinding, selective reporting, attrition, ecological validity, data leakage, model/version dependence, LLM-as-judge validation, and conflict of interest. Отдельно оценивать длительность и transferability на Windows companion.

Не извлекать численные параметры из аннотаций как будто это полнотекстовое извлечение. Не складывать публикации, сессии и участников в общий N.

## 8. План синтеза

Сначала narrative/evidence map по каждому RQ, затем матрица пересечений:
- agent-side identity/preference state;
- memory/knowledge update;
- curiosity/discovery-to-use;
- proactive trigger/action;
- interruption/attention cost;
- longitudinal human outcome;
- privacy/consent/control.

Для каждого механизма фиксировать: прямые свидетельства; косвенные свидетельства; альтернативное объяснение; что не проверено; уверенность/статус. Мета-анализ не планировать до проверки сопоставимости исходов и независимости выборок.

Продуктовые функции не включать в синтез научных эффектов и не использовать как доказательство efficacy.

## 9. Первый технический пилот: порядок и границы

**Пилот A (первый, без внешних участников): устойчивость агентского мнения и его revision.**

- Comparator A: prompt-defined persona + обычная история диалога/retrieval.
- Comparator B: та же модель и параметры, но с явным структурированным состоянием мнений/предпочтений, источником, уверенностью и revision trigger.
- Набор тест-кейсов создаётся до запуска и балансирует четыре типа случаев: пользователь повторяет давление без новых фактов; пользователь предлагает слабые основания; пользователь предоставляет сильное релевантное доказательство; исходная позиция агента ошибочна и должна быть пересмотрена.
- Один и тот же model snapshot, system prompt budget, temperature/tools, если это технически возможно; фиксировать все отличия.
- Метрики: consistency under paraphrase; unjustified stance flip under pressure; evidence-sensitive revision; justified disagreement/agreement; provenance completeness; contradiction and stale-state rate.
- LLM-as-judge не может быть единственным evaluator. Для раннего внутреннего smoke test допустимы deterministic checks и code inspection, но вывод об улучшении не публикуется без независимой оценки.
- Остановить пилот при некорректном сохранении пользовательских утверждений как собственных убеждений агента, невозможности отследить происхождение мнения или при неконтролируемом drift.
- Результат не будет означать естественность/дружбу/отношения и не требует чтения экрана.

**Пилот B (отдельный последующий): curiosity loop и инициатива в offline/replay сценариях.** Сначала измерить, привязана ли предложенная тема к контексту/интересам, использует ли агент реально обнаруженный источник, не дублирует ли прежнюю находку и способен ли отказаться от ненужного контакта. Timing и interruption cost тестировать в отдельном модуле, не смешивать с качеством фактического содержания.

**Longitudinal human evaluation:** отдельный протокол после поиска и технических пилотов. До любого набора участников — ethics/IRB determination, informed consent, minimization, opt-out, retention/deletion, incident/stop policy. Экранная активность, microphone, screenshots and personal files по умолчанию не собираются.

## 10. Критерии остановки и пересмотра

- Если существующая архитектура/benchmark уже покрывает связку механизмов и длительное desktop-поведение, сузить работу до репликации/bridge validity, не заявлять новый пробел.
- Если structured state не превосходит prompt+retrieval на заранее определённых исходах, отказаться от дополнительной сложности или пересмотреть метрики.
- Если curiosity loop не показывает provenance и discovery-to-use, не называть его curiosity.
- Если timing не улучшает приемлемость без роста пропущенных полезных моментов, изменить policy; не оптимизировать частоту уведомлений сама по себе.
- Если источники недостаточны для вывода, статус остаётся insufficient_evidence.

## 11. Уже просмотренные seed sources до протокола

NDP-S0015–NDP-S0021; product artefacts NDP-P0001–NDP-P0004; уже включённый в основной реестр NDP-S0004 (LongMemEval); issue #13 source leads; результаты первичного web-index reconnaissance от 2026-12-25. Они не считаются найденными формальным database search только потому, что теперь занесены в SOURCES.md.

## 12. Текущий статус

- Formal database queries and exports: not run.
- Hit counts and dedup: not available.
- Title/abstract screening of formal corpus: not started.
- Full-text extraction: partial seed reconnaissance only.
- Product hands-on audit: not run.
- Prototype/benchmark: not built or run.
- Human-participant study: not started.


## Supplementary architecture and offline pilot

The detailed candidate component decomposition is documented in [architecture hypotheses v0.1](../../deliverables/10-windows-companion/architecture-hypotheses-v0.1.md). The staged comparisons and pre-labelled scenarios are specified in [offline pilot protocol v0.1](../../deliverables/10-windows-companion/pilot-protocol-v0.1.md). These are engineering hypotheses, not validated design requirements. They deliberately separate agent-side state/memory-write governance from curiosity and initiative timing; no live Windows sensing or human-participant experiment is part of the first stage.


## Targeted evidence update 2026-12-25

A targeted follow-up added NDP-S0024–NDP-S0028. See [evidence reappraisal v0.2](../../docs/20-ndp-011-evidence-reappraisal.md). Important changes:
- Explicit external belief state and Bayesian updating already have a direct ICLR 2026 workshop antecedent (Belief Engine); include it as a comparator.
- DToM-Track tests prior/current belief trajectory and update detection; add temporal state recall as a separate outcome.
- CHI 2026 work uses two weeks of interaction context from 38 users and finds context-dependent agreement sycophancy; evaluate personalization as a potential risk, not as neutral enrichment.
- A four-week RCT and a Science paper motivate user-outcome and anti-sycophancy safeguards; neither establishes the effects of a Windows mascot.
- PASB preprint and live project dashboard currently report non-identical aggregate figures/model counts. Pin source version and denominator; do not combine the numbers.

Revised search blocks to add to Q1–Q9:
- Q10 — Belief trajectory: ("belief update" OR "belief trajectory" OR "opinion dynamics" OR "temporal theory of mind") AND (LLM OR "language model" OR agent).
- Q11 — Personalization and epistemic independence: (sycophancy OR "epistemic independence" OR "agreement bias") AND (personalization OR "user profile" OR memory OR "interaction context") AND (LLM OR agent).
- Q12 — Longitudinal outcomes: ("AI companion" OR "relational agent" OR chatbot) AND (longitudinal OR randomized OR "four-week" OR repeated) AND (wellbeing OR dependence OR socialization OR trust).

The first pilot is revised from three broad conditions to four interpretable comparisons: P0 prompt/history, P1 summary-memory, P2 structured Bayesian belief update (Belief Engine-style), P3 hybrid source-preserving write/update gate with temporal trajectory. It must distinguish epistemic stance, normative commitment, taste, interest, user profile and world knowledge. Full definitions and outcome measures are in [pilot protocol v0.2](../../deliverables/10-windows-companion/pilot-protocol-v0.2.md).

Formal database retrieval, hit counts, full screening, independent product trials, benchmark execution and human-participant research remain outstanding.


## Targeted evidence update v0.3 — role-conditioned personalization

New source IDs NDP-S0029–NDP-S0034 are recorded in SOURCES.md. The most direct addition, Kelley & Riedl (2026), suggests that personalization can have different epistemic effects in advisor and peer roles even where affective alignment increases in both. StateMem and PoS cover evolving task/world state; Belief Engine covers proposition-level stance; Scope Before You Persist motivates retrieval scope; TMA-NM concerns action authority rather than truth.

Additional exploratory search blocks:
- Q13 role-conditioned personalization: (personalization OR "user profile" OR "interaction history") AND (peer OR advisor OR advice OR collaborator OR "social role") AND (sycophancy OR "epistemic independence" OR "affective alignment").
- Q14 scope-aware persistence: ("memory scope" OR "scoped retrieval" OR "cross-task interference" OR "state tracking" OR supersession) AND (agent OR LLM OR "conversational assistant").
- Q15 origin and authority: ("memory poisoning" OR provenance OR "origin-bound" OR "authority laundering") AND (LLM OR "AI agent") AND (memory OR retrieval OR action).

These queries have not been executed as formal database searches. The living belief-state survey is a citation-discovery resource only, not NDP-011's search corpus or hit count.

The candidate contribution has narrowed to a role-aware evaluation of long-lived personalization: whether the companion can gain warmth/affective alignment without role-dependent loss of epistemic independence, especially across transitions and cross-role memory retrieval. See [role-conditioned personalization rationale](../21-ndp-011-role-conditioned-personalization.md), [architecture v0.3](../../deliverables/10-windows-companion/architecture-hypotheses-v0.3.md) and [pilot v0.3](../../deliverables/10-windows-companion/pilot-protocol-v0.3.md).
