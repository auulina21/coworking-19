# Feature Specification: Перенесення Coworking на Python

**Feature Branch**: individual
**Created**: 2026-12-04
**Status**: Specified
**Input**: Перенести Coworking, систему бронювання коворкінгу варіанта 19, з Java MVC на Python, зберегти поведінку і перевірити її тестами.

## Вихідні дані
Остання завершена задача 004-mvc-web, гілка mvc, коміт 2629117.
Джерела: specs/002-console-prototype/spec.md, specs/003-sqlite-di/spec.md,
specs/004-mvc-web/spec.md, specs/004-mvc-web/contracts/api.md та legacy-java/src/main/java/ua/coworking/.
Деталі беруться з Java-коду; нових правил, бізнес-класів і маршрутів не додається.
Python і відповідники бібліотек зафіксовані в constitution.md; це технологічна зміна за вимогою методички.

## User Scenarios & Testing
### User Story 1 — керування інтервалами (Priority: P1)
Резидент додає, читає, виправляє і видаляє інтервали через ту саму вебсторінку.
**Why this priority**: це основна функція застосунку.
**Independent Test**: повний CRUD із тимчасовим сховищем та браузерна перевірка сторінки.
**Acceptance Scenarios**:
1. Given порожній список, When додати коректний інтервал, Then запис і повідомлення успіху показані, POST 201.
2. Given інтервал, When змінити резидента, Then PUT 200, нове ім'я в таблиці.
3. Given інтервал, When видалити його, Then DELETE 200 і запис відсутній.
4. Given інтервал, When надіслати дубль чи перетин, Then 409, список незмінний.

### User Story 2 — збереження правил і даних (Priority: P2)
Інтервали зберігаються між запусками; модель можна перевірити без бази.
**Why this priority**: перенесення не повинно втрачати поведінку або дані.
**Independent Test**: повторне створення застосунку з тією самою БД і FakeStorage-тести.
**Acceptance Scenarios**:
1. Given збережений інтервал, When перезапустити сервер, Then запис доступний без повторного введення.
2. Given невалідні поля, When модель відмовляє, Then дані й стан не змінюються.

### Edge Cases
Порожні поля; довгі id/resident/space; неправильна дата; секунди; часовий пояс;
start>=end; дубль; перетин; суміжні інтервали; інше місце; відсутній id;
зміна id; locked-стан; malformed/null/array JSON; помилка сховища.

## Requirements
### Functional Requirements
- **FR-001**: MUST зберегти всі класи і повідомлення домену з legacy-java/model, включно з ролями, тарифом, рахунком, станами та доступом.
- **FR-002**: MUST зберегти поля, правила і незмінність даних при відмові Booking; відповідність перевіряється кожним негативним тестом.
- **FR-003**: MUST зберегти GET 200 {items:[]}, POST 201, PUT/DELETE 200; 400/404/409/500 і тексти з Java view/adapter.
- **FR-004**: MUST зберегти time_intervals, стовпці id,resident,space,start,end і порядок start,id, persistence та конструкторне DI через контракт.
- **FR-005**: MUST зберегти MVC: домен, контролер і вигляд без вебфреймворку; SQL тільки в адаптері; єдиний корінь композиції.
- **FR-006**: MUST зберегти HTML/CSS/JS побайтово, порт 8080, підтримати браузерні CRUD-дії й відмову.
- **FR-007**: MUST мати автоматизовані тести всіх правил, успіху і відмови кожного маршруту, FakeStorage і перезапуску, однією командою.
- **FR-008**: MUST актуалізувати UML, CRC, README і таблицю відповідності для кожного класу, правила і маршруту.
- **FR-009**: MUST зберегти legacy-java без зміни байтів та історію від mvc; публікація individual, логи і скриншоти підтверджують результат.

### Key Entities
Booking — ціле, TimeInterval — незмінна частина; TimeIntervalStorage — контракт сервісу.
Ролі Resident, SpaceManager, Accountant і їхні обов'язки визначені у попередніх специфікаціях.

## Success Criteria
### Measurable Outcomes
- **SC-001**: Усі перелічені сценарії зберігають повідомлення, статуси й дані еталонної версії.
- **SC-002**: Кожний рядок таблиці відповідності має тест або реальний знімок перевірки.
- **SC-003**: Встановлення, тести і запуск відтворюються командами README; усі тести проходять.

## Assumptions
Локальна навчальна система без авторизації та реальних платежів, один Booking на процес.
Поведінка поза доменом звичайних рядкових JSON-полів не розширюється навмисно.
Мова Python вже обрана у попередній редакції і зберігається за запитом довести її до завершення.

## Таблиця відповідності
Таблиця і її докази наведені нижче та у docs/behavior.md.

## Clarifications
### Session 2026-12-04
Критичних неоднозначностей не виявлено. Порядок рядків start,id і таблиця time_intervals встановлені за SqliteTimeIntervalStorage.java; POST 201 і GET items — за CoworkingWebView.java. Статичні файли зберігаються без зміни; поточна мова і рівень задані попереднім контекстом. Обсяг, модель, UX, межі локальної системи, відмови, дані та критерії завершення визначені. Додаткові питання не потрібні.


# Відповідність поведінки

| Java | Python | Перевірка |
|---|---|---|
| TimeInterval: незмінні поля та очищення | app/model.py | test_rule_rejection_preserves_data, test_update_rejection_and_state_lock |
| Booking: перевірки, CRUD, стан, години | app/model.py | test_rule_rejection_preserves_data, test_update_rejection_and_state_lock |
| BookingState: DRAFT CONFIRMED CANCELLED | app/model.py | test_rule_rejection_preserves_data, test_update_rejection_and_state_lock |
| OperationResult: kind і message | app/model.py | test_rule_rejection_preserves_data, test_update_rejection_and_state_lock |
| ResultKind: тип результату | app/model.py | test_rule_rejection_preserves_data, test_update_rejection_and_state_lock |
| CoworkingMember: ідентичність і роль | app/model.py | test_domain_roles_and_booking_state |
| Resident: бронювання і зміна тарифу | app/model.py | test_domain_roles_and_booking_state |
| SpaceManager: план простору | app/model.py | test_domain_roles_and_booking_state |
| Accountant: рахунок після підтвердження | app/model.py | test_domain_roles_and_booking_state |
| TariffPlan: контракт тарифу | app/model.py | test_domain_roles_and_booking_state |
| AccessControl: контракт доступу | app/model.py | test_rule_rejection_preserves_data, test_update_rejection_and_state_lock |
| ConsoleAccessControl: імітація надання доступу | app/model.py | test_rule_rejection_preserves_data, test_update_rejection_and_state_lock |
| TimeIntervalStorage: контракт CRUD сховища | app/model.py | test_rule_rejection_preserves_data, test_update_rejection_and_state_lock |
| SqliteTimeIntervalStorage: SQL адаптер | app/infrastructure.py | test_routes_and_restart |
| CoworkingController: виклик моделі і вигляду | app/controller.py | test_routes_and_restart |
| CoworkingWebView: HTTP статуси і тіло без Flask | app/view.py | test_routes_and_restart |
| WebResponse: status і body | app/view.py | test_routes_and_restart |

Правила: tests/test_quality.py параметризує обов’язкові поля, довжини, формат, хвилини, start<end. Дубль і перетин — test_overlap_duplicate_adjacent_and_other_space. Відмова зберігає дані. SQL схема і порядок — test_storage_schema_and_order. Усі CRUD та restart — test_routes_and_restart. Помилки сервісу — tests/test_failures.py.

## Правила і маршрути

| Поведінка | Реалізація | Доказ |
|---|---|---|
| FR-002 обов’язкові поля | Booking._validate | test_rule_rejection_preserves_data |
| FR-002 довжини 80/120 | Booking._validate | test_rule_rejection_preserves_data |
| FR-002 формат і точність часу | parse_local, Booking._validate | test_rule_rejection_preserves_data; test_nanosecond_validation_message |
| FR-002 start<end | Booking._validate | test_rule_rejection_preserves_data |
| FR-002 дубль, перетин, суміжність | Booking._validate | test_overlap_duplicate_adjacent_and_other_space |
| FR-002 незмінний id і DRAFT | Booking.update/create/delete | test_update_rejection_and_state_lock |
| FR-001 ролі, тариф, рахунок | Resident, SpaceManager, Accountant | test_roles_tariffs_and_identity; test_booking_confirmation_cancel_hours_and_invoice |
| FR-003 GET items 200 і failure 500 | controller/view/app | test_routes_and_restart; test_get_service_failure_is_json_500 |
| FR-003 POST 201 і 400/409 | controller/view/app | test_validation_and_crud; test_invalid_json_is_json_400 |
| FR-003 PUT 200 і 400/404/409 | controller/view/app | test_put_invalid_and_conflict; test_routes_and_restart |
| FR-003 DELETE 200 і 404 | controller/view/app | test_routes_and_restart |
| FR-004 persistence і порядок | SqliteTimeIntervalStorage | test_routes_and_restart; test_storage_schema_and_order; screenshots/06-restarted.png |
| FR-005 незалежність від Flask/sqlite3 | model/controller/view | test_architecture_and_legacy_assets; test_model_works_with_fake_storage |
| FR-006 незмінність вебсторінки | templates, static | test_architecture_and_legacy_assets; screenshots/01–06 |
| FR-009 незмінний Java-еталон | legacy-java | docs/evidence/legacy-hashes.json |
