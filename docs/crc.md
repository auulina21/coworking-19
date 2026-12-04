# CRC картки

| Клас | Обов’язки | Співвиконавці |
|---|---|---|
| TimeInterval | незмінні поля та очищення | Booking |
| Booking | перевірки, CRUD, стан, години | TimeIntervalStorage, TimeInterval, OperationResult, AccessControl |
| BookingState | DRAFT CONFIRMED CANCELLED | Booking, Accountant |
| OperationResult | kind і message | Booking, CoworkingWebView |
| ResultKind | тип результату | OperationResult, CoworkingWebView |
| CoworkingMember | ідентичність і роль | Resident, SpaceManager, Accountant |
| Resident | бронювання і зміна тарифу | Booking, TimeInterval |
| SpaceManager | план простору | CoworkingMember |
| Accountant | рахунок після підтвердження | Booking |
| TariffPlan | контракт тарифу | Resident, SpaceManager, Accountant |
| AccessControl | контракт доступу | Booking, ConsoleAccessControl |
| ConsoleAccessControl | імітація надання доступу | Booking |
| TimeIntervalStorage | контракт CRUD сховища | Booking, SqliteTimeIntervalStorage |
| SqliteTimeIntervalStorage | SQL адаптер | TimeInterval, TimeIntervalStorage |
| CoworkingController | виклик моделі і вигляду | Booking, CoworkingWebView |
| CoworkingWebView | HTTP статуси і тіло без Flask | OperationResult, ResultKind, WebResponse |
| WebResponse | status і body | CoworkingController, Flask routes |
