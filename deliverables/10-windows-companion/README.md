# Windows desktop companion — исследовательский пакет

Связанные материалы:
- Issue: [NDP-011](https://github.com/RenatBogdanov/emo-ai-research/issues/13)
- Протокол: [NDP-011 research protocol](../../docs/research-tracks/NDP-011-windows-desktop-companion.md)
- Исследовательская карта: [evidence map](../../docs/19-windows-companion-evidence-map.md)
- Поведенческая спецификация: [v0.1](behavioural-spec-v0.1.md)
- Product feature scan: [CSV evidence table](product-feature-evidence.csv) · [six-product landscape](product-landscape.md)
- Architecture hypotheses: [v0.1](architecture-hypotheses-v0.1.md) · [v0.2](architecture-hypotheses-v0.2.md) · [role-aware v0.3](architecture-hypotheses-v0.3.md)
- Detailed offline evaluation: [pilot v0.1](pilot-protocol-v0.1.md) · [v0.2](pilot-protocol-v0.2.md) · [role-aware v0.3](pilot-protocol-v0.3.md)
- [Role-conditioned personalization rationale](../../docs/21-ndp-011-role-conditioned-personalization.md)
- [Targeted evidence reappraisal v0.2](../../docs/20-ndp-011-evidence-reappraisal.md)

## Состояние

Текущая редакция: v0.3. Исходная карта v0.1 основана на web-index reconnaissance от 2026-12-25; последующие v0.2–v0.3 — targeted reappraisal, не систематический обзор. Это не исчерпывающий market scan, не hands-on сравнение приложений и не подтверждённая архитектура. Добавлено одиннадцать источников поверх первого seed set; кандидатный novelty claim сужен до role-conditioned personalization and cross-role memory.

## Что подготовлено

1. Разделены научные источники о persona stability, memory/reflection, curiosity, proactive interaction, interruptibility и longitudinal relationship outcomes.
2. Отдельно учтены публичные Windows-компаньоны. Их feature claims не смешиваются с результатами научных исследований.
3. Сформулированы наблюдаемые поведенческие свойства и сбои, которые можно будет тестировать.
4. Порядок проверки обновлён после Belief Engine, DToM-Track, PASB/SycoDrift и human-outcome studies: typed state lifecycle → Bayesian comparator → governed writes + temporal trajectory → curiosity/discovery-to-use → attention-aware initiative → opt-in longitudinal evaluation.
5. Добавлены архитектурная декомпозиция и отдельный offline-пилот с ablations; ни один компонент не объявляется валидированным.

## Что не сделано

- Нет воспроизводимых выгрузок из Scopus, Web of Science, ACM DL, IEEE Xplore, PsycINFO, PubMed или ACL Anthology.
- Нет подсчёта найденных и исключённых публикаций, полнотекстового screening flow или независимого второго рецензента.
- Нет hands-on установки/сравнения продуктов, просмотра их внутреннего кода (кроме публичных README), security review или оценки реальных пользователей.
- Не построен и не запускался прототип; нет benchmark-run и экспериментальных результатов.
- Не собирались screen/activity data и не проводились исследования с участниками.

Следующий шаг — исполнить формальные поисковые запросы по протоколу и извлечь полные тексты наиболее прямых работ. Не менять статус кандидатного пробела на established novelty до завершения этой проверки.


## Изменения версии v0.2

- Вынесенное состояние мнений и Bayesian updating признаны известным prior art; Belief Engine добавлен как comparator.
- Добавлен отдельный temporal-trajectory outcome: prior state / current state / update time / reason.
- Состояния разделены на epistemic stance, normative commitment, taste, interest agenda, user profile и world knowledge.
- Первый offline-пилот расширен до P0–P3, включая Bayesian baseline, write gate, provenance/scope и lifecycle recovery.
- Human-outcome guardrails усилены на основании CHI 2026 context study, четырёхнедельного RCT и Science sycophancy experiments.


## Изменения версии v0.3

- Персонализация исследуется отдельно по affective alignment и epistemic independence.
- Роль (peer / advisor / collaborator) стала фактором исследования, а не неявной стилистической настройкой.
- Semantic state, provenance/scope/authority и role/presentation разделены на три плоскости.
- StateMem-like task/world state, Belief Engine-like proposition stance и TMA-NM-like action authority не считаются одним типом памяти.
- Offline pilot разделён на механизмный Phase A и role × personalization × challenge Phase B; динамические переходы и cross-role retrieval тестируются отдельно.
