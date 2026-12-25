# Карточка извлечения: 27 полей

| № | Поле | Тип | Описание |
|---|---|---|---|
| 1 | id | string | Уникальный идентификатор записи: `NDP-0001` |
| 2 | title | string | Название работы |
| 3 | authors | string[] | Авторы |
| 4 | year | int | Год публикации |
| 5 | venue | string | Журнал / конференция / издательство |
| 6 | venue_type | enum | journal / conference / chapter / preprint / report |
| 7 | doi_or_url | string | DOI или канонический URL |
| 8 | database | enum[] | Где найдено: OpenAlex, Crossref, Scopus, WoS, PubMed, PsycINFO, ACM DL, IEEE, arXiv, eLibrary, other |
| 9 | language | enum | en / ru / other |
| 10 | evidence_type | enum | empirical / meta-analysis / review / theoretical / design-study / survey |
| 11 | method | string | Метод: эксперимент, опрос, лонгитюд, этнография, моделирование, дизайн-исследование и т.д. |
| 12 | sample_or_corpus | string | Описание выборки или корпуса/системы |
| 13 | n | int | Объём выборки (если применимо) |
| 14 | population | string | Кто участники (студенты, пользователи, клиническая группа и т.д.) |
| 15 | agent_type | enum | chatbot / ECA / robot / LLM-character / voice-assistant / non-agent |
| 16 | modality | enum | text / voice / avatar / robot / multimodal |
| 17 | interaction_duration | enum | single-session / short-term / longitudinal |
| 18 | constructs_measured | string[] | Измеряемые конструкты |
| 19 | personality_frameworks | string[] | Личностные фреймворки: Big Five, HEXACO, attachment, curiosity и др. |
| 20 | perception_outcomes | string[] | Исходы восприятия: naturalness, authenticity, personality, engagement, trust, anthropomorphism, uncanny, irritation |
| 21 | key_findings | string | Ключевые выводы; формулировки, близкие к тексту |
| 22 | quantitative_results | string | Величины эффекта и статистики (d, r, OR, CI) — если есть |
| 23 | limitations | string | Ограничения, заявленные авторами и выявленные при извлечении |
| 24 | topic_cluster | enum[] | Кластеры A–N (может быть несколько) |
| 25 | relevance_rating | 0–3 | Релевантность для проекта |
| 26 | evidence_strength | 0–3 | Сила доказательств |
| 27 | notes | string | Заметки, ключевые цитаты, связи с другими записями |

## Шкалы оценки

- **relevance_rating:** 0 — периферийная; 1 — вспомогательная; 2 — значимая; 3 — центральная для проекта.
- **evidence_strength:** 0 — мнение/анекдотическое; 1 — одиночное корреляционное/пилотное; 2 — систематическое эмпирическое; 3 — метаанализ или серия репликаций.

## Форматы

- JSONL: `../templates/extraction-card.template.json` (по одному объекту на строку).
- CSV: заголовок `../templates/bibliography-template.csv`.
