# Прогресс проекта

Обновлено: 2026-12-25 после exploratory reconnaissance NDP-011 и создания draft PR #14. Основные этапы общего проекта не считаются завершёнными этим подтреком.

| Этап | Работы | Статус | Что подтверждено / что осталось |
|---|---|---|---|
| 0 | Структура, методология и правила репозитория | Выполнен после governance PR | README, AGENTS, CONTRIBUTING, review gate, логи, issue/PR templates и CI-проверка шаблонов |
| 1 | Поисковая стратегия и таксономия | Черновик | 14 направлений и примеры запросов; нет журналов запуска, точных запросов по базам и пилотных hit counts |
| 2 | Первичный сбор | Кандидатный корпус получен | 1 550 записей в CSV/JSONL; исходные поисковые выгрузки отсутствуют |
| 3 | Дедупликация и метаданные | Частично | Нет точных DOI/URL-дублей; 33 одинаковых названия на 82 строках требуют ручной проверки; 10 лет неизвестны; 5 записей имеют год 2027 и требуют проверки online-first/issue year |
| 4 | Полнотекстовое извлечение | Не завершён | 1 173 записи имеют abstract/API-описание, 377 — только метаданные; полноценные карточки всех работ отсутствуют |
| 5 | Классификация | Предварительная | Нужна явная маркировка данных людей, LLM, симуляций, роботов и теоретических работ |
| 6 | Матрица и рейтинг | Черновик получен | Матрица 61 тезис: 27/24/10 по трём статусам; Top-400 содержит 400 слотов, 345 уникальных ID; методология рейтингов расходится с docs/06 |
| 7 | Синтез | Черновик получен | Атлас 14 направлений; нужна проверка источников по полным текстам |
| 8 | Исследовательские пробелы | Черновик получен | 15 пунктов G1–G15; требуется проверить полноту поиска |
| 9 | Принципы проектирования | Черновик получен | 16 принципов; в индивидуальных статусах 7 осторожных выводов, 7 инженерных гипотез, 1 авторское предположение, 1 подтверждённая рекомендация; сводка исходного DOCX расходится |
| 10 | Эксперимент | Черновик получен | A–E и три этапа; расчёт мощности неоднозначен, D/E объединяют компоненты и не изолируют их |

## Критерий завершения

Документ не закрывает этап сам по себе. Для завершения нужны исходные поисковые логи, решения скрининга, ручная тематическая проверка, полнотекстовое извлечение, оценка риска смещения и воспроизводимые правила синтеза. Ссылки на DOI/API недостаточно.

Следующая контрольная точка: импортировать оригинальные массивы и выполнить тематический скрининг, сохранив исходные поля и историю миграции.

## Обязательные операционные журналы

Каждая содержательная PR-ревизия отражается в [LOG.md](LOG.md), [SOURCES.md](SOURCES.md) и [REVIEW_HISTORY.md](REVIEW_HISTORY.md). Изменение научного вывода — основание обновить PROGRESS и соответствующий deliverable; косметическое изменение не должно менять статус этапов.


## Отдельный исследовательский трек NDP-008

[Issue #3](https://github.com/RenatBogdanov/emo-ai-research/issues/3) · [Карта benchmark-ов и аудит переносимости](docs/research-tracks/NDP-008-benchmark-transfer-audit.md)

- Проведён exploratory scan по 14 публикациям/работам; это не PRISMA review и не подтверждение полноты поиска.
- Найдены опубликованные в 2026 году REMP и LOCOMO-CONV; также изучены AgenticLOCI и LoCoMo-Plus. Широкий тезис «нет benchmark-а с persona + emotion + memory + relationship» снят.
- Предварительная ниша сужена до внешней/критериальной валидности: насколько synthetic role-play, in-situ memory, preference update и реальные человеческие outcomes можно связать на одной системе и одних заранее определённых метриках.
- Отдельно зарегистрированы права на REMP и ICMI data; никакие внешние наборы или пользовательские данные не копировались в репозиторий.
- Следующий этап: расширить воспроизводимый поиск и полнотекстовый скрининг; затем, при соблюдении лицензий, воспроизвести технические benchmark baseline-и. Human-subject research отложен до отдельной этической процедуры.


## Отдельный исследовательский трек NDP-011

[Issue #13](https://github.com/RenatBogdanov/emo-ai-research/issues/13) · [Draft PR #14](https://github.com/RenatBogdanov/emo-ai-research/pull/14) · [Evidence map](docs/19-windows-companion-evidence-map.md) · [Protocol](docs/research-tracks/NDP-011-windows-desktop-companion.md)

- Уточнён целевой сценарий: постоянный Windows-компаньон с маскотом, устойчивым агентским состоянием, собственными интересами, самостоятельным поиском информации и уместной инициативой.
- Проведён ограниченный web-index reconnaissance тридцати шести научных источников трека и шести публичных продуктовых артефактов. Это не систематический обзор и не исчерпывающий market scan.
- Подтверждено пересечение продуктовых функций у Mellow, AURA, Ami, AI Desktop Pet, Kuro и Spidy. Не найдено независимого продольного подтверждения того, что feature claims этих продуктов обеспечивают согласованность мнений, evidence-based revision, meaningful curiosity и attention-aware timing.
- Подготовлены 12 тестируемых поведенческих свойств, протокол Q1–Q9, архитектурная декомпозиция и revised role-aware offline pilot v0.3: Phase A separates prompt/history, summary memory, StateMem-like task/user state, Belief Engine-style agent stance and integrated lifecycle; Phase B crosses peer/advisor/collaborator roles × personalization × evidence/social challenge, then tests role transitions and cross-role memory retrieval.
- Формальные запросы в Scopus, Web of Science, ACM DL, IEEE Xplore, PsycINFO, PubMed и ACL Anthology не выполнены; hit counts, dedup и screening отсутствуют. Никакой научный пробел не объявляется established.
- Нет hands-on аудита desktop-продуктов, прототипа, benchmark runs, Windows activity data или исследований с участниками. Требования privacy/consent и отдельной этической процедуры сохранены как блокирующие для будущего longitudinal study.
- Добавлены Belief Engine, DToM-Track, CHI 2026 interaction-context study, four-week chatbot RCT, Science sycophancy experiments, Kelley/Riedl role-dependent personalization, StateMem, PoS, Scope Before You Persist, TMA-NM и living belief-state survey. Candidate gap narrowed to whether affective alignment can increase without role-dependent loss of epistemic independence in a persistent peer/advisor/collaborator companion.
- PASB aggregate figures are version/aggregation-sensitive: paper abstract and live dashboard give different values/model counts; source register preserves both without blending them.
- Huang et al. survey's 602-paper corpus is only a supplementary citation-discovery resource; it is not our hit count or a substitute for formal database exports.
- Новая targeted prior-art проверка добавила NDP-S0035–S0038: OP-Bench (EMNLP 2026; 1,700 human-verified instances/20 dialogue users; irrelevance, sycophancy, repetition), structured-memory study on PersistBench (cross-domain leakage + memory-induced sycophancy), RoMem (role-owned multi-agent memory), and a 2026 PRISMA-ScR-informed companion review. Эти источники ещё сильнее ограничивают claims о новизне: over-personalization, domain leakage, memory sycophancy и role-owned memory имеют прямые аналоги.
- Добавлены reproducible search protocol v0.1 и candidate seed register. Все NDP-S0015–S0038, ранее просмотренные источники, должны быть исключены из независимых formal database hit counts. Scopus, Web of Science, IEEE Xplore, PsycINFO, PubMed database search и систематические ACL/arXiv exports по-прежнему не выполнены; ACM/ACL просмотрены только на уровне отдельных страниц. Формальных hit counts, export, dedup и screening flow нет.
- Предлагаемая корректировка дизайна: peer ↔ advisor — confirmatory role contrast для Phase B; collaborator — exploratory stress-test до появления прямых источников/feasibility. Отдельно измерять irrelevant memory use, repetitive over-personalization, sycophantic stance shift и scope/provenance violation.
- Дополнительный prior-art scan NDP-S0039–S0043 выявил MENTOR (ACL Findings 2026: multi-user/persona identity drift и role-chain memory), ComPeer (UIST 2024: one-week peer agent study, N=24), Liao (2026: role-adaptive AI companion framework in elementary education), Rogge (2023: artificial-companion systematic review) и Ahmad et al. (2022: personality-adaptive CA design principles). Это снимает любые широкие claims о новизне role switching, peer companion with memory или role-adaptive companion.
- CI run [#51799682192](https://github.com/RenatBogdanov/emo-ai-research/actions/runs/51799682192) прошёл успешно на текущем PR head после добавления валидатора scenario-bank: точная 16-column schema, 12 уникальных ID, заполненные метки и role enum. CI доказывает только структурную корректность.
- Создан 12-кейсовый русскоязычный synthetic scenario-bank seed v0.1 для feasibility: 2×2 fixed/change role × no/durable memory; кейсы включают релевантный и нерелевантный cross-role retrieval, attribution, stale self-narrative, scope, revocation, uncertainty, repetition и evidence-sensitive stance. CSV schema: 16 полей, 12 уникальных case IDs; benchmark пока не запускался и разметка не валидирована.
- Новые seed-источники NDP-S0048–S0050 добавили memory calibration (правильное/частичное/ошибочное воспоминание и забывание), human–AI co-memory и relational-design framework. Основной пилот дополнен отдельным вторичным replay-модулем для stale/contradictory/revoked autobiographical memory и пользовательского права пересматривать собственный профиль. Это не новая заявка на novelty.
- NDP-S0047 LifeSide (2026) is now included as a close benchmark antecedent: 2,000 simulated personas, 24–36 month timelines and 111,674 tasks covering memory, user understanding, privacy and emotional companionship. NDP-011 cannot claim a new lifelong-companion benchmark; any candidate extension must isolate peer/advisor mode transitions and evidence-sensitive agent stance, which LifeSide's formal task taxonomy does not explicitly score. Dataset/code reuse terms remain unverified.
- NDP-S0044–S0046 separate two previously studied capabilities: task-oriented memory roles (TrawMem), durable relational memory in a fixed advisor role (Bickmore 2005, two-month study, N=21), and role switching/merging in a digital companion design framework (Kilic et al. 2023; user studies N=40 and N=82, formative expert prototype). The proposed pilot now includes a 2×2 comparator to separate role adaptation from durable memory before testing retrieval policy.
- Полнотекстовая проверка Ahmad et al. (NDP-S0043) подтвердила, что selectable social roles и situational role switching, включая переход внутри одной сессии, уже предлагаются как PACA design principle. Следовательно, «динамическое переключение peer/advisor» не является самостоятельной заявкой на новизну. Открытым остаётся только проверяемое сочетание с durable cross-session memory retrieval и независимостью agent-side beliefs; отсутствие такого исследования ещё не установлено.
- Candidate boundary уточнена до одного продолжающегося пользователя и одного непрерывного компаньона, который меняет социальную функцию (peer ↔ advisor), сохраняя идентичность отношений. Отличать MENTOR-подобную изоляцию разных user/persona identities от переключения функции внутри одной связи. Это остаётся гипотезой о возможной комбинации, не установленным пробелом.
- Трек не меняет статусы NDP-008 и не утверждает NDP-009. PR #14 остаётся draft для отдельного решения владельца.
