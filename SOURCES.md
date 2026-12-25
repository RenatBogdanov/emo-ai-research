# Реестр источников и прав использования

Этот реестр разделяет научные публикации, наборы данных, программные инструменты и входные архивы. Источник, процитированный в работе, не означает одобрение им нашего переанализа.

## Правила идентификаторов

- Для научных публикаций использовать устойчивые ID вида `NDP-S0001`.
- Внешние ID входной библиографии (например, `P-0001`) сохранять как `source_record_id`; не переиспользовать их как новый верифицированный Source ID.
- Для набора данных заводить отдельный ID, даже если он связан с публикацией.
- Не присваивать статус «проверено» только по наличию DOI или API-записи.
- Указывать версию/дату, источник подтверждения метаданных, тип публикации, тип первичных данных, полный текст, лицензию/условия и конкретное применение.
- Если статус peer review неизвестен — писать unknown, не угадывать.

## Реестр

| Source ID | Автор / организация, год, название | DOI / стабильная ссылка | Тип / происхождение данных | Версия, права и ограничения | Статус проверки |
|---|---|---|---|---|---|
| ARC-2026-12-25 | Пользовательский архив Downloads.rar | Внутренний архив; SHA-256: `22e9444ec2e3310dd11aca71879ed8afc2229447807f742ff66aa8117804cf28` | Входной архив проекта, не научная публикация | Состав и SHA-256 файлов — [manifest](incoming/2026-12-25/manifest.md); оригинальные бинарные материалы не перенесены в Git | Целостность архива зафиксирована; отдельные публикации не проверены автоматически |
| GOV-REF-001 | DenisSergeevitch/whales2human — публичные правила исследовательского процесса | [GitHub repository](https://github.com/DenisSergeevitch/whales2human) | Методологический образец workflow, не научный источник по цифровой личности | Использованы как вдохновение для frozen plans, source ledger, negative results и PR review; исследовательские данные не копировались | Просмотрены README, AGENTS, CONTRIBUTING, REVIEW, PR template, issue template, LOG и SOURCES на 2026-12-25 |

## Научные источники NDP-008

| NDP-S0001 | Yu et al., 2026, REMP: A Structured Event-Probing Benchmark for Long-Horizon Role-Playing Dialogue | [DOI](https://doi.org/10.18653/2026.findings-emnlp.602) · [ACL Anthology](https://aclanthology.org/2026.findings-emnlp.602/) | Findings of EMNLP 2026; benchmark; generated fictional role-play trajectories | Полный текст и приложения просмотрены; код и prompts MIT, данные research-only non-commercial; см. NDP-D0001 | Метаданные, дизайн, размеры корпуса, judge validation и ограничения сверены по paper/PDF 2026-12-25 |
| NDP-S0002 | Luz de Araujo et al., 2026, Persistent Personas? Role-Playing, Instruction Following, and Safety in Extended Interactions | [DOI](https://doi.org/10.18653/v1/2026.eacl-long.246) · [ACL Anthology](https://aclanthology.org/2026.eacl-long.246/) | EACL 2026 proceedings; long-round persona evaluation; synthetic/controlled dialogue | Код: [peluz/persistent-personas](https://github.com/peluz/persistent-personas); использует внешние BFI/character labels; отдельные права данных требуют проверки | Метаданные и abstract сверены по ACL Anthology 2026-12-25 |
| NDP-S0003 | Zhou et al., 2025, CharacterBench: Benchmarking Character Customization of Large Language Models | [DOI](https://doi.org/10.1609/AAAI.V39I24.34806) · [ML Anthology](https://mlanthology.org/aaai/2025/zhou2025aaai-characterbench/) | AAAI 2025; human-annotated character-response samples | [Code](https://github.com/thu-coai/CharacterBench); права данных требуют отдельной проверки; dataset ID NDP-D0003 | Публикация, масштаб и измерения сверены по proceedings/ML Anthology 2026-12-25 |
| NDP-S0004 | Wu et al., 2025, LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory | [ICLR Proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html) · [Code/data](https://github.com/xiaowu0162/LongMemEval) | ICLR 2025; long-term user-assistant history and 500 questions | Репозиторий заявляет MIT для software; dataset distribution/license следует проверять отдельно; NDP-D0004 | Публикация и README сверены 2026-12-25 |
| NDP-S0005 | Wu et al., 2026, LongMemEval-V2: Evaluating Long-Term Agent Memory Toward Experienced Colleagues | [arXiv](https://arxiv.org/abs/2605.12493) · [Official repo](https://github.com/xiaowu0162/LongMemEval-V2) | arXiv 2026; web/enterprise agent trajectories; preprint status at audit, proceedings acceptance not verified | Data and code are in a public repo; specific dataset rights/terms not separately checked; NDP-D0005 | Abstract, scope and repository README inspected 2026-12-25 |
| NDP-S0006 | Chen et al., 2025, MOOM: Maintenance, Organization and Optimization of Memory in Ultra-Long Role-Playing Dialogues | [arXiv](https://arxiv.org/abs/2509.11860) | arXiv 2025; Chinese role-play dialogues, annotated memory and MCQ probes | Preprint; data repository/access and redistribution rights not independently verified; NDP-D0006 | Full abstract and relevant method/results passages inspected 2026-12-25 |
| NDP-S0007 | Maharana et al., 2024, Evaluating Very Long-Term Conversational Memory of LLM Agents | [DOI](https://doi.org/10.18653/v1/2024.acl-long.747) · [ACL Anthology](https://aclanthology.org/2024.acl-long.747/) | ACL 2024; machine-human generated/edited multi-session dialogue benchmark | Dataset has a separate ID NDP-D0007; release terms must be checked before reuse | Metadata, abstract, dataset scale and pipeline checked against ACL Anthology 2026-12-25 |
| NDP-S0008 | Chen et al., 2025, Post Persona Alignment for Multi-Session Dialogue Generation | [DOI](https://doi.org/10.18653/v1/2025.findings-emnlp.1098) · [ACL Anthology](https://aclanthology.org/2025.findings-emnlp.1098/) | Findings of EMNLP 2025; method evaluated on generated multi-session dialogues | Code/data license not independently checked | Bibliographic metadata and abstract verified 2026-12-25 |
| NDP-S0009 | Abdulhai et al., 2025, Consistently Simulating Human Personas with Multi-Turn Reinforcement Learning | [NeurIPS proceedings](https://proceedings.neurips.cc/paper_files/paper/2025/hash/4c91443877f8388d8190c938ac5a4d4d-Abstract-Conference.html) · [DOI](https://doi.org/10.52202/085713-1766) | NeurIPS 2025; LLM-generated user/persona simulations; automatic metrics validated against human annotations | Primarily measures simulated user persona consistency, not companion identity | Proceedings metadata and abstract checked 2026-12-25 |
| NDP-S0010 | Sumida et al., 2026, Memory-Driven Self-Disclosure and Relational Turning Points: A Longitudinal Multimodal Study of Human-AI Interaction | [DOI](https://doi.org/10.1145/3776574.3831135) · [ICMI analysis code](https://github.com/ryuichi-sumida/relational-turning-points) | ICMI 2026; 24 participants × 10 sessions with one memory-augmented voice agent | Underlying recordings/transcripts/participant ratings are not public; derived de-identified data may be available on reasonable request; NDP-D0002 | DOI and author analysis repository inspected 2026-12-25 |
| NDP-S0011 | Yu et al., 2026, PTCBENCH: Benchmarking Contextual Stability of Personality Traits in LLM Systems | [arXiv](https://arxiv.org/abs/2602.00016) | arXiv 2026; synthetic situational prompts and questionnaire-derived trait scores | Preprint at audit; no human participant data; full generalizability limited by authors | Abstract and limitations inspected 2026-12-25 |
| NDP-S0012 | Chang & Chen, 2026, When Users Don’t Ask: Benchmarking Context-Driven Memory Retrieval in Conversational Agents | [DOI](https://doi.org/10.18653/2026.findings-emnlp.1289) · [ACL Anthology](https://aclanthology.org/2026.findings-emnlp.1289/) | Findings of EMNLP 2026; LoCoMo-derived contextual memory benchmark with dialog/implicit/counterfactual/composed query styles | Auxiliary supportive_memory annotations released; separate rights and dataset record NDP-D0008 | Published metadata/abstract checked 2026-12-25 |
| NDP-S0013 | Schewior et al., 2026, AgenticLOCI: A Multi-Agent Memory Framework for Conversational AI with Longitudinal Personalization | [DOI](https://doi.org/10.18653/2026.realm-1.42) · [ACL Anthology](https://aclanthology.org/2026.realm-1.42/) | REALM 2026 workshop proceedings; retrieval + versioned preference state; synthetic mobility personalization benchmark | Workshop paper; external validity and data/code availability need separate checks | Metadata and abstract inspected 2026-12-25 |
| NDP-S0014 | Li et al., 2026, LoCoMo-Plus: Beyond-Factual Cognitive Memory Evaluation Framework for LLM Agents | [arXiv](https://arxiv.org/abs/2602.10715) · [code](https://github.com/xjtuleeyf/Locomo-Plus) | arXiv 2026; long-conversation benchmark for latent constraints and goals | Preprint at audit; data licensing and peer-review status not verified | Abstract and paper introduction inspected 2026-12-25 |

## Реестры наборов данных и права

| Dataset ID | Связанный источник | Набор / тип данных | Доступ, условия и статус проекта |
|---|---|---|---|
| NDP-D0001 | NDP-S0001 | REMP: 80 multi-session fictional role-play trajectories and probe annotations | Public repo; paper states code/prompts MIT but benchmark data research-only non-commercial. No data copied into emo-ai-research. |
| NDP-D0002 | NDP-S0010 | ICMI 2026 longitudinal human–AI study recordings, transcripts and participant ratings | Not public due to human-subject ethics restrictions; derived de-identified data may be available on reasonable request. No participant data acquired. |
| NDP-D0003 | NDP-S0003 | CharacterBench human-annotated character-response samples | Repository public; dataset rights/license not independently confirmed. Not downloaded. |
| NDP-D0004 | NDP-S0004 | LongMemEval chat histories and 500 question set | Public project/Hugging Face release; dataset-specific terms not yet checked. Not downloaded. |
| NDP-D0005 | NDP-S0005 | LongMemEval-V2 web/enterprise trajectories and 451 questions | Public official repo; separate terms for any benchmark data not yet checked. Not downloaded. |
| NDP-D0006 | NDP-S0006 | ZH-4O Chinese role-play dialogues, memory annotations and probes | Described in preprint; exact public data endpoint and license not yet independently verified. Not downloaded. |
| NDP-D0007 | NDP-S0007 | LoCoMo very-long-term multimodal dialogue benchmark | Paper describes a released dataset; release-specific terms not yet checked in this audit. Not downloaded. |
| NDP-D0008 | NDP-S0012 | LOCOMO-CONV supportive-memory annotations derived from LoCoMo | Paper states annotations are released; separate data license/redistribution conditions not yet checked. Not downloaded. |


## Журнал использования по PR

Каждый содержательный PR добавляет строку. Если научные публикации/данные не использовались, так и указывать; не создавать фиктивные Source IDs.

| Дата | Ответственный / PR | Работа | Использованные источники и характер использования |
|---|---|---|---|
| 2026-12-25 | @RenatBogdanov · [#1](https://github.com/RenatBogdanov/emo-ai-research/pull/1) | Аудит входного архива | ARC-2026-12-25; аналитические материалы пользователя. Не заявлено, что все индивидуальные публикации были прочитаны или независимо верифицированы |
| 2026-12-25 | @RenatBogdanov · [#2](https://github.com/RenatBogdanov/emo-ai-research/pull/2) | Перенос редакторского процесса | GOV-REF-001 использован только как образец планов, журналов, реестра источников и ревью; научные данные из whales2human не использовались |
| 2026-12-25 | @RenatBogdanov · [#4](https://github.com/RenatBogdanov/emo-ai-research/pull/4) | NDP-008: аудит внешней валидности длинных persona/memory benchmark-ов | NDP-S0001–NDP-S0014 и NDP-D0001–NDP-D0008; метаданные сверялись с proceedings/arXiv, ключевые страницы и релевантные passages просмотрены; полный текст REMP проверен, по остальным статус чтения отмечен в таблице; наборы не скачивались и participant-level data не получались |

## Минимальная запись для новой публикации

Авторы; год online-first и год выпуска; полное название; журнал/издатель; тип публикации; DOI и стабильный URL; статус peer review + источник проверки; дата проверки; тип первичных данных (люди/ИИ/симуляция/робот/теория); выборка/система; ссылка на полный текст или его статус; источник данных/кода; лицензия и условия; точное применение в PR; ограничения и связанные версии.
