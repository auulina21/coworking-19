# Coworking Python — ІНДЗ ООП варіант 19
Соловйов Ілля Сергійович, КІ-26. Перенесення Java MVC (задача 004) на Python, задача 005.

## Запуск
```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe -m app
```
Сторінка http://127.0.0.1:8080/. SQLite: data/coworking.db; завершення Ctrl+C.
GET /api/coworking → 200 items; POST → 201; PUT/DELETE /api/coworking/{id} → 200.
400 дані/JSON, 404 id, 409 конфлікт, 500 сервісна помилка.

## Архітектура
app/model.py — модель та Protocol; infrastructure.py — SQLite;
controller.py — контролер; view.py — вигляд і WebResponse;
app.py — Flask вебадаптер і корінь композиції. Статичні файли збережено побайтово.
Правила: поля обов'язкові, id ≤80, resident/space ≤120; локальний ISO-час до хвилини;
start < end; id унікальний і незмінний; перетини одного місця заборонені;
суміжні інтервали дозволені; зміни лише DRAFT.

## Перевірка і результати
docs/evidence/tests.log — фактичний pytest; docs/behavior.md — відповідність і тести.
docs/evidence/legacy-hashes.json підтверджує незмінність 27 файлів Java-еталона.
docs/screenshots містить справжні браузерні CRUD-знімки і restart.
Цикл Spec Kit виконується навичками агента Codex у поточній сесії; його етапи відображені в комітах.
Гілка individual походить від mvc. Репозиторій: https://github.com/auulina21/coworking-19/tree/individual
Допомогу Codex у коді, тестах, документації та звіті зазначено відкрито.
