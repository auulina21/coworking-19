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
