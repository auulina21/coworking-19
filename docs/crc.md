# CRC картки

| Клас | Обов’язки | Співвиконавці |
|---|---|---|
| TimeInterval | незмінні поля та очищення | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| Booking | перевірки, CRUD, стан, години | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| BookingState | DRAFT CONFIRMED CANCELLED | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| OperationResult | kind і message | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| ResultKind | тип результату | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| CoworkingMember | ідентичність і роль | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| Resident | бронювання і зміна тарифу | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| SpaceManager | план простору | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| Accountant | рахунок після підтвердження | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| TariffPlan | контракт тарифу | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| AccessControl | контракт доступу | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| ConsoleAccessControl | імітація надання доступу | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| TimeIntervalStorage | контракт CRUD сховища | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| SqliteTimeIntervalStorage | SQL адаптер | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| CoworkingController | виклик моделі і вигляду | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| CoworkingWebView | HTTP статуси і тіло без Flask | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
| WebResponse | status і body | відповідні класи в app/model.py, controller.py, view.py, infrastructure.py |
