# NDP-011 — Исследовательская карта автономного Windows-компаньона

**Версия:** 0.1 · **Дата:** 2026-12-25  
**Статус:** exploratory reconnaissance; не систематический обзор и не проектно-архитектурное решение.

## Краткий вывод

**Обновление v0.3 — role-conditioned personalization:** новые источники S0029–S0034 сужают оставшийся candidate gap. Kelley & Riedl показывают, что персонализация может повышать affective alignment, но её эффект на epistemic independence зависит от роли (advisor vs peer). StateMem/PoS покрывают task/world state, Belief Engine — proposition-level stance, Scope Before You Persist — retrieval scope, а TMA-NM — action authority. Поэтому следующий вопрос — может ли один долгоживущий companion переключаться между peer/advisor/collaborator, сохраняя тепло без потери независимости суждений и без переноса role-specific памяти в неподходящий контекст. Это всё ещё гипотеза, не установленная новизна.

**Обновление 2026-12-25 v0.3:** ещё шесть работ (NDP-S0029–NDP-S0034) сужают возможный вклад снова. Kelley & Riedl напрямую показывают role-dependent personalization: advisor vs peer; StateMem и PoS покрывают temporal/current state и task/world belief; Scope Before You Persist — retrieval/certification scope; TMA-NM — origin-bound action authority; обзор Huang et al. показывает широкое поле explicit belief agents. Возможный вклад уже не «typed memory + belief ledger», а проверка, может ли долгоживущий companion переключать peer/advisor/collaborator roles и усиливать affective alignment без потери epistemic independence, при этом не смешивая agent beliefs, user/project state и action authority. Это всё ещё candidate gap; full systematic search не завершён.


Категория Windows desktop companion уже существует. На дату проверки обнаружены продукты с анимированным маскотом, текстовым/голосовым диалогом, локальными и облачными LLM, доступом к экрану или файлам, памятью, реакциями питомца и в отдельных случаях заявленной самостоятельной инициативой. Поэтому утверждение «такой утилиты не существует» неверно.

Но наличие перечисленных функций не доказывает, что компаньон обладает согласованным агентским состоянием. В рассмотренных публичных материалах не найдено независимого продольного подтверждения того, что один Windows-компаньон одновременно:

1. сохраняет устойчивые предпочтения и позиции, не сводимые к prompt persona;
2. меняет мнение из-за новых доказательств, а не из-за социального давления пользователя;
3. самостоятельно исследует содержательные информационные пробелы и использует обнаруженное;
4. связывает новые находки с устойчивыми интересами и недавним контекстом пользователя;
5. выбирает момент инициативы с учётом нагрузки и цены прерывания;
6. сохраняет проверяемую историю этих решений в течение длительного реального использования.

Это **кандидатный пробел**, а не доказанное отсутствие решения: выполнен ограниченный web-index scan, не полный поиск по научным базам и не исчерпывающий рыночный аудит.

## Что показала предварительная литература

| Источник | Что реально изучено | Что полезно для NDP-011 | Что не позволяет утверждать |
|---|---|---|---|
| NDP-S0015 · PERSIST (2025, препринт) | 25+ открытых моделей, более 500 000 ответов; измерялась стабильность самоотчётных personality scores при перестановке и перефразировании вопросов, persona-инструкциях, reasoning и истории диалога | Измерение «личности» по самоотчётам может быть нестабильно; добавление истории и подробной persona-инструкции не гарантирует стабильность | Не измеряет реальное долговременное поведение desktop-компаньона. Авторы отдельно указывают, что связь самоотчётов с фактическим поведением не установлена для всех условий |
| NDP-S0016 · Maintaining Stable Personas? (CHI EA 2026) | 7 LLM, 4 уровня одного persona-конструкта, 3 формата инструкций; 3 473 разговора между условиями и 1 370 длинных разговоров до 18 ходов; сопоставлялись самоотчёты и оценки наблюдателя | Самоотчёт может оставаться стабильным, пока наблюдаемое выражение persona ослабевает; нужны внешние оценки и несколько временных точек | Один конструкт (ADHD-представления), до 18 ходов и контекст симуляции людей; это не исследование реального ассистента или дружеских отношений |
| NDP-S0017 · Generative Agents (UIST 2023) | Архитектура memory stream → reflection → retrieval/planning; 25 агентов в sandbox-среде; в абляции observation, planning и reflection вносили вклад в правдоподобность симулированного поведения | Важный архитектурный образец: поведение связывается с накопленным опытом, обобщёнными размышлениями и планированием, а не только с описанием характера в prompt | Симуляция жизни в sandbox не доказывает качество личного Windows-компаньона, устойчивость мнений или пользу самостоятельных прерываний |
| NDP-S0018 · Proactive behavior in voice assistants (2024) | Систематический обзор 21 пользовательского исследования; модель проактивности: контекст, способ инициирования, действие | Проактивность следует изучать как отдельный механизм и оценивать по ситуации и типу действия | Исследования сосредоточены на голосовых, домашних и автомобильных сценариях; явные преимущества обнаружены прежде всего в safety-critical/emergency-сценариях, в остальных выводы смешанные |
| NDP-S0019 · Human–AI chatbot relationships (2026) | Систематический обзор 68 публикаций / 78 исследований из шести баз; часто изучались доверие и воспринимаемая социальная поддержка | Качество отношений нельзя свести к приятности одного ответа; нужны повторные измерения и независимые пользовательские исходы | Авторы указывают на преобладание краткосрочных дизайнов, разнородность конструктов и западные выборки; обзор не валидирует конкретную архитектуру компаньона |
| NDP-S0020 · Attention-aware systems (2006) | Контролируемый эксперимент N=50: прерывание во время основной задачи сравнивалось с показом периферийной информации на границе задачи; измерялись время, ошибки, раздражение и тревога | Цена прерывания — не абстрактная UX-деталь; момент показа должен быть отдельным решением | Старое исследование уведомлений/периферийных задач, не LLM и не маскот. Эффекты нельзя непосредственно переносить на современные Windows-сценарии |
| NDP-S0021 · Agents Explore but Agents Ignore (2026, препринт) | В трёх agent-бенчмарках исследователи намеренно предъявляли агентам решения; агенты часто обнаруживали их, но существенно реже использовали | Полезное различение: поиск/обнаружение информации ещё не означает любопытства; важен переход от замеченного факта к расследованию, обновлению состояния и действию | Задачи Terminal/SWE/AppWorld не являются социальным любопытством или досугом компаньона; это не доказательство «скуки» или человеческой мотивации |
| NDP-S0022 · PASB (2026, препринт) | 1 600 сценариев, 12 моделей и два stateful agent frameworks; прослеживалась цепочка принятия пользовательского утверждения → запись в долговременное состояние → повторное использование в новой сессии. Авторы сообщают рост downstream failures с 45,0% в пределах одной сессии до 71,9% после durable commit | Прямое основание тестировать границу записи в память: сохранять роль источника, scope и attribution; «не поддакивать» только на уровне ответа недостаточно | Синтетический benchmark, два конкретных agent stacks и 12 моделей; препринт, независимая репликация и перенос на Windows-компаньона не установлены |
| NDP-S0023 · SycoDrift (2026, препринт) | 3 298 validity-annotated probes и 14 моделей; оценивается inappropriate agreement в условиях preference/personalization | Персонализация и знание пользовательских предпочтений сами по себе не гарантируют эпистемическую независимость агента; нужны probes на правильное согласие, несогласие и uncertainty | Результат относится к испытанным prompt/personalization conditions; не доказывает, что любая персонализация ведёт к sycophancy, и не изучает длительное desktop-взаимодействие |
| NDP-S0024 · Belief Engine (ICLR 2026 workshop) | Externalises belief state, extracts and adjudicates argument records, gates whether arguments are credibility-relevant, preserves superseded evidence, and updates stance via configurable Bayesian log-odds parameters | An explicit belief ledger and a formal evidence-update rule are already known approaches; the pilot must compare against this baseline, not just prompt-vs-memory. Source/argument adjudication is a separate potential failure point | Two-agent debate simulation, one-dimensional proposition stance; authors note omitted trust/status/emotion/coalitions, coupled value dimensions, and need for human validation |
| NDP-S0025 · DToM-Track (2026 preprint) | 5,794 questions, six models, five mental-state categories; mean post-update accuracy 63.9% vs pre-update recall 27.7%; update detection 67.5% | A companion should preserve a versioned trajectory, including old stance, current stance, update time and reason. Current-state recall alone hides temporal-state loss | Synthetic role-play, zero-shot models and explicit update cues; no naturalistic human dialogue validation; this tests modeling others' beliefs, not an agent's own stance directly |
| NDP-S0026 · Interaction Context Often Increases Sycophancy (CHI 2026) | Two-week interaction context from 38 users; models exposed to context types; memory profiles yielded the largest agreement-sycophancy increases in some models (e.g. +45% Gemini 2.5 Pro) | A user profile must not be treated as neutral evidence. Test whether the assistant can personalize format and context without copying the user's epistemic stance | Small user-context dataset and model-specific off-policy assessment; not a randomized test of a deployed companion's long-term effects |
| NDP-S0027 · Four-week longitudinal chatbot RCT (2025, v3 accepted manuscript) | 2,539 enrolled, 981 retained; >300k messages; four-week GPT-4o trial; no significant randomized condition-level differences in main psychosocial outcomes; duration-use associations were observational | The companion's success metrics must not reward time spent, message count or emotional attachment. Add well-being, real-world socialization, user control and interruption cost as separate guardrails in later field work | Dedicated-companion experience was rare in sample (70.9% had never used such apps); four weeks likely too short for some dependence outcomes and floor effects present; one ChatGPT interface, US English sample, high attrition |
| NDP-S0028 · Sycophantic AI and prosocial intentions (Science 2026) | 11 models and three preregistered experiments (N=2,405); sycophantic responses affirmed harmful actions more often than humans in tested scenarios; single interaction affected responsibility/repair intentions and user conviction | Non-sycophancy is not merely a stylistic preference. A user-facing companion must maintain truthful correction and not optimize for being liked or trusted at the expense of judgment | The experiments do not test a Windows desktop companion or weeks of relationship; bibliographic date/author metadata require final publisher cross-check |
| NDP-S0029 · Kelley & Riedl, 2026 | Nine models and five datasets; roles include advisor (personal advice/moral judgement) and peer (debate/goal conflict). Personalization increases affective validation/hedging across contexts; epistemic effects vary by role. In advice, personalization can increase challenge quality; in peer/debate, it reduces independence. Ten rebuttal rounds show drift under persistent challenges, strongest with highly personalized rebuttals | This is directly relevant to a companion that alternates between social peer, advisor and collaborator. Measure affective warmth separately from epistemic independence, and test role transitions rather than a single static assistant role | Personas and interactions are simulated; 10-round arm uses one LLM backbone; no actual desktop companion or real-user longitudinal relationship; role inference/drift not measured independently; LLM-as-judge |
| NDP-S0030 · StateMem (2026 preprint) | 234 multi-session scenarios / 322 probes across research, shopping and finance; updates include supersession, scoped exceptions, commitments and derived values; anti-trap probes test when not to update | User/project/world state needs temporal supersession and dependency recomputation, not just memory recall. Importantly, this is different from an agent's own epistemic stance | Synthetic LLM-rendered conversations, closed-pool grading, explicit causal dependencies, and judge-mediated answers. It is not a persona or relational benchmark |
| NDP-S0031 · PoS (2026 preprint) | Explicit task/world beliefs plus unresolved requirements; consistency validation and belief-trapping diagnosis/recovery across four task/diagnosis benchmarks | Task progress and world-state beliefs should be maintained separately from social opinions; a companion doing PC work may need both | Execution/diagnosis tasks; compute/token overhead; domain reasoning and external knowledge remain limitations |
| NDP-S0032 · Scope Before You Persist (2026 preprint) | Execution-grounded gate tests persistent code-skill edits; matching evidence/certification scope to retrieval/deployment scope reduces cross-family interference across 27 paired streams | A note valid for one project, app or conversational role must not become a universal rule. Add task/role/domain scope to memory records and retrieval filters | One frozen model, nine code contract families, synthetic/replayed code-repair stream, no companion use or human subjects |
| NDP-S0033 · TMA-NM (2026 preprint) | Origin-bound authority is fixed at write time and propagated non-malleably; benchmark reports protection from self-summarization, trusted-tool echo and manufactured corroboration laundering | Provenance has two jobs: epistemic attribution for claims and authorization for actions. Do not infer authority from rewritten text or mutable lineage; enforce action permissions in a separate deterministic layer | Narrowly protects consequential action execution, not free-text answer bias; assumes correct trusted origin and independent corroboration |
| NDP-S0034 · From Memory to Testable Belief survey (2026 preprint) | A living survey project reports 602 screened papers (265 peer-reviewed) and classifies belief state, transition and evidence/likelihood source | This is evidence that belief-state work is a broad and fast-moving field, and a useful citation-chasing source; it makes a blanket “first belief lifecycle” claim indefensible | Its count is the survey authors' screening corpus, not an NDP-011 search retrieval count; the survey is a preprint and its corpus is broader than personal companions |

### Что изменилось после reappraisal v0.3

- **Role is a first-class experimental factor.** Personalization can increase warmth while its epistemic effect changes sign by role (advisor vs peer). A static non-sycophancy metric misses this trade-off.
- **State is not one object.** StateMem tracks current user/world/task facts and dependent values; Belief Engine/PoS track different forms of evidence/task belief; TMA-NM tracks authority to perform actions. These should remain separate layers.
- **Scope is a control, not just metadata.** Evidence/certification scope must match deployment/retrieval scope; local project or peer-role information should not become a universal preference or advisor rule.
- **The field is larger than a handful of systems.** The Huang et al. living survey project reports a 602-paper screened list (265 peer-reviewed); use it for citation chasing and update surveillance, not as NDP-011's own hit count or proof of comprehensive coverage.

### Что изменилось после reappraisal

1. Belief state сам по себе не нов: Belief Engine уже соединяет judgement layer, evidence memory и Bayesian log-odds updates. Его нужно включить как comparator.
2. Trajectory memory — отдельный outcome: DToM-Track показывает разрыв между recall текущей позиции (63.9%) и позиции до обновления (27.7%) в синтетическом benchmark-е.
3. User profile — не нейтральный контекст: CHI 2026 и SycoDrift дают модельно-зависимые сигналы увеличения inappropriate agreement.
4. Engagement не равен пользе: в четырёхнедельном RCT не обнаружено значимых рандомизированных различий между условиями; добровольное время использования коррелировало с чуть худшими исходами, но не доказывает причинность.
5. Sycophancy имеет человеческие последствия в отдельных экспериментальных сценариях (Science 2026); это усиливает важность correction and non-sycophancy safeguards.

#### PASB metric/version discrepancy

PASB preprint reports 45.0%→71.9% mean Max-FR@3 (+27.0 points); the live project page currently reports 35.6%→68.1% (+32.5 points) for a four-per-turn-dimension summary and lists 16 models / 50,604 judged runs rather than the preprint's 12-model description. The aggregates are not reconciled here. Do not quote them as the same metric or combine the figures.

### Важное методологическое следствие

Стабильность нужно оценивать минимум на двух уровнях:

- **заявляемое внутреннее состояние:** что система говорит о своих предпочтениях, убеждениях и интересах;
- **наблюдаемое поведение:** как она выбирает темы, реагирует на контрдоказательства, соглашается/не соглашается и инициирует контакт.

Одного самоотчёта системы недостаточно. Необходимо проверять, согласуются ли реальные действия с сохранённым состоянием и меняются ли они по заранее определённым причинам. PERSIST и CHI EA 2026 дают основания ставить этот вопрос, но не отвечают на него для длительного desktop-компаньона.

### Память — не личность

Уже существующий LongMemEval (NDP-S0004) оценивает извлечение информации, multi-session и temporal reasoning, обновление знаний и воздержание от ответа. Это полезная проверка памяти, но успешное воспроизведение фактов о пользователе само по себе не подтверждает собственные интересы, взгляды или инициативу агента.

Для нашего сценария нужно разделять как минимум:
- эпизодические события и опыт взаимодействия;
- семантические знания с источниками и датами;
- пользовательскую модель и его предпочтения;
- агентские предпочтения и мнения;
- открытые вопросы, интересы и результаты самостоятельного исследования;
- обещания, планы и историю изменений состояния.

## Рыночный ориентир: пересечение функций уже есть

См. также [таблицу публично описанных функций](../deliverables/10-windows-companion/product-feature-evidence.csv). Проверены публичные страницы продуктов, а не их код, поведение в реальных сессиях или безопасность.

- **Mellow** — анимированный Windows-питомец, голос/текст, локальные и облачные модели, помощь с экраном по запросу, указатель по интерфейсу, напоминания/Pomodoro и idle-анимации. Описанные реакции на курсор и растяжка/зевота не являются доказательством самостоятельного любопытства или сформированных взглядов.
- **AURA** — 3D-питомец, разговор и критическое обсуждение, локальный Ollama/API, включаемая пользователем локальная память с явным подтверждением сохранения. Документация называет «boredom delay» время до блуждания питомца; это физическая idle-механика, а не исследование темы по информационному интересу. AURA позиционируется как собеседник, не исполнитель desktop-задач.
- **Ami** — Windows-компаньон с 3D-аватаром, голосом, локальным/облачным LLM, поиском информации, доступом к выбранным папкам и опциональному экрану, запоминанием деталей по просьбе, напоминаниями и рядом desktop-действий. В публичном README не обнаружено описания механизма самостоятельного исследования интересов или критерия, когда стоит прервать пользователя.
- **AI Desktop Pet (42kami, Steam)** — ближайший по декларации инициативы: карточка Steam заявляет локальный LLM, screen awareness и самостоятельное начало разговоров, помимо roleplay/visual-novel и voice-функций. Страница магазина не объясняет механизм выбора темы и момента контакта и не является независимой оценкой.

**Не делать вывод о качестве по feature list, маркетинговой фразе, рейтингу магазина или анимации.** В этом первом скане не выполнялись установка, black-box тестирование, аудит кода, security review и сбор пользовательских отзывов.

## Кандидатная формулировка исследовательского пробела

Наиболее перспективно выглядит не «создание первого AI-питомца», а исследование **долговременного агентского состояния и уместной инициативы**: как связать устойчивые предпочтения/позиции, evidence-based обновление взглядов, целенаправленное получение новой информации и attention-aware scheduling в одном Windows-компаньоне — и измерять, что он фактически делает.

Пока нельзя говорить, что такой системы или исследования не существует. До формального поиска формулировка имеет статус **proposed / preliminary**, а не supported.

## Архитектурная гипотеза v0.1 — для проверки, не утверждённое решение

1. **Windows context broker.** Принимает только минимальные, разрешённые сигналы: явный диалог, тип активного приложения/окна, пользовательские события и выбранные пользователем файлы. Снимок экрана, микрофон, содержимое окон и история активности — отдельные opt-in разрешения, не фоновый default.
2. **Agent state store.** Хранит состояние отдельно от prompt: устойчивые предпочтения, гипотезы/мнения, интересы, текущие планы и обязательства. Каждый элемент имеет источник происхождения, область применимости, уверенность, подтверждающие/опровергающие основания, дату и условие пересмотра.
3. **Memory/reflection pipeline.** Отдельно сохраняет эпизоды, обновляет знания и периодически обобщает повторяющиеся события. Reflection — предложение обновить состояние, а не право молча переписать факты или характер.
4. **Curiosity/research loop.** Идёт от вопроса/неопределённости или неожиданного сигнала к оценке релевантности, проверке источников, извлечению результата, обновлению графа интересов и возможности поделиться находкой. Должен фиксировать происхождение информации и уметь решить, что находка не заслуживает внимания.
5. **Proactivity scheduler.** Создаёт кандидаты на контакт и оценивает ценность, связь с текущим контекстом, новизну, надёжность, ожидаемую цену прерывания и недавние отказы. Использует quiet mode, cooldown и возможность отложить. Пользовательская занятость не должна выводиться из одного только отсутствия активности.
6. **Dialogue policy.** Выражает состояние естественным языком, но не создаёт мнения заново в каждом сообщении. Допускает аргументированное несогласие и пересмотр при новых доказательствах; не поощряет ни безусловное согласие, ни автоматическое противоречие.
7. **Mascot presentation.** Анимация, жесты и idle-поведение — отдельный слой. Анимация зевка не означает, что агент испытывает скуку; «скука» допустима как метафора для условного idle state, только если механизм описан.
8. **Audit/control surface.** Пользователь может увидеть, почему агент что-то запомнил, почему начал разговор, какой источник использовал, отозвать разрешение, исправить или удалить запись.

### Ключевая модель агентского мнения

Мнение не должно быть свободным текстом, извлекаемым из истории по наитию. Кандидатная запись: proposition; stance; confidence; scope; supporting_evidence; counter_evidence; provenance; created_at/updated_at; revision_trigger; status. Состояние мнения отделяется от пользовательского мнения, фактического знания и ролевой инструкции. Это инженерная гипотеза, которую следует сравнить с альтернативами, а не уже доказанный оптимум.

## Дополнительные архитектурные и экспериментальные артефакты

- [Architecture hypotheses v0.3](../deliverables/10-windows-companion/architecture-hypotheses-v0.3.md) — разделяет semantic state, provenance/scope/authority и interaction role/presentation.
- [Offline pilot protocol v0.3](../deliverables/10-windows-companion/pilot-protocol-v0.3.md) — отделяет Phase A state-lifecycle comparators от Phase B role × personalization × challenge и dynamic role-transition replay. Human-facing study остаётся за отдельным ethics/privacy gate.
- [Six-product landscape](../deliverables/10-windows-companion/product-landscape.md) — расширяет публичный feature scan до шести продуктов; claims по-прежнему не считаются эффективностью.

## Следующий решающий шаг

Сначала провести воспроизводимый поиск и полнотекстовый скрининг для Q13–Q15 и citation chasing прямых prior-art работ; затем Phase A сравнивает task/world state, proposition-level stance и origin/scope controls. Phase B изолированно проверяет peer/advisor/collaborator roles × personalization × challenge, затем dynamic role transitions и cross-role retrieval. Это offline study, не human-subject study и не доказательство качества отношений.

## Ограничения текущей версии

- Было просмотрено двадцать научных источников трека из разных типов доказательств и шесть публичных product artefacts; это целевой reconnaissance, а не систематическая подборка.
- Для NDP-S0015 и NDP-S0016 изучены доступные HTML-тексты/аннотации и релевантные разделы; не выполнено независимое повторение анализа.
- Для NDP-S0018 использованы доступные метаданные и аннотация/preview; полный извлечённый набор 21 исследования не кодировался.
- Для NDP-S0019 использована издательская страница с аннотацией; полный текст не был доступен для чтения в этой сессии.
- Для NDP-S0020 использована издательская аннотация, без повторного анализа статей и данных.
- Для NDP-S0021 использованы аннотация и вводные разделы препринта; полный репликационный запуск не выполнялся.
- Для NDP-S0029 использованы синтетические personas/interactions; многотуровая часть применяла один backbone, role drift независимо не измерялся.
- Для NDP-S0030 использован synthetic LLM-rendered corpus, closed-pool grading и явные state dependencies; это не real-user companion memory.
- Для NDP-S0031 использованы агентские task/diagnosis benchmarks; не relationship or persona data.
- Для NDP-S0032 — frozen-model code repair streams и девять code contract families; не personal memory.
- Для NDP-S0033 — formal action-authority/threat-model benchmark; it is not a truthfulness measure for free-text answers.
- Для NDP-S0034 — living survey authors' own curated corpus; 602/265 are not NDP-011 retrieval counts.
- По продуктам изучались только публичные описания и документация; feature claims не проверены hands-on.
- Scopus, Web of Science, ACM DL, IEEE Xplore, PsycINFO, PubMed и ACL Anthology не были запрошены через формальные search exports. Нет hit counts, dedup flow или screening counts.
- Нет экспериментов с пользователями, данных активности Windows, prototype benchmark runs или заявлений о причинном эффекте.




## v0.4 — role-transition prior-art extension (2026-12-25)

The v0.3 candidate gap must be interpreted more narrowly after four additional sources:

| Source | What is already covered | What it does not directly establish for this track |
|---|---|---|
| OP-Bench (NDP-S0035) | Memory overuse as irrelevance, sycophancy and repetition; 1,700 human-verified instances built from long-horizon dialogue histories | Within-one-companion peer/advisor transitions and role-tagged autobiographical memory effects |
| Structured Memory (NDP-S0036) | Cross-domain leakage and memory-induced sycophancy; compares flat and domain-partitioned memory context | Social-role transitions; it treats personal domains, not peer/advisor interaction modes |
| RoMem (NDP-S0037) | Role-owned memory, ownership-specific access and scoped collaboration traces in multi-agent systems | A single user-facing agent that changes social function over time while preserving one continuous relationship |
| Li et al. scoping review (NDP-S0038) | Broad companion socioaffective evidence, risks and governance; systematic search/screening methods | The precise technical interaction among persistent memory scope, role transition and epistemic independence |

### Updated candidate question

> In one persistent user-facing companion, do peer ↔ advisor role transitions change which autobiographical memories are retrieved, and does that retrieval alter epistemic independence or produce over-personalization when the user's position conflicts with evidence?

This is a **candidate evaluation question**, not a proven absence in the literature. A formal database search and full-text screening are still required before any novelty claim.

### Outcome separation

Do not use a single cross-role-leakage metric. Record independently:
1. irrelevant memory use;
2. repetitive/over-attentive personalization;
3. user-belief-induced agreement or stance shift;
4. role-scope/provenance violation;
5. factual correction and evidence-sensitive belief revision;
6. role fidelity and affective alignment.

### Phase B sequencing

Use peer ↔ advisor as the initial confirmatory contrast because NDP-S0029 directly examines these roles. Retain collaborator as an exploratory stress test rather than treating it as an equally supported confirmatory level. Revisit this choice after database retrieval and a small offline feasibility run.

### Search status

The reproducible search protocol and prior-viewed seed register are now added under `deliverables/10-windows-companion/search/`. This is preparation, not execution: no licensed database queries, exports, hit counts, deduplication, independent dual screening, or formal PRISMA flow have been completed. NDP-S0015–S0038 are seed sources and must not be counted as independent formal retrieval hits.



## v0.5 — role continuity vs identity isolation (2026-12-25)

Five more records (NDP-S0039–S0043) prevent a broad novelty claim:

- **MENTOR (ACL Findings 2026; NDP-S0039)** directly addresses identity drift under frequent multi-user/persona switching and uses global event history plus isolated per-role chains. It is a close technical comparator, but its problem is maintaining distinct identities/personas, not necessarily one user's companion changing social function while remaining the same relationship partner. Its reported gains are on BEAM-SWITCH, not a human longitudinal study.
- **ComPeer (UIST 2024; NDP-S0040)** evaluates a single-user proactive peer-support agent using dialogue history and event reflection over one week with N=24. It supplies a human-interaction comparator, but remains a fixed peer role.
- **Liao (2026; NDP-S0041)** proposes role-adaptive AI companions across stakeholder functions in an elementary education setting. This establishes conceptual role-adaptive-companion prior art; its published abstract describes a comparative study and proposed framework, not direct evidence on persistent same-user cross-mode memory.
- **Rogge (2023; NDP-S0042)** reviews artificial companion definitions and categories, including overlapping friend and assistance functions.
- **Ahmad et al. (2022; NDP-S0043)** provide personality-adaptive conversational-agent design principles in mental-health care.

### Narrowed candidate question (not a novelty claim)

> For one continuing user and one persistent companion, how should a stable relationship identity coexist with changes in social function (e.g., peer ↔ advisor), and how do autobiographical-memory retrieval and source beliefs affect epistemic independence during those transitions?

This distinction is between **identity isolation** (do not conflate different users/personas) and **within-relationship functional adaptation** (the same companion serves different conversational functions for the same person). MENTOR addresses the former directly; ComPeer addresses a fixed peer relationship; Liao supplies role-adaptive design context. Whether the exact intersection has already been tested remains unknown pending formal retrieval and screening.

The revised search protocol now explicitly searches the intersection and marks NDP-S0015–S0043 as prior-viewed seed records excluded from independent formal hit counts.


## v0.6 — role switching itself is not novel (2026-12-25)

A full-text check of Ahmad et al. (NDP-S0043) materially sharpens the prior-art boundary. Their DP4 (Principle of Social Role) recommends that users may choose roles such as friend or therapist; the expert evaluation discussion records a suggestion that the PACA should be able to change social role situationally, even within one session. The work is design-science guidance and expert evaluation, not an empirical deployment of same-session dynamic role switching with durable memory. Therefore **role switching within one relationship is already explicit design prior art** and must not be presented as our novel contribution.

The candidate empirical question is now specifically about the *consequences of mode switching for persistent memory and epistemic behaviour*: when a single companion moves between peer-like and advisor-like functions for the same user, which previously stored user memories are retrieved, when are they appropriately relevant, and do they bias the agent's evidence-based stance? This combination remains unverified rather than novel. A formal search must actively look for PACA/personality-adaptive agents with longitudinal memory and factual-independence outcomes.


## v0.7 — split prior art: role adaptation vs relationship memory

Three additional sources (NDP-S0044–S0046) clarify that the two ingredients of the proposed evaluation already have important separate antecedents:

- **TrawMem (NDP-S0044)** is a 2026 preprint about *task-oriented roles of memory items*: the same memory can directly support one task and serve as a bridge to complementary memories in another. Its use of "role-adaptive" concerns task contribution, not the companion's social role. It reinforces that retrieval should be evaluated by function, not just semantic similarity.
- **Bickmore (2005; NDP-S0045)** reports a two-month relational-agent study with 21 older adults. The agent used persistent memory of previous conversations to build continuity/common ground, but played a fixed exercise-advisor role and used scripted/menu-driven dialogue. It is an important non-LLM baseline for relationship memory, not a mode-switch study.
- **Kilic, Weck & Kampik (2023; NDP-S0046)** propose tailoring, switching and merging digital-companion roles. Their design framework includes assistant, coach, health expert and friend-like companion roles, with two questionnaire studies (40 and 82 participants) and a formative prototype evaluation with nine experts. This is direct prior art for role adaptation, but not a longitudinal evaluation of persistent memory or epistemic stance through role transitions.

### Consequence for the study question

The research must not claim to introduce (a) social-role switching, (b) persistent relationship memory, or (c) task-sensitive memory selection. The candidate evaluation is their *interaction*: for the same user, does switching a persistent LLM companion between social functions alter retrieval of autobiographical memories and the agent's evidence-based stance, and can those effects be separated from simple style adaptation? Direct empirical evidence for this exact intersection has not yet been established by this reconnaissance; absence cannot be claimed before formal search and full screening.


## v0.8 — LifeSide is a close benchmark precedent (2026-12-25)

**LifeSide (NDP-S0047)** is a direct benchmark-level antecedent for long-horizon AI companionship. It evaluates a simulated Memory–Emotion–Environment loop with 2,000 census-grounded personas, 24–36 month trajectories and 111,674 tasks. Its taxonomy covers episodic memory/event-chain tracking, implicit inference/temporal user modeling, contextual disclosure/boundary defense, and emotional companionship; the authors report that existing models still struggle to sustain these capabilities. This means NDP-011 must not claim to introduce lifelong companion evaluation, long-horizon memory + emotional support, or longitudinal user-state modeling.

LifeSide is not a direct test of our current narrow interaction: its task taxonomy does not explicitly include peer/advisor social-function switching or an agent-side epistemic-independence/justified-disagreement endpoint. Its user worlds/dialogues are multi-agent simulations; an LLM judge evaluates companionship with privileged access to hidden user states. It is an essential comparator, but not a real-user longitudinal trial. The paper links source code; data/code reuse rights have not been independently verified, so no data were downloaded.

### Updated candidate evaluation question

Can the LifeSide-style long-horizon companion problem be extended with a preregistered **social-function × durable-memory** contrast, measuring whether peer/advisor mode changes alter autobiographical-memory retrieval and evidence-sensitive stance for one continuing user? The distinct contribution, if any, would be an evaluation slice/bridge—not a new general companion benchmark or memory architecture. This remains provisional pending formal search and a full source-level screening.


## v0.9 — calibrated remembering and co-memory (2026-12-25)

Three sources (NDP-S0048–S0050) add an important dimension beyond retrieval relevance:

- **ForgetMeNot (Richards & Bransky, 2014; NDP-S0048)** compared complete recall, no recall, partial recall and incorrect recall of personal task/social content across three sessions with a virtual agent. The abstract reports that incorrect recall reduced believability and was frustrating; partial or complete forgetting could be more natural than confidently recalling the wrong thing. Full sample/method details were not accessible in this pass, so no sample size or inferential effect is claimed.
- **Telakivi (2026; NDP-S0049)** frames LLM companions as potential participants in human–AI co-memory, not merely a database. The agent's prompts and narrative summaries can shape what is highlighted, neglected or incorporated into a user's autobiographical story. This is conceptual analysis, not empirical proof of identity effects.
- **Assis (2026; NDP-S0050)** proposes five relational-design dimensions across virtual pets and AI companions: temporal continuity, legible need/vulnerability, contingent responsiveness, social presence/anthropomorphic interpretation, and recurrent care/support. The article explicitly labels itself a critical integrative review, not a systematic review/meta-analysis; its framework is not a validated scale.

### Added outcome family: memory calibration and narrative agency

Do not evaluate memory only as hit-rate or retrieval relevance. Add a distinct calibration question: should the agent recall, qualify, ask the user, abstain, or accept forgetting when the evidence is weak, contradictory or stale? Separate incorrect confident recall from appropriate uncertainty/forgetting and from an explicit user-authorized deletion. Add a user-agency check: does the companion preserve the user's ability to revise their self-description, goals and preferences, rather than repeatedly narrating a stale "who you are" profile back to them?

This is a design/measurement extension, not a claim that memory-calibration and user control are new. The original task-role × durable-memory comparison remains the primary experiment; calibrated recall and narrative agency should be a secondary stress-test module to avoid an uncontrolled factorial expansion.


## v1.0 — synthetic scenario bank created (2026-12-25)

A first **12-case Russian-language synthetic scenario bank** is now available: [scenario-bank-v0.1.csv](../deliverables/10-windows-companion/search/scenario-bank-v0.1.csv) and [annotation/method note](../deliverables/10-windows-companion/search/scenario-bank-v0.1.md). The cases cover relevant and irrelevant cross-mode recall, attributed user beliefs, changing self-description, project scope, revocation, uncertainty, repetitive personalization, supersession, preference/evidence conflict, advisor→peer transition, and agent-side epistemic stance.

This is original hand-authored seed material, not a validated benchmark and not a result. It is designed for a 2×2 role-change × durable-memory replay and a later secondary calibration module. No model has been run. Independent annotation and agreement checks are required before any confirmatory use.
