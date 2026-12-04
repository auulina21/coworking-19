import pytest
from app.model import Booking,Resident,SpaceManager,Accountant,CoworkingMember,ConsoleAccessControl
from test_quality import FakeStorage,interval

def test_roles_tariffs_and_identity():
    with pytest.raises(TypeError): CoworkingMember('x','y')
    r=Resident('R19','Олена');m=SpaceManager('M19','Марія');a=Accountant('A19','Олег')
    assert (r.id,r.name,r.role(),r.tariff())==('R19','Олена','Резидент','BASIC')
    assert (m.role(),m.tariff(),a.role(),a.tariff())==('Менеджер простору','STAFF','Бухгалтер','STAFF')
    assert r.change_tariff('FLEX')=='Тариф наступного місяця: FLEX. Поточний тариф: BASIC.'
    assert r.tariff()=='BASIC'
    assert m.manage_layout('')=='Відмова: план не може бути порожнім.'
    assert m.layout=='Початковий план'

def test_booking_confirmation_cancel_hours_and_invoice():
    b=Booking(FakeStorage());a=Accountant('A','Бухгалтер')
    assert a.invoice(b)=='Відмова: рахунок доступний лише після підтвердження.'
    assert b.confirm(ConsoleAccessControl())=='Відмова: підтвердження потребує DRAFT і хоча б одного інтервалу.'
    r=Resident('R19','Олена')
    assert r.book(b,'Зала A','2026-12-01T09:00','2026-12-01T11:00').startswith('Інтервал додано:')
    assert b.hours()==2.0
    assert b.confirm(ConsoleAccessControl())=='Бронювання підтверджено. Імітація: доступ для бронювання B19 надано.'
    assert a.invoice(b)=='Імітація рахунку B19: 300.00 грн (2.00 год × 150 грн).'
    assert b.cancel()=='Бронювання скасовано.'
    assert b.cancel()=='Відмова: бронювання вже скасовано.'
