from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Protocol
import re
from abc import ABC, abstractmethod
from functools import wraps

def storage_result(operation):
    @wraps(operation)
    def wrapped(*args, **kwargs):
        try:
            return operation(*args, **kwargs)
        except RuntimeError:
            return OperationResult(ResultKind.ERROR, "Сховище тимчасово недоступне.")
    return wrapped

def parse_local(value: str) -> datetime:
    # Java LocalDateTime accepts ISO local time, without a timezone.
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}(?::[0-9]{2}(?:\.[0-9]{1,9})?)?", value):
        raise ValueError("Invalid local datetime")
    return datetime.fromisoformat(value)

@dataclass(frozen=True)
class TimeInterval:
    id: str
    resident: str
    space: str
    start: str
    end: str

    def __post_init__(self) -> None:
        for field in ("id", "resident", "space", "start", "end"):
            object.__setattr__(self, field, (getattr(self, field) or "").strip())


class ResultKind(str, Enum):
    SUCCESS = "success"
    INVALID = "invalid"
    FORBIDDEN = "forbidden"
    NOT_FOUND = "not_found"
    ERROR = "error"


@dataclass(frozen=True)
class OperationResult:
    kind: ResultKind
    message: str


class BookingState(str, Enum):
    DRAFT = "DRAFT"
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"


class AccessControl(Protocol):
    def grant(self, booking_id: str) -> str: ...


class TariffPlan(Protocol):
    def tariff(self) -> str: ...


class CoworkingMember(ABC):
    def __init__(self, member_id: str, name: str) -> None:
        if member_id is None or name is None: raise ValueError("id and name are required")
        self.id, self.name = member_id, name
    @abstractmethod
    def role(self) -> str: raise NotImplementedError


class Resident(CoworkingMember):
    def __init__(self, member_id: str, name: str) -> None:
        super().__init__(member_id, name); self._current_tariff = "BASIC"; self._next_tariff = "BASIC"
    def role(self) -> str: return "Резидент"
    def tariff(self) -> str: return self._current_tariff
    def book(self, booking: "Booking", value_or_space, start: str | None = None, end: str | None = None) -> str:
        value = value_or_space if isinstance(value_or_space, TimeInterval) else TimeInterval(f"{self.id}-{start}", self.name, value_or_space, start or "", end or "")
        return booking.add(value)
    def change_tariff(self, next_tariff: str) -> str:
        if next_tariff not in {"BASIC", "FLEX"}: return "Відмова: тариф має бути BASIC або FLEX."
        self._next_tariff = next_tariff; return f"Тариф наступного місяця: {next_tariff}. Поточний тариф: {self._current_tariff}."


class SpaceManager(CoworkingMember):
    def __init__(self, member_id: str, name: str) -> None: super().__init__(member_id, name); self.layout = "Початковий план"
    def role(self) -> str: return "Менеджер простору"
    def tariff(self) -> str: return "STAFF"
    def manage_layout(self, layout: str) -> str:
        if not layout or not layout.strip(): return "Відмова: план не може бути порожнім."
        self.layout = layout.strip(); return f"План розміщення: {self.layout}."


class Accountant(CoworkingMember):
    def role(self) -> str: return "Бухгалтер"
    def tariff(self) -> str: return "STAFF"
    def invoice(self, booking: "Booking") -> str:
        if booking.state is not BookingState.CONFIRMED: return "Відмова: рахунок доступний лише після підтвердження."
        return f"Імітація рахунку {booking.id}: {booking.hours() * 150:.2f} грн ({booking.hours():.2f} год × 150 грн)."


class ConsoleAccessControl:
    def grant(self, booking_id: str) -> str: return f"Імітація: доступ для бронювання {booking_id} надано."


class TimeIntervalStorage(Protocol):
    def find_all(self) -> list[TimeInterval]: ...
    def save(self, value: TimeInterval) -> None: ...
    def update(self, value: TimeInterval) -> bool: ...
    def delete(self, interval_id: str) -> bool: ...


class Booking:
    """Доменна модель; не залежить від Flask, JSON чи SQL."""

    def __init__(self, storage: TimeIntervalStorage) -> None:
        self.id = "B19"
        self.state = BookingState.DRAFT
        self.storage = storage
        self.intervals = list(storage.find_all())

    def read(self) -> list[TimeInterval]:
        self.intervals = list(self.storage.find_all())
        return list(self.intervals)

    def _validate(self, value: TimeInterval, ignore_id: str | None = None) -> str | None:
        if not value or any(not getattr(value, f) for f in ("id", "resident", "space", "start", "end")):
            return "Усі поля обов'язкові."
        if len(value.id) > 80 or len(value.resident) > 120 or len(value.space) > 120:
            return "Перевищено допустиму довжину поля."
        try:
            start, end = parse_local(value.start), parse_local(value.end)
        except ValueError:
            return "Некоректний формат дати й часу."
        if any((start.second, start.microsecond, end.second, end.microsecond)) or any('.' in text and any(x != '0' for x in text.split('.')[1]) for text in (value.start,value.end)):
            return "Час задається з точністю до хвилини."
        if start >= end:
            return "Початок має бути раніше за кінець."
        for old in self.intervals:
            if old.id == ignore_id:
                continue
            if old.id == value.id:
                return "Ідентифікатор уже існує."
            old_start, old_end = datetime.fromisoformat(old.start), datetime.fromisoformat(old.end)
            if old.space.casefold() == value.space.casefold() and start < old_end and end > old_start:
                return "Місце вже зайняте в цей час."
        return None

    def create(self, value: TimeInterval) -> OperationResult:
        if self.state is not BookingState.DRAFT:
            return OperationResult(ResultKind.FORBIDDEN, "Відмова: зміни дозволені лише в DRAFT.")
        try:
            self.read(); error = self._validate(value)
            if error: return OperationResult(ResultKind.FORBIDDEN if error in ("Ідентифікатор уже існує.", "Місце вже зайняте в цей час.") else ResultKind.INVALID, "Відмова: " + error)
            self.storage.save(value); self.read()
            return OperationResult(ResultKind.SUCCESS, f"Інтервал додано: {value.id} ({value.space}).")
        except RuntimeError:
            return OperationResult(ResultKind.ERROR, "Сховище тимчасово недоступне.")

    @storage_result
    def update(self, interval_id: str, value: TimeInterval) -> OperationResult:
        if self.state is not BookingState.DRAFT: return OperationResult(ResultKind.FORBIDDEN, "Відмова: зміни дозволені лише в DRAFT.")
        self.read()
        if not any(x.id == interval_id for x in self.intervals): return OperationResult(ResultKind.NOT_FOUND, "Відмова: інтервал не знайдено.")
        if value.id != interval_id: return OperationResult(ResultKind.INVALID, "Відмова: ідентифікатор не можна змінювати.")
        error = self._validate(value, interval_id)
        if error: return OperationResult(ResultKind.FORBIDDEN if error in ("Ідентифікатор уже існує.", "Місце вже зайняте в цей час.") else ResultKind.INVALID, "Відмова: " + error)
        if not self.storage.update(value): return OperationResult(ResultKind.NOT_FOUND, "Відмова: інтервал не знайдено.")
        self.read(); return OperationResult(ResultKind.SUCCESS, "Інтервал змінено.")

    @storage_result
    def delete(self, interval_id: str) -> OperationResult:
        if self.state is not BookingState.DRAFT: return OperationResult(ResultKind.FORBIDDEN, "Відмова: зміни дозволені лише в DRAFT.")
        self.read()
        if not any(x.id == interval_id for x in self.intervals): return OperationResult(ResultKind.NOT_FOUND, "Відмова: інтервал не знайдено.")
        if not self.storage.delete(interval_id): return OperationResult(ResultKind.NOT_FOUND, "Відмова: інтервал не знайдено.")
        self.read(); return OperationResult(ResultKind.SUCCESS, "Інтервал видалено.")

    def add(self, value: TimeInterval) -> str: return self.create(value).message
    def confirm(self, access: AccessControl) -> str:
        if self.state is not BookingState.DRAFT or not self.intervals: return "Відмова: підтвердження потребує DRAFT і хоча б одного інтервалу."
        message = access.grant(self.id)
        self.state = BookingState.CONFIRMED
        return "Бронювання підтверджено. " + message
    def cancel(self) -> str:
        if self.state is BookingState.CANCELLED: return "Відмова: бронювання вже скасовано."
        self.state = BookingState.CANCELLED; return "Бронювання скасовано."
    def hours(self) -> float:
        return sum((datetime.fromisoformat(x.end) - datetime.fromisoformat(x.start)).total_seconds() / 3600 for x in self.intervals)


