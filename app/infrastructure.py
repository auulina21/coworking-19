import sqlite3
from pathlib import Path
from .model import TimeInterval
from functools import wraps
from contextlib import contextmanager

def storage_error(operation):
    @wraps(operation)
    def wrapped(*args, **kwargs):
        try:
            return operation(*args, **kwargs)
        except sqlite3.Error as error:
            raise RuntimeError("Storage operation failed") from error
    return wrapped

class SqliteTimeIntervalStorage:
    def __init__(self, database: Path) -> None:
        self.database = database
        self.database.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as db:
            db.execute("""CREATE TABLE IF NOT EXISTS time_intervals(
                id TEXT PRIMARY KEY, resident TEXT NOT NULL, space TEXT NOT NULL,
                start TEXT NOT NULL, end TEXT NOT NULL)""")

    @contextmanager
    def _connect(self):
        db = sqlite3.connect(self.database)
        db.row_factory = sqlite3.Row
        try:
            with db:
                yield db
        finally:
            db.close()

    @storage_error
    def find_all(self) -> list[TimeInterval]:
        with self._connect() as db:
            return [TimeInterval(**dict(row)) for row in db.execute(
                "SELECT id,resident,space,start,end FROM time_intervals ORDER BY start,id")]

    @storage_error
    def save(self, value: TimeInterval) -> None:
        with self._connect() as db:
            db.execute("INSERT INTO time_intervals(id,resident,space,start,end) VALUES(?,?,?,?,?)",
                       (value.id, value.resident, value.space, value.start, value.end))

    @storage_error
    def update(self, value: TimeInterval) -> bool:
        with self._connect() as db:
            cur = db.execute("UPDATE time_intervals SET resident=?,space=?,start=?,end=? WHERE id=?",
                             (value.resident, value.space, value.start, value.end, value.id))
            return cur.rowcount == 1

    @storage_error
    def delete(self, interval_id: str) -> bool:
        with self._connect() as db:
            cur = db.execute("DELETE FROM time_intervals WHERE id=?", (interval_id,))
            return cur.rowcount == 1


