# Implementation Plan: Перенесення Coworking
Branch: individual. Date: 2026-12-04. Spec: spec.md

## Summary
Зберегти поведінку Java MVC відповідно до FR-001–FR-009, використавши перевірену Python-редакцію як стартовий матеріал. Спершу специфікація і план, потім виправлення й валідація реалізації.

## Technical Context
Language: Python 3.13. Dependencies: Flask 3.1.3, pytest 8.4.2.
Storage: sqlite3, data/coworking.db, time_intervals, ORDER BY start,id.
Testing: pytest, fake-сховище, HTTP test_client, браузерні CRUD-перевірки.
Platform: Windows/Linux. Type: локальний вебзастосунок. Scope: одна локальна сесія, один Booking.
Performance: кількісний SLA відсутній в еталоні; не додається. Concurrent запити серіалізуються RLock.
Constraints: localhost:8080, незмінні HTML/CSS/JS; model/controller/view не імпортують Flask чи SQL.

## Constitution Check
I одна відповідальність — model, view, controller, infrastructure розділені.
II DI — Booking(storage), Controller(model,view), зв'язування тільки create_app.
III українські повідомлення/документація, англійські назви.
IV UML і CRC актуалізуються. V фактичні тести, логи і скриншоти.
Перевірка до і після дизайну: порушень не виявлено.

## Project Structure
- app/model.py: усі доменні класи, стани, контракти.
- app/infrastructure.py: SqliteTimeIntervalStorage і SQL.
- app/view.py: CoworkingWebView, WebResponse.
- app/controller.py: CoworkingController.
- app/app.py: Flask маршрути, JSON, корінь композиції, RLock.
- app/__main__.py: запуск без додаткових дій.
- tests/: правила, ролі, CRUD, fake, persistence, архітектура.
- templates/index.html і static/: побайтові файли Java з тими самими URL.
- legacy-java/src, pom.xml: незмінний еталон з гілки mvc.
- docs/: UML, CRC, відповідність і докази браузерних перевірок.

## Phase 0 Research
Рішення і альтернативи у research.md; невизначеностей немає.
sqlite3 обрано замість ORM для збереження простої схеми; Flask замість FastAPI для чотирьох маршрутів; Protocol і ручне DI замість контейнера.

## Phase 1 Design
data-model.md описує сутності та схему. contracts/http.md визначає зовнішню поведінку; quickstart.md — відтворювану перевірку.

## Complexity Tracking
Відхилень від конституції немає. Нових бізнес-функцій не додається.
