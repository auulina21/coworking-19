# Перевірка
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe -m app
Відкрити http://127.0.0.1:8080/; завершити сервер Ctrl+C.
