# Прогресс проекта

Обновлено: 2026-12-25 после exploratory-пакета NDP-011 (draft PR #15); formal review и empirical validation ещё не выполнены.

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


## Отдельный прикладной трек NDP-011

[Issue #13](https://github.com/RenatBogdanov/emo-ai-research/issues/13) · [Draft PR #15](https://github.com/RenatBogdanov/emo-ai-research/pull/15) · [Пакет Windows-компаньона](deliverables/10-windows-companion/README.md)

- Основной прикладной сценарий уточнён: persistent Windows desktop companion с mascot/avatar, agent-side opinion stability, memory continuity, context-relevant curiosity, attention-aware initiative.
- Предварительный public-feature scan охватил AURA by Layar Digital, AI Desktop Pet, Mellow, Ami, Kuro и Spidy. Поэтому широкая новизна Windows AI mascot / desktop pet / proactive chat / memory не заявляется.
- Созданы behavioural spec, архитектурные гипотезы и staged offline pilot; первый экспериментальный приоритет — agent-side opinion stability и provenance-aware memory writes, до live desktop sensing.
- Доказательства пока exploratory: formal database searches, deduplication, full-text extraction, independent product trials and benchmark runs are outstanding. Human-subject study и сбор real screen/activity data не проводились.
- Следующий шаг: формальный поиск по NDP-011, screening, quality appraisal и source-level extraction; затем baseline/ablation harness для трёх условий (prompt-only, summary-memory, structured state + gated writes). Любой human-facing pilot требует separate ethics/privacy gate.

## Отдельный исследовательский трек NDP-008

[Issue #3](https://github.com/RenatBogdanov/emo-ai-research/issues/3) · [Карта benchmark-ов и аудит переносимости](docs/research-tracks/NDP-008-benchmark-transfer-audit.md)

- Проведён exploratory scan по 14 публикациям/работам; это не PRISMA review и не подтверждение полноты поиска.
- Найдены опубликованные в 2026 году REMP и LOCOMO-CONV; также изучены AgenticLOCI и LoCoMo-Plus. Широкий тезис «нет benchmark-а с persona + emotion + memory + relationship» снят.
- Предварительная ниша сужена до внешней/критериальной валидности: насколько synthetic role-play, in-situ memory, preference update и реальные человеческие outcomes можно связать на одной системе и одних заранее определённых метриках.
- Отдельно зарегистрированы права на REMP и ICMI data; никакие внешние наборы или пользовательские данные не копировались в репозиторий.
- Следующий этап: расширить воспроизводимый поиск и полнотекстовый скрининг; затем, при соблюдении лицензий, воспроизвести технические benchmark baseline-и. Human-subject research отложен до отдельной этической процедуры.
