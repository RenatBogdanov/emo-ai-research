# Windows desktop companion — исследовательский пакет

Связанные материалы:
- Issue: [NDP-011](https://github.com/RenatBogdanov/emo-ai-research/issues/13)
- Протокол: [NDP-011 research protocol](../../docs/research-tracks/NDP-011-windows-desktop-companion.md)
- Исследовательская карта: [evidence map](../../docs/19-windows-companion-evidence-map.md)
- Поведенческая спецификация: [v0.1](behavioural-spec-v0.1.md)
- Product feature scan: [CSV evidence table](product-feature-evidence.csv) · [six-product landscape](product-landscape.md)
- Architecture hypotheses: [v0.1](architecture-hypotheses-v0.1.md) · [revised v0.2](architecture-hypotheses-v0.2.md)
- Detailed offline evaluation: [pilot protocol v0.1](pilot-protocol-v0.1.md) · [revised v0.2](pilot-protocol-v0.2.md)
- [Targeted evidence reappraisal v0.2](../../docs/20-ndp-011-evidence-reappraisal.md)

## Состояние

Версия 0.1 — предварительная карта по web-index reconnaissance от 2026-12-25. Это не систематический обзор, не исчерпывающий market scan, не hands-on сравнение приложений и не подтверждённая архитектура. Targeted evidence reappraisal v0.2 добавляет пять источников и меняет candidate novelty claim и первый пилот.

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
