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
