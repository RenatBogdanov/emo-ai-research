# Журнал исследовательской работы

[Открытые PR](https://github.com/RenatBogdanov/emo-ai-research/pulls) · [Issues](https://github.com/RenatBogdanov/emo-ai-research/issues) · [Источники](SOURCES.md) · [История ревью](REVIEW_HISTORY.md)

Журнал фиксирует вопрос, что было проверено, результат относительно сравнения, границы вывода и следующий шаг. Сырые идеи остаются предложениями; отрицательные, спорные и неинформативные результаты не удаляются.

## Активные треки

| ID | Вопрос / работа | Текущий статус | Что продвинет работу | PR / ответственный |
|---|---|---|---|---|
| NDP-001 | Импорт и верификация кандидатной библиографии | Кандидатный корпус; 1 550 записей, 33 повторяющихся названия на 82 строках | Воспроизводимый импорт CSV/JSONL, проверка версий и ручное разрешение дублей | Открыт в PROGRESS.md |
| NDP-002 | Тематический скрининг и классификация корпуса | Не завершён | Решение title/abstract/full text, причина исключения, data_origin и reviewer ID для каждой записи | Открыт |
| NDP-003 | Проверка 61 тезиса матрицы | Предварительная | Для каждого тезиса цепочка claim → публикация → дизайн → данные → результат → риск смещения | Открыт |
| NDP-004 | Воспроизводимость поисковой стратегии | Не подтверждена | Точные запросы по базам, даты, фильтры, экспорт, счётчики и screening flow | Открыт |
| NDP-005 | Рейтинг Top-400 | Редакторские срезы, не воспроизводимый балл | Согласованная рубрика, отдельные оценки прямоты, риска смещения и независимости данных | Открыт |
| NDP-006 | Эксперимент A–E | Проектный черновик | Первичные исходы, расчёт мощности, ясная единица рандомизации; факторный/ablation-дизайн, если нужно разделить компоненты | Открыт |
| NDP-007 | Психометрическая оценка цифровой личности | Исследовательский вопрос | Проверка валидности существующих шкал и необходимость нового инструмента | Открыт |
| NDP-011 | Долгоживущий автономный Windows-компаньон: агентское состояние, curiosity и attention-aware initiative | Evidence map + role-aware architecture/pilot v0.3; candidate gap narrowed to role-conditioned personalization without cross-role epistemic drift | Формальный поиск по базам, citation chasing и full-text screening; затем Phase A state-lifecycle tests and Phase B role × personalization × challenge replay | [Issue #13](https://github.com/RenatBogdanov/emo-ai-research/issues/13) · [PR #14](https://github.com/RenatBogdanov/emo-ai-research/pull/14) draft, не влит |
| NDP-008 | Внешняя валидность benchmark-ов длинной цифровой личности | Exploratory scoping review; исходный тезис об отсутствии общего benchmark-а отозван после обнаружения REMP; учтены LOCOMO-CONV, AgenticLOCI и LoCoMo-Plus | Сверить full text, проверить права наборов, запустить воспроизводимую репликацию и bridge-validity matrix; не заявлять систематическую полноту | [Issue #3](https://github.com/RenatBogdanov/emo-ai-research/issues/3) · [PR #4](https://github.com/RenatBogdanov/emo-ai-research/pull/4) влит; exploratory review продолжается |

## Журнал завершённых изменений

| Дата | ID | PR | Изменение / результат | Статус и следующий шаг |
|---|---|---|---|---|
| 2026-12-25 | NDP-000 | [#1](https://github.com/RenatBogdanov/emo-ai-research/pull/1) | Импортирован аудит входного архива и выровнена документация; 1 550 записей квалифицированы как кандидатная библиография, научные выводы не повышались | Методологическая база обновлена; следующий шаг — импорт исходных массивов и скрининг |
| 2026-12-25 | GOV-001 | [#2](https://github.com/RenatBogdanov/emo-ai-research/pull/2) | Внедрён воспроизводимый процесс: предварительный план, source ledger, три журнала, PR review gate, issue/PR templates и CI-проверка | Научные утверждения не менялись; следующий шаг — открыть первичный screening трек NDP-001/NDP-002 |
| 2026-12-25 | NDP-008 | [#4](https://github.com/RenatBogdanov/emo-ai-research/pull/4) | Опубликован exploratory-аудит внешней валидности: 14 работ, 8 записей наборов данных/прав; гипотеза об отсутствии интегрированного REMP-подобного benchmark-а отозвана | Влит в main (`fa5c53d`); следующий шаг — воспроизводимый поиск, full-text screening и benchmark bridge audit |
| 2026-12-25 | GOV-002 | [#8](https://github.com/RenatBogdanov/emo-ai-research/pull/8) | Обновлена публичная витрина проекта, добавлены русскоязычное руководство сообщества, правила поведения и структурированные формы для исследовательских предложений/проверки источников | Научные выводы не менялись; следующий шаг — рассмотреть PR и отдельно применить About metadata (description/topics) |
| 2026-12-25 | GOV-003 | [#9](https://github.com/RenatBogdanov/emo-ai-research/pull/9) | Принята стандартная MIT для оригинальных материалов проекта; добавлены текст LICENSE, badge, оговорка о материалах третьих лиц и CI-проверка | Влит squash-коммитом `4a4dfccfdccf34e590e5adbf56d8ed99215a0982`; PR head CI success; научные выводы не менялись |
| 2026-12-25 | NDP-011 | [#14](https://github.com/RenatBogdanov/emo-ai-research/pull/14) | Targeted reappraisal расширил корпус NDP-011 до NDP-S0015–NDP-S0034. Новые источники выявляют role-dependent personalization effects (Kelley/Riedl), state tracking (StateMem), task beliefs (PoS), scoped persistence (Scope Before You Persist), origin-bound action authority (TMA-NM) и survey/citation graph. Novelty сужена до role-conditioned personalization без cross-role epistemic drift; v0.3 pilot separates Phase A state mechanisms and Phase B role × personalization × challenge | Draft, не влит; следующий шаг — формальный database search/full-text extraction и проверка первого узкого offline-пилота |
| 2026-12-25 | GOV-004 | [#10](https://github.com/RenatBogdanov/emo-ai-research/pull/10) | Послеслияния обновлены записи PR #9: фактический merge SHA и успешные проверки внесены в журналы | Документационная синхронизация; научные выводы не менялись; новые первичные научные источники не использовались |

| 2026-12-25 | NDP-011 v0.4 | [#14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), draft | Зафиксированы NDP-S0035–S0038, reproducible search protocol v0.1, screening-seed register и корректировка Phase B (peer ↔ advisor confirmatory; collaborator exploratory). Formal database search по-прежнему не выполнен; hit counts, exports и dedup отсутствуют. | Draft, не влит; следующий шаг — database retrieval/export и независимый screening |

| 2026-12-25 | NDP-011 v0.5 | [#14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), draft | Расширен seed-set NDP-S0039–S0043: MENTOR (ACL 2026), ComPeer (UIST 2024, N=24, one week), role-adaptive companion framework (Liao 2026), artificial-companion systematic review и PACA design-science work. Candidate boundary уточнена до одного пользователя и одного непрерывного компаньона, меняющего социальную функцию; отличать identity isolation от within-relationship functional adaptation. Formal database retrieval по-прежнему не выполнен. | Draft, не влит; нужен systematic retrieval and screening |

| 2026-12-25 | NDP-011 v0.6 | [#14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), draft | Full-text reappraisal Ahmad et al. (NDP-S0043) confirms selectable social roles and situational switching even within one session are established design prior art. Novelty claim further narrowed: evaluate how mode switches interact with durable cross-session memory retrieval and evidence-based agent stance. Added Q-R5 for personality-adaptive CA and within-session role-change literature; source/seed appraisal and architecture constraints updated. | Draft, не влит; exact intersection remains unverified pending formal search |

| 2026-12-25 | NDP-011 v0.7 | [#14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), draft | Добавлены NDP-S0044–S0046: TrawMem (task roles of memory items), Bickmore 2005 (two-month fixed-role relational agent with persistent memory, N=21), Kilic et al. 2023 (digital-companion role switching/merging; two user studies + expert prototype). Pilot separated role adaptation and durable memory with a 2×2 comparator before retrieval-policy ablation. Это prior-art correction, не claim о новизне. | Draft, не влит; exact intersection remains unverified pending formal search |

| 2026-12-25 | NDP-011 v0.8 | [#14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), draft | Добавлен NDP-S0047 LifeSide (2026): long-horizon simulated companion benchmark, 2,000 personas, 24–36 month trajectories, 111,674 tasks; зарегистрирован NDP-D0009 с правами на датасет pending. Novelty correction: no new lifelong-companion benchmark claim; possible extension is peer/advisor role transition + agent-side evidence-sensitive stance beyond LifeSide's explicit taxonomy. | Draft, не влит; full database retrieval and screening remain pending |

| 2026-12-25 | NDP-011 v0.9 | [#14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), draft | Добавлены NDP-S0048–S0050: ForgetMeNot (memory recall/forgetting over three sessions), Telakivi 2026 (human-AI co-memory and narrative agency), Assis 2026 (critical integrative relational-design review). В pilot добавлен отдельный secondary replay module: recall/qualify/ask/abstain/forget/revoke for stale, conflicting or evolving autobiographical information. Source count 36 (NDP-S0015–S0050); seed register and Q-R8/Q-R9 updated. | Draft, не влит; formal database retrieval remains not run |

| 2026-12-25 | NDP-011 v1.0 | [#14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), draft | Создан 12-case Russian synthetic scenario bank v0.1 (16-column CSV + annotation guide); covers 2×2 fixed/change role × no/durable memory and memory calibration/epistemic failures. Schema correction applied; all 12 cases now intended to have 16 fields. No model runs or human data; requires independent double annotation and reliability pilot before confirmatory use. | Draft, не влит; feasibility/annotation check next |

| 2026-12-25 | NDP-011 v1.1 | [#14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), draft | Добавлен сценарный CSV validator в tools/check_repository.py и подключён к существующему repository-check CI. Run [#51799682192](https://github.com/RenatBogdanov/emo-ai-research/actions/runs/51799682192) завершился success; schema 16 columns, 12 unique IDs, required annotations and peer/advisor values validated. Научная валидность/согласованность разметки не проверялась CI. | Draft, не влит; независимая экспертная разметка остаётся следующим gate |

## Правила журнала

- Не переписывать старый результат без отдельной записи о коррекции.
- Для исследовательской работы всегда указать знаменатель, единицу анализа и источник сравнения.
- Сохранять исходный и пересмотренный статус; объяснять, почему он изменился.
- В PR, не затрагивающем научные источники, явно писать «новые первичные научные источники не использовались».
