from dataclasses import asdict, replace
from app.app import create_app
from app.model import Booking, ResultKind
from app.infrastructure import SqliteTimeIntervalStorage
from test_quality import interval, FakeStorage

def test_nanosecond_validation_message():
    model=Booking(FakeStorage())
    assert model.create(replace(interval(),start='2026-12-01T09:00:00.000000001')).message=='Відмова: Час задається з точністю до хвилини.'

def test_get_service_failure_is_json_500(tmp_path,monkeypatch):
    c=create_app(tmp_path/'db').test_client()
    def fail(self): raise RuntimeError('database internals')
    monkeypatch.setattr(SqliteTimeIntervalStorage,'find_all',fail)
    result=c.get('/api/coworking')
    assert result.status_code==500
    assert result.json=={'message':'Помилка обробки запиту. Спробуйте ще раз.'}

def test_put_invalid_and_conflict(tmp_path):
    c=create_app(tmp_path/'db').test_client()
    data=asdict(interval())
    assert c.post('/api/coworking',json=data).status_code==201
    assert c.put('/api/coworking/T19',json={**data,'end':data['start']}).status_code==400
    assert c.post('/api/coworking',json={**data,'id':'T20','space':'Зала B'}).status_code==201
    assert c.put('/api/coworking/T20',json={**data,'id':'T20'}).status_code==409
    assert len(c.get('/api/coworking').json['items'])==2
