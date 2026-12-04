# Tasks: Coworking migration
## Phase 1 Setup
- [x] T001 Зберегти src і pom.xml у legacy-java без зміни байтів [FR-009].
- [x] T002 Зафіксувати залежності і службові виключення в requirements.txt, .gitignore [FR-007].
## Phase 2 Foundational
- [x] T003 Перенести всі доменні класи і контракти в app/model.py [FR-001, FR-002].
- [x] T004 Реалізувати SqliteTimeIntervalStorage у app/infrastructure.py з еталонною схемою та порядком [FR-004].
## Phase 3 User Story 1
- [x] T005 [US1] Виконати контрактні та негативні тести tests/test_quality.py [FR-003, FR-007].
- [x] T006 [US1] Реалізувати controller/view/app.py з єдиним коренем композиції [FR-003, FR-005].
- [x] T007 [US1] Зберегти templates/index.html і static/ без зміни байтів; перевірити браузерний CRUD і зберегти docs/screenshots/ [FR-006].
## Phase 4 User Story 2
- [x] T008 [US2] Перевірити ролі, стани, відмови, fake-сховище і restart у tests/ [FR-001, FR-002, FR-004, FR-007].
- [x] T009 [US2] Зберегти фактичні install/test/run логи у docs/evidence/ [FR-007, FR-009].
## Phase 5 Polish
- [x] T010 Оновити docs/class.mmd, sequence.mmd, state.mmd, component.puml, crc.md, behavior.md [FR-008].
- [x] T011 Оновити README.md і перевірити кожен рядок відповідності [FR-008].
- [x] T012 Опублікувати гілку individual та звіт зі знімками, посиланнями й логами [FR-009].

Dependencies: T001/T002 → T003/T004 → US1 → US2 → Polish.
Parallel: T003 та T004 у різних файлах; тести і джерела діаграм можна готувати окремо.
MVP: US1 CRUD із валідацією; остаточна здача потребує всіх фаз.

## Phase 6: Convergence
- [x] T013 Доповнити поля класів у docs/class.mmd і class.puml та повторно згенерувати class.png відповідно до FR-008 (partial).
