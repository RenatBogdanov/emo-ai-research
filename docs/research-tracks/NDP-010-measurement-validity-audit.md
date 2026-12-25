# NDP-010 — аудит валидности измерений и переноса benchmark-ов

**Версия протокола:** 0.1  
**Статус:** exploratory protocol; зафиксирован после предварительного web-index reconnaissance  
**Дата фиксации:** 2026-12-25  
**Issue:** [#11](https://github.com/RenatBogdanov/emo-ai-research/issues/11)  
**Seed literature:** перечислена отдельно в [первичном landscape audit](../18-measurement-landscape-and-novelty-audit.md)

## 1. Цель и границы

Цель — не предложить ещё одну универсальную шкалу человекоподобия и не создать без нужды новый benchmark. Цель — определить, какие существующие меры уже имеют проверяемые психометрические или benchmark-validity основания, для каких интерактивных ролей они применимы и какие переходы между доменами пока не подтверждены.

Три целевых профиля:

1. **Developer/work agents:** кодинг-ассистенты, агенты разработки, программные co-workers и другие агенты, которые поддерживают рабочую задачу и могут совершать действия в инструментах.
2. **General assistants:** текстовые/голосовые/мультимодальные разговорные ассистенты с персонализацией, памятью и поддержкой целей пользователя.
3. **Game characters/NPC:** персонажи, чьё поведение связано с ролью, мотивами, памятью/состоянием мира, игроком и игровым процессом.

Смежные области (IVA, embodied/social robots, customer-service agents, education/health agents) включаются как **источник измерительных инструментов**, но переносимость на три целевых профиля отмечается отдельно, а не предполагается.

## 2. Исследовательские вопросы

- **RQ1 — Coverage:** какие валидированные шкалы, human-rating протоколы, наблюдаемые поведенческие метрики и benchmark-и операционализируют релевантные свойства взаимодействия?
- **RQ2 — Validity:** какие именно виды валидности/reliability показаны для каждой меры, на каких выборках, системах, модальностях и временных горизонтах?
- **RQ3 — Transfer:** есть ли прямые данные о measurement invariance, cross-validation или criterion validity при переносе между conversational/social agents, developer agents и NPC?
- **RQ4 — Triangulation:** какие меры сопоставляют человеческое восприятие с наблюдаемыми traces и фактическими task/game outcomes, а какие используют только self-report, LLM-as-judge или внутренний score?
- **RQ5 — Longitudinal:** что проверено на повторных взаимодействиях/изменении состояния во времени, а что — только на одной сессии или коротком эпизоде?

## 3. Единицы анализа

Не смешивать следующие уровни:

- **Publication:** публикация/версия публикации.
- **Study:** отдельный дизайн и его выборка.
- **Cohort/data cluster:** независимая выборка/когорта; несколько публикаций на одних участниках — не независимые репликации.
- **Instrument:** опросник, rubric, coding scheme или набор метрик.
- **Benchmark/environment:** задачи, среда, ground truth, evaluator и правила подсчёта.
- **Outcome:** пользовательское восприятие, наблюдаемое поведение пользователя, качество выполнения задачи, игровые outcomes или другие последствия.

Одна публикация может описывать несколько исследований и инструментов. Один инструмент может применяться в нескольких публикациях. Дубликаты версий объединяются, но сохраняются связанные версии и их статус.

## 4. Критерии включения

Включать публикации, если выполнено хотя бы одно условие:

1. разработка или валидация шкалы, questionnaire, rubric или протокола человеческого оценивания для human–AI / human-agent interaction;
2. эмпирическая проверка behavioural trace/interaction metric, непосредственно относящейся к качеству сотрудничества, диалога, continuity, grounding, repair, agency или character consistency;
3. разработка/валидация benchmark-а для интерактивного агента с явно описанными конструкциями, заданиями, evaluator-ом или критериями;
4. эмпирическая проверка переноса меры между системами, модальностями, контекстами, ролями или группами пользователей;
5. продольное исследование, связывающее повторные взаимодействия с поведением агента/пользователя или реальными outcomes;
6. обзор, который систематизирует измерительные инструменты и даёт извлекаемые сведения о валидации.

Типы источников:
- peer-reviewed journal / conference — основной массив;
- preprint — отдельная страта, не смешивать с peer-reviewed evidence;
- technical/industry report — отдельная exploratory stratum, если протокол/данные доступны для аудита.

Окно поиска: 2018-01-01 — 2026-12-25. Более ранние seminal papers добавлять через backward citation chasing как background, не смешивать с основным временным массивом. Языки публикаций: английский и русский; другие языки можно включить, если доступно надёжное извлечение и перевод/первичный reviewer.

## 5. Критерии исключения

Исключать из основного evidence map:

- одиночные генерации текста/ответов без интерактивного или человеко-ориентированного аспекта;
- benchmark чистой task capability/code correctness, если в нём нет измерения взаимодействия, сотрудничества, perceived quality или human-facing behaviour (можно сохранить как adjacent capability context);
- модельно-внутренние метрики, не имеющие определённой связи с взаимодействием и внешним критерием;
- концептуальные/opinion papers без операционализации и без извлекаемых measurement claims (можно оставить в narrative context);
- повторные версии одного и того же набора/когорты, если они не добавляют отдельной валидации или анализа;
- источники без достаточно надёжных метаданных для идентификации; такие записи остаются в quarantine log, пока не проверены.

## 6. Поисковые базы и точные строки

Для Scopus и Web of Science использовать следующие логические запросы в TITLE-ABS-KEY/TS-поле; точное отображение поля и синтаксиса фиксировать в screening/search log для каждой базы. Не считать один и тот же текст идентичным поиском в разных интерфейсах.

### Q1 — general human–agent interaction measures

*("human-AI interaction" OR "human-agent interaction" OR "artificial social agent" OR "conversational agent" OR "intelligent virtual agent") AND (naturalness OR believability OR coherence OR "social presence" OR "interaction quality" OR "turn taking" OR repair) AND (scale OR questionnaire OR instrument OR validation OR psychometric OR benchmark)*

### Q2 — developer/work agents

*("AI coding assistant" OR "coding agent" OR "AI pair programming" OR "software development agent") AND (collaboration OR coordination OR "shared context" OR trust OR dialogue OR "interaction quality") AND (measure OR scale OR benchmark OR longitudinal OR validation)*

### Q3 — game characters/NPCs

*(NPC OR "non-player character" OR "game agent" OR "LLM-based game character") AND (personality OR believability OR consistency OR "player experience" OR memory OR agency OR dialogue) AND (measure OR scale OR benchmark OR evaluation OR validation)*

### Q4 — cross-context validation / transfer

*("measurement invariance" OR "cross-validation" OR "criterion validity" OR "external validity" OR "cross-domain transfer") AND ("AI agent" OR "conversational agent" OR "social agent" OR "human-AI interaction")*

### Q5 — interactive coding-agent dialogue and real-world traces

*("Dialogue SWE-Bench" OR "Dialogue-SWE-Bench" OR "SWE-chat" OR "coding agent interaction" OR "dialogue-driven coding agent" OR "AI pair programming") AND (naturalness OR coherence OR clarification OR repair OR collaboration OR user interaction OR "task success") AND (benchmark OR evaluation OR dataset OR validation OR longitudinal)*

### Q6 — evaluator validity and human alignment

*("LLM-as-a-judge" OR "LLM judge" OR "automated evaluator" OR "human alignment") AND (role-play OR persona OR conversational agent OR "human-AI interaction" OR dialogue) AND (human annotation OR agreement OR reliability OR validity OR "criterion validity")*

### Q7 — NPC/player criterion outcomes

*("LLM-based NPC" OR "generative NPC" OR "conversational game character" OR "non-player character") AND (believability OR consistency OR coherence OR trust OR engagement OR "player experience") AND (human study OR player study OR behavioral OR physiological OR task outcome OR validation)*

### Базы и дополнительные источники

- Scopus
- Web of Science Core Collection
- ACM Digital Library
- IEEE Xplore
- PsycINFO
- PubMed/MEDLINE
- ACL Anthology
- arXiv (preprint stratum)
- OSF Registries / OSF projects (instrument and protocol discovery)
- backward/forward citation chasing from included measurement papers and systematic reviews

Если конкретная база не доступна в текущем окружении, её не имитировать. Записать статус not accessed, продолжить по доступным базам и понизить статус полноты поиска. Google/Web search используется для reconnaissance и citation chasing, не как замена database-specific counts.

## 7. Процедура screening

1. Сохранить исходный экспорт, дату/время UTC, интерфейс/версию, точный запрос, фильтры и hit count.
2. Дедуплицировать по DOI, затем title/author/year/version; ambiguous matches — ручная проверка.
3. Title/abstract screening: решение и причина исключения на каждую запись.
4. Full-text eligibility: записать полный текст (yes/no), страницу/разделы и точную причину исключения.
5. Для инструментов — отдельно извлечь instrument development и validation studies.
6. Проводить пилотный screening с заранее оговорённой подвыборкой и сверкой критериев; если есть второй независимый reviewer, сохранять оба решения и reconciliation. Если второго независимого reviewer нет, явно указать single-reviewer limitation; LLM не засчитывается как независимый human reviewer.
7. Не изменять критерии после знакомства с результатами молча. Любое post-hoc изменение датировать, обосновать и сохранить исходную версию.

**Seed set и supplementary web-discovery:** первичная разведка до фиксации протокола уже охватила источники NDP-S0028–NDP-S0037. После фиксации протокола дополнительный web-index/citation reconnaissance выявил ещё NDP-S0038–NDP-S0046. Все эти записи маркируются `seed_previously_seen` или `web_discovered_pre_database_search`; их нельзя включать в database retrieval counts и нельзя использовать как подтверждение полноты поисковой стратегии. При формальном поиске нужно отдельно записать, если эти же публикации были вновь обнаружены в базе, и затем дедуплицировать, сохраняя источник первого обнаружения. Эти материалы могут использоваться для настройки extraction form и проверки того, обнаруживает ли будущая стратегия уже известные работы.

## 8. Поля извлечения

Для каждой меры/benchmark извлекать:

### Идентификация и происхождение
- Source ID; DOI/URL; название; авторы; год online/issue; venue; peer-review status; version relationship.
- instrument/benchmark name and version; origin of instrument; data/code endpoints; license/terms.
- publication type: scale paper / validation / benchmark / longitudinal study / review / preprint / technical report.

### Область и измеряемый феномен
- domain profile: developer/work / assistant / NPC / adjacent;
- agent form, modality, tool embodiment, role, task type;
- target construct(s), operational definition, unit of analysis;
- interaction horizon: single turn / single session / multi-session / longitudinal field / unknown;
- evaluation unit: user / observer / turn / conversation / task / agent trajectory / game session;
- item/metric source and scoring rule.

### Evaluator and data origin
- self-report / human observer / expert annotator / behavioural trace / environment oracle / rule-based checker / LLM judge / mixed;
- human participants: N, population, language, recruitment and attrition where available;
- data origin: human / AI-agent / simulated / synthetic / mixed / theory;
- independence of cohorts and shared benchmark datasets.

### Validity and reliability
Record each property separately; use yes / no / unclear / not reported / not applicable, plus supporting evidence and page/table locator:
- content validity;
- structural/construct validity;
- internal consistency (only where its assumptions are justified);
- test–retest / inter-rater / inter-rater agreement;
- convergent validity;
- discriminant validity;
- concurrent criterion validity;
- predictive criterion validity;
- cross-validation / external validation;
- measurement invariance / DIF across groups, roles or modalities;
- responsiveness / sensitivity to change;
- generalisability/replicability;
- judge/model sensitivity and robustness (for benchmark scores).

### External criteria
- task outcome and verification source;
- collaboration/coordination outcome;
- user effort/cognitive load/flow;
- calibrated trust/reliance, appropriate override and correction;
- NPC/player outcomes (agency, enjoyment, engagement, cognitive load, world-state correctness);
- retention/return/use patterns only if actually measured;
- privacy, safety, accessibility and transparency outcomes.

Do not infer a validation property from authors merely using the word "valid". Record the actual procedure and result.

## 9. Appraisal rules

No universal total quality score is planned.

For psychometric scales, use a transparent property-by-property appraisal inspired by COSMIN measurement-property logic, while explicitly noting that COSMIN was developed for health outcome measures and is not mechanically transferable to every AI interaction scale.

For benchmarks/behavioural measures, separately inspect:
- construct definition and coverage;
- task/environment realism and sampling;
- objective ground truth / oracle reliability;
- human evaluator training and inter-rater agreement;
- LLM judge prompt/version bias and sensitivity;
- robustness across seeds, models, prompts and scenarios;
- contamination and data leakage;
- criterion validity against observed user/task/player outcomes;
- temporal and cross-context transfer evidence.

A measure can be reliable but not valid for the target construct; a benchmark can be reproducible but lack ecological or criterion validity. Keep these distinctions explicit.

## 10. Synthesis plan

- Produce a **measure × construct × context** coverage matrix.
- Produce a **validity evidence profile** per measure, without collapsing properties into one score.
- Group instruments by what they measure: perceived agent properties; user interaction experience; observable interaction process; agent/task performance; downstream human/product/game outcomes.
- Map NDP-009 C1–C12 to existing measures as direct / partial / absent / unclear; this is a hypothesis map, not a final construct taxonomy.
- Compare the three target profiles and adjacent social-agent contexts.
- Identify candidate common-core measures only where definitions and validation are sufficiently comparable.
- Identify domain-specific modules separately.
- Identify where subjective ratings, observed traces and criterion outcomes converge or diverge.
- Do not conduct meta-analysis unless a sufficiently homogeneous group of independent estimates and compatible designs exists.

## 11. Planned sensitivity analyses

- Include only peer-reviewed sources vs. include preprints/industry reports.
- English-only vs. English+Russian sources.
- Validated psychometric instruments only vs. all operational measures/benchmarks.
- Direct target-domain evidence vs. transfer inferred from adjacent IVA/social-robot settings.
- Longitudinal/multi-session evidence vs. single-session evidence.
- Human ratings vs. model-based judges/synthetic data.
- Studies with objective criteria vs. self-report-only studies.

## 12. Stop / decision rules

This audit will **not** recommend a new general-purpose scale if:
- existing scales cover target constructs and their gaps can be addressed with context-specific objective indicators;
- transfer has not been tested but no evidence yet shows transfer failure;
- the candidate construct is not distinguishable from established constructs.

A new measure is only a candidate if:
1. a specific construct is operationally distinct from existing measures;
2. current scales/metrics systematically omit it or fail in a demonstrated way;
3. there is a credible criterion against which it can be validated;
4. rights allow development/translation/adaptation;
5. a validation design and adequate sample can realistically be specified.

The immediate output is a measurement landscape and gap report, not a new scale, architecture or user study.

## 13. Protocol deviations and current status

This protocol was written after initial web-index reconnaissance on 2026-12-25. Sources NDP-S0028–NDP-S0037 were viewed before protocol freeze. A supplemental web-index/citation reconnaissance after protocol freeze identified NDP-S0038–NDP-S0046. These are all marked as pre-viewed/web-discovered seed items and excluded from formal database retrieval counts unless recorded as independently retrieved and deduplicated in a database search. Database-specific searching, hit counts, deduplication and full screening have **not yet been completed**.

No human participants were recruited; no user data were collected; no experiment was run.