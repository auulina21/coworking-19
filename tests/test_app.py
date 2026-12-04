from app.app import create_app
from pathlib import Path

from app.model import Accountant, Booking, BookingState, ConsoleAccessControl, Resident, ResultKind, SpaceManager, TimeInterval


def value(i="T19", resident="Олена", space="Переговорна A", start="2026-12-01T09:00", end="2026-12-01T11:00"):
    return TimeInterval(i, resident, space, start, end)


def test_validation_and_crud(tmp_path: Path):
    client = create_app(tmp_path / "test.db").test_client()
    bad = client.post("/api/coworking", json={"id": "", "resident": "", "space": "", "start": "", "end": ""})
    assert bad.status_code == 400 and "обов'язкові" in bad.json["message"]
    ok = client.post("/api/coworking", json={"id": "T19", "resident": "Олена", "space": "Переговорна A", "start": "2026-12-01T09:00", "end": "2026-12-01T11:00"})
    assert ok.status_code == 201
    conflict = client.post("/api/coworking", json={"id": "T20", "resident": "Іван", "space": "переговорна a", "start": "2026-12-01T10:00", "end": "2026-12-01T12:00"})
    assert conflict.status_code == 409
    change = client.put("/api/coworking/T19", json={"id": "T19", "resident": "Олена", "space": "Кімната B", "start": "2026-12-01T09:00", "end": "2026-12-01T11:00"})
    assert change.status_code == 200
    assert client.get("/api/coworking").json["items"][0]["space"] == "Кімната B"
    assert client.get("/style.css").status_code == 200
    assert client.delete("/api/coworking/T19").status_code == 200
    assert client.delete("/api/coworking/missing").status_code == 404


def test_model_works_with_fake_storage():
    class FakeStorage:
        def __init__(self): self.items = []
        def find_all(self): return list(self.items)
        def save(self, item): self.items.append(item)
        def update(self, item):
            for i, old in enumerate(self.items):
                if old.id == item.id: self.items[i] = item; return True
            return False
        def delete(self, item_id):
            old = len(self.items); self.items[:] = [x for x in self.items if x.id != item_id]; return len(self.items) != old
    model = Booking(FakeStorage())
    assert model.create(value()).kind is ResultKind.SUCCESS
    assert model.update("T19", value(resident="Марія")).kind is ResultKind.SUCCESS
    assert model.delete("T19").kind is ResultKind.SUCCESS


def test_domain_roles_and_booking_state():
    class FakeStorage:
        def __init__(self): self.items = []
        def find_all(self): return list(self.items)
        def save(self, item): self.items.append(item)
        def update(self, item): return False
        def delete(self, item_id): return False
    model = Booking(FakeStorage())
    resident = Resident("R19", "Олена")
    assert resident.change_tariff("PLUS").startswith("Відмова")
    assert resident.book(model, value()).startswith("Інтервал додано")
    assert model.confirm(ConsoleAccessControl()).startswith("Бронювання підтверджено")
    assert model.state is BookingState.CONFIRMED
    assert Accountant("A19", "Олег").invoice(model).startswith("Імітація рахунку")
    assert SpaceManager("M19", "Марія").manage_layout("  Зала 2 ") == "План розміщення: Зала 2."
