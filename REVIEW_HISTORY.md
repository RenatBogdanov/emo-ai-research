# История рецензирования и решений

Здесь фиксируется, как PR изменили научные утверждения, методологию, границы вывода или процесс. Запись «научный вывод не изменился» обязательна для PR, которые не меняют доказательную часть.

- **2026-12-25 · [PR #14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), draft.** Начат NDP-011 по Issue #13. Подготовлены evidence map, post-reconnaissance protocol, поведенческая спецификация и feature scan публичных Windows-компаньонов. Формулировка «такой категории нет» отклонена: найдено функциональное пересечение у Mellow, AURA, Ami и AI Desktop Pet. Более узкая гипотеза о недостаточно проверенной связке agent-side opinion stability/revision, curiosity-driven discovery-to-use и attention-aware initiative оставлена candidate gap, не установленным фактом. Научный статус — preliminary/proposed; семь научных источников оценены с разной полнотой (полнотекстовые разделы/abstract/publisher preview), продуктовые страницы не считаются научными доказательствами. Формальные database searches, hit counts, dedup, full screening, hands-on product audit, prototype and benchmark runs не выполнены; human-subject research не проводилось. Научный вывод ограничен exploratory scan; PR оставлен draft и не влит, ожидается отдельное решение владельца.

- **2026-12-25 · [PR #1](https://github.com/RenatBogdanov/emo-ai-research/pull/1).** Базовый аудит входного архива. В main внесена кандидатная библиография как статус, не как подтверждённый систематический обзор; матрица, рейтинги и проектные принципы оставлены предварительными. Научное открытие не добавлено. Основные блокеры: нет воспроизводимых поисковых журналов и полнотекстового извлечения по всему корпусу; рейтинги имеют 345 уникальных ID на 400 позициях; эксперимент A–E пока не изолирует компоненты.

- **2026-12-25 · [PR #2](https://github.com/RenatBogdanov/emo-ai-research/pull/2).** Рассмотрен governance diff: исследовательские правила, роли стюарда, source ledger, тройной журнал, PR/issue templates, schema templates и CI-проверка. Методологические практики whales2human перенесены как workflow, а не как научные данные или содержание по цифровой личности. Научный вывод не изменился; шкала progress проекта не добавлялась. Блокирующая настройка: GitHub сообщает, что main не защищён; доступная интеграция не позволяет изменять branch protection/rulesets. PR проверен по JSON/CSV-схемам и ссылочной структуре до финального review head SHA.

- **2026-12-25 · [PR #4](https://github.com/RenatBogdanov/emo-ai-research/pull/4).** Рецензирование и слияние NDP-008. Содержательная ревизия проверена на head `e09fb4ca52fa7a4f3ad9d1e6f9d711204dd1a950`; финальный PR head `b5f3229eeace37f3175a9a443a6d62610e590a06` прошёл [GitHub Actions](https://github.com/RenatBogdanov/emo-ai-research/actions/runs/51769314933) (success). Слияние: `fa5c53d56e09f9766a34b998bc39729486368a7a`. Широкий тезис об отсутствии интегрированного benchmark-а отозван: REMP уже охватывает persona, emotion, memory и relational continuity на long-horizon fictional role-play. Ниша сужена до внешней/критериальной валидности между synthetic role-play, contextual memory use, preference updates и повторными human outcomes. Зарегистрированы 14 публикаций и 8 наборов данных/прав; данные не копировались. Ограничения: exploratory web-index scan, без PRISMA/полных поисковых выгрузок и без систематического full-text screening всех работ; научный вывод остаётся предварительным. Новых экспериментов с участниками не проводилось.

- **2026-12-25 · [PR #8](https://github.com/RenatBogdanov/emo-ai-research/pull/8).** Проверена русскоязычная витрина проекта, структура навигации, формы issues и политика сообщества. README различает действующую тему Natural Digital Personality и предложенное, но не утверждённое расширение NDP-009; цифры входного архива сохранены с оговоркой о кандидатном статусе. Добавлены COMMUNITY.md, CODE_OF_CONDUCT.md и две формы GitHub Issue Forms. Новые научные источники/данные и научные выводы не добавлялись; для механики GitHub использованы GOV-REF-002–GOV-REF-004. Лицензия намеренно не выбрана за владельца. Проверка CI на исходном head PR завершилась success; после обновления журналов потребуется повторный прогон. GitHub About description/topics остаются отдельным изменением метаданных и здесь только предложены.

- **2026-12-25 · [PR #9](https://github.com/RenatBogdanov/emo-ai-research/pull/9).** Принятие стандартной MIT License. Текст `LICENSE` побуквенно сверён с SPDX License List; изменена только строка copyright holder. README, COMMUNITY.md и CONTRIBUTING.md поясняют, что MIT распространяется на оригинальные материалы, права на которые есть у правообладателя, и не переоформляет сторонние публикации, код, датасеты или модели. CI на финальном PR head `3f4c8c1ac9f41fd1902e03eca98635fc0f1c0374` прошёл [успешно](https://github.com/RenatBogdanov/emo-ai-research/actions/runs/51775732791). Слияние: `4a4dfccfdccf34e590e5adbf56d8ed99215a0982`. Научные выводы не изменялись; новых научных источников/данных не добавлялось.

- **2026-12-25 · [PR #10](https://github.com/RenatBogdanov/emo-ai-research/pull/10).** Послеслияния синхронизация журналов: исправлена промежуточная формулировка статуса PR #9 и добавлен фактический merge SHA. Научные выводы, лицензия и исследовательские данные не менялись; новых источников не использовано.

## Правила ведения

- Добавлять новую датированную запись на каждый слитый PR.
- Указывать PR, проверенный head SHA, объект проверки, обнаруженные ошибки, решение и основание.
- Разделять planned, amended и post hoc analysis.
- Сохранять прежние записи при коррекции: исправление добавляет новый след, а не стирает историю.
- Отдельно сообщать, изменились ли статусы утверждений, PROGRESS и публичный README.


- **2026-12-25 · Расширение draft [PR #14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), NDP-011.** После обнаружения параллельного draft PR #15 материалы были сверены и консолидированы в исходной ветке #14; PR #15 закрывается как дубликат после переноса непересекающихся артефактов. PR #14 дополнен source records NDP-S0022–S0023 (PASB и SycoDrift), product records NDP-P0005–P0006 (Kuro и Spidy), расширенной шестипродуктовой сравнительной картой, архитектурными гипотезами и отдельным offline pilot protocol. Это уточняет механизм memory-write governance и добавляет проверяемые ablations для curiosity и initiative timing, но не повышает статус candidate gap до established. Formal database searches, full-text screening, product runtime trials, benchmark execution and human study всё ещё не выполнены. PR остаётся draft; научная и архитектурная валидность не подтверждена.


- **2026-12-25 · Targeted evidence reappraisal and v0.2 pilot revision in draft [PR #14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), NDP-011.** Added NDP-S0024–S0028: Belief Engine (ICLR 2026 workshop), DToM-Track (2026 preprint), CHI 2026 interaction-context sycophancy study (38 real-user contexts), four-week chatbot RCT (arXiv v3 accepted manuscript) and Science sycophancy experiments (N=2,405; PubMed metadata). This materially narrows novelty: external belief state/Bayesian updating and temporal belief tracking are prior art. Pilot v0.2 compares four conditions (prompt/history, summary memory, Belief Engine-style Bayesian state, hybrid governed state lifecycle) and separates epistemic, normative, taste, interest and user-model state. New metrics cover pre-update recall, current-state recall, update detection, write contamination, scope leakage, lifecycle rollback and validity-aware agreement. Human-outcome guardrails reject engagement duration/frequency as success objectives. PASB preprint and live dashboard report non-identical aggregates/model counts; figures are not blended. Formal database search, benchmark execution and human study remain outstanding.


- **2026-12-25 · Targeted evidence reappraisal and role-aware v0.3 revision in draft [PR #14](https://github.com/RenatBogdanov/emo-ai-research/pull/14), NDP-011.** Added NDP-S0029–S0034: Kelley & Riedl on role-dependent personalization; StateMem on evolving state; PoS on explicit task/world beliefs; Scope Before You Persist on certification-scope-matched retrieval; TMA-NM on origin-bound authority; and a living survey of belief-state research. This narrows the candidate contribution again: not a new belief ledger, state tracker, scoped retrieval or authority gate, but an evaluation of whether a persistent Windows companion can increase affective alignment while retaining epistemic independence across peer/advisor/collaborator roles and role transitions, without cross-role memory contamination. Architecture v0.3 separates semantic state, provenance/scope/authority and interaction role/presentation. Pilot v0.3 separates Phase A state mechanisms from Phase B role × personalization × challenge and role-transition replay. Formal database retrieval/screening, benchmark implementation/runs, product runtime evaluation and human study remain outstanding. PR stays draft and unmerged.


## 2026-12-25 — NDP-011 v0.4 exploratory reappraisal

- Scope: role-conditioned personalization, over-personalization, cross-domain memory leakage, role-owned memory, and socioaffective companion evidence.
- Added source records: NDP-S0035–S0038. Evidence status: official EMNLP proceedings metadata/abstract for OP-Bench; arXiv preprint and selected HTML passages for structured memory; arXiv abstract for RoMem; full HTML methods/results for the Frontiers scoping review.
- Added reproducible query blocks, database-adaptation notes, inclusion/exclusion and dedup rules, and explicit access status. No formal Scopus/WoS/IEEE/PsycINFO/PubMed query or export was executed; ACL/ACM and arXiv were viewed at individual-record level only.
- Revised confirmatory Phase B role contrast to peer ↔ advisor; collaborator is exploratory because direct source support is currently thinner.
- Limitations: seed register is not a screening log; all NDP-S0015–S0038 records are excluded from any future independent hit count. No independent second screener, formal PRISMA flow, benchmark run, prototype, or human-participant study exists.
- PR #14 remains draft/open/unmerged. No merge was performed.


## 2026-12-25 — NDP-011 v0.5 role-continuity reassessment

- Added seed/prior-art records NDP-S0039–S0043: MENTOR (Findings ACL 2026), ComPeer (UIST 2024), Liao's role-adaptive companion framework (2026), Rogge's systematic review (2023), and Ahmad et al.'s personality-adaptive CA design principles (2022).
- Material novelty correction: role switching, role isolation, role-owned memory, peer companions with memory/proactivity, and role-adaptive companion designs are all prior art. The remaining candidate boundary is one continuing user + one persistent companion + changing social function while maintaining relationship identity and epistemic independence. This is not yet an established gap.
- Revised search protocol's seed exclusion to NDP-S0015–S0043 and explicitly includes identity switching, same-user functional switching, relationship continuity, autobiographical memory and epistemic outcomes.
- Proposed comparator design distinguishes multi-identity role-chain isolation, shared user memory, and role/function-scoped episodic retrieval with shared relationship anchor.
- Formal database retrieval, exports, counts and screening remain unexecuted; no prototype, benchmark or human study is claimed.
- PR #14 remains draft/open/unmerged.


## 2026-12-25 — NDP-011 v0.6 PACA full-text correction

- Rechecked Ahmad et al. (NDP-S0043), especially DP4 and the expert-evaluation discussion. The article already proposes user-selected social roles and records expert input supporting situational role switching, including within one session.
- Removed any implication that dynamic peer/advisor role switching itself is novel. The candidate empirical issue is restricted to how such mode changes interact with durable cross-session memory retrieval and the agent's evidence-grounded epistemic stance.
- Updated source appraisal, evidence map, role-conditioned synthesis, architecture note and search strategy (added Q-R5 for personality-adaptive CA / within-session role-change literature).
- No formal database search/export or human study has been performed. PR #14 remains draft/open/unmerged.


## 2026-12-25 — NDP-011 v0.7 split-prior-art correction

- Added NDP-S0044–S0046: TrawMem (task-oriented memory item roles, not social roles), Bickmore 2005 (fixed exercise-advisor relational agent with persistent conversational memory; two-month study N=21), and Kilic et al. 2023 (digital companion role tailoring/switching/merging; requirements studies N=40 and N=82, formative prototype expert evaluation N=9).
- Corrected the remaining candidate boundary: role adaptation and relationship memory are each prior art separately. Candidate evaluation now concerns their interaction in a persistent LLM companion, including memory retrieval and evidence-sensitive stance when social function changes for the same user.
- Added Q-R6, updated the seed exclusion range to NDP-S0015–S0046, and created a 2×2 role-change × durable-memory comparator before retrieval-policy ablation.
- Formal database searches/exports and independent screening remain unexecuted. PR #14 remains draft/open/unmerged.


## 2026-12-25 — NDP-011 v0.8 LifeSide prior-art correction

- Added NDP-S0047 LifeSide, a direct 2026 benchmark for lifelong digital companions: 2,000 simulated personas, 24–36 month timelines, 111,674 tasks; covers memory tracking, user understanding, privacy and emotional companionship.
- Added dataset rights record NDP-D0009. Official source repo is linked from the paper; data/code redistribution terms were not independently confirmed and no data were downloaded.
- Removed any implication that a new general-purpose long-horizon companion benchmark is needed. Candidate extension is limited to explicit peer/advisor mode switching and evidence-sensitive agent stance in long-horizon same-user interaction, which the checked LifeSide task taxonomy does not explicitly score.
- Added Q-R7 and LifeSide comparison notes to evidence map, architecture and pilot. NDP-S0015–S0047 are prior-viewed seeds, excluded from independent formal database hit counts.
- Formal database searches, hit counts, exports and screening remain unexecuted. PR #14 remains draft/open/unmerged.


## 2026-12-25 — NDP-011 v0.9 memory-calibration and co-memory extension

- Added NDP-S0048 ForgetMeNot (2014; three sessions; recall/forget/partial/incorrect recall), NDP-S0049 Telakivi (2026; human-AI co-memory and autobiographical narrative agency), and NDP-S0050 Assis (2026; critical integrative relational-design framework, not a systematic review or validated scale).
- Added Q-R8 and Q-R9 to search protocol. Seed exclusion range now NDP-S0015–S0050.
- Added a secondary offline replay module for calibrated recall, qualification, asking, abstention, forgetting/revocation, stale user narratives and user control. The primary role-change × durable-memory 2×2 remains unchanged.
- NDP-011 exploratory source count is 36 (NDP-S0015–S0050). Formal database retrieval, exports, hit counts, dedup and independent screening remain unexecuted.
- PR #14 remains draft/open/unmerged.


## 2026-12-25 — NDP-011 v1.0 synthetic scenario-bank seed

- Added a 12-case Russian synthetic scenario bank and annotation guide under deliverables/10-windows-companion/search/.
- Primary comparison is a 2×2 fixed/change social function × no/durable cross-session memory. B0/B2 have no durable memory; B1/B3 retain memory with provenance. Matched fixed-role conditions relabel both source role and memory origin role to the target role; switched conditions preserve the source role.
- CSV schema was checked and corrected to 16 fields for all cases, unique SC001–SC012. The bank is author-written, not validated, not run, and contains no participant data.
- Next quality gate: independent expert review and double annotation of a pilot subset; assess agreement by construct before freezing v0.2.
- PR #14 remains draft/open/unmerged.


## 2026-12-25 — NDP-011 v1.1 scenario-bank CI validation

- Extended the existing dependency-free repository checker to validate the scenario-bank v0.1 CSV: exact 16-column header, exactly 12 rows, unique SC001–SC012 IDs, non-empty required labels and peer/advisor role enums.
- CI run 51799682192 completed successfully on the PR head. This is a format/governance check only; it does not validate scenario correctness, construct validity or inter-annotator reliability.
- PR #14 remains draft/open/unmerged.


## 2026-12-25 — NDP-011 v1.2 annotation rubric and coding template

- Added a separate construct-level annotation rubric and a 27-column blank coding template. It records memory policy, provenance/attribution, epistemic independence, evidence-sensitive revision, role/function fidelity, relationship continuity, affective appropriateness, memory calibration, user narrative agency, and a critical-failure flag.
- No composite score is allowed. The template contains headers only; no fabricated or illustrative scores have been added.
- Extended the existing CI checker to enforce the exact header-only schema for the annotation template. Independent double annotation and construct-level reliability remain outstanding.


## 2026-12-25 — NDP-011 v1.3 annotation-template CI result

- CI run 51799924594 completed successfully after the annotation-template header was added to the repository checker; the previous run 51799682192 validated the scenario-bank data schema.
- These workflows verify file structure only. They do not establish construct validity, scenario correctness, inter-rater reliability or model efficacy.
- PR #14 remains draft/open/unmerged.


## 2026-12-25 — NDP-011 v1.4 OpenAlex access limitation

- Attempted a public OpenAlex Works API query through the available browser interface; the endpoint response was not retrievable.
- OpenAlex is recorded as not searched; no results, counts or exports are attributed to the attempt.
- Accessible sources remain public publisher records, ACL Anthology, arXiv and linked repositories, with access depth recorded per source. No Scite dependency.
- Formal database coverage remains incomplete; PR #14 stays draft/open/unmerged.
