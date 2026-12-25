# Настройки GitHub для защиты исследовательского процесса

**Проверено:** 2026-12-25  
**Репозиторий:** RenatBogdanov/emo-ai-research  
**Основная ветка:** main

## Текущее состояние

GitHub API возвращает для ветки main `protected: false`. Проверка endpoint branch protection не доступна используемой интеграции (403 Resource not accessible by integration), а среди доступных действий нет операции создания ruleset/branch protection. Поэтому в этой версии серверная защита **не включена**. Наличие AGENTS.md, REVIEW.md и PR template — это репозиторные правила, а не техническая блокировка прямого push.

## Рекомендуемый branch ruleset для main

В GitHub Settings → Rules → Rulesets создать ruleset, нацеленный на ветку `main`, со следующими условиями:

1. Require a pull request before merging — все изменения идут через PR.
2. Require status checks to pass — после успешного запуска выбрать check `validate-research-templates` из workflow Repository checks.
3. Require conversation resolution before merging.
4. Block force pushes.
5. Block branch deletion.
6. Разрешить squash merge; по возможности отключить merge commits, чтобы история оставалась линейной и каждый PR образовывал один понятный пакет.
7. Не включать обязательное одобрение в один голос как единственный критерий merge: владелец поручил стюарду самостоятельно авторить, проверять и сливать PR, а GitHub не считает review автора самим собой независимым approval. Научная проверка остаётся обязательной по REVIEW.md. Для высокорисковых исследований с участниками, клиническими исходами или чувствительными данными независимый человеческий/этический review требуется отдельно и не заменяется стюардом.

## Что уже реализовано в репозитории

- Workflow `.github/workflows/repository-checks.yml` запускается на pull_request и push в main.
- Job `validate-research-templates` запускает только локальную проверку стандартной библиотекой Python; permissions — contents: read.
- PR template требует план, источники, ограничения, отрицательные результаты и обновление трёх журналов.
- REVIEW.md требует сверять точный head SHA, проверять diff и независимо воспроизводить ключевое утверждение там, где это возможно.
- AGENTS.md запрещает молча повышать статус утверждения, пропускать review или переписывать историю.

## Порядок включения

После того как workflow завершит первый успешный PR run, владелец может включить ruleset из раздела выше и сделать `validate-research-templates` обязательным статусом. Если GitHub переименует check или workflow, настройку нужно обновить по реальному имени check в интерфейсе.

Серверные настройки следует периодически перепроверять: документ не является доказательством, что правила GitHub остаются включёнными.
