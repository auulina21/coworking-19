from dataclasses import asdict, replace
from pathlib import Path
import ast
import pytest
from app.model import Booking, TimeInterval, ResultKind, BookingState, ConsoleAccessControl
from app.app import create_app
from app.infrastructure import SqliteTimeIntervalStorage

def interval(): return TimeInterval('T19','Олена','Зала A','2026-12-01T09:00','2026-12-01T11:00')

class FakeStorage:
    def __init__(self): self.items=[]
    def find_all(self): return list(self.items)
    def save(self,x): self.items.append(x)
    def update(self,x):
        self.items=[x if old.id==x.id else old for old in self.items]; return True
    def delete(self,id): self.items=[x for x in self.items if x.id!=id]; return True

@pytest.mark.parametrize('changes', [
    {'id':''},{'resident':''},{'space':''},{'start':''},{'end':''},
    {'id':'x'*81},{'resident':'x'*121},{'space':'x'*121},
    {'start':'wrong'},{'start':'2026-12-01'}, {'start':'2026-12-01T09:00+02:00'},
    {'start':'2026-12-01T09:00:01'}, {'start':'2026-12-01T09:00:00.001'},
    {'end':'2026-12-01T09:00'},{'end':'2026-12-01T08:00'}])
def test_rule_rejection_preserves_data(changes):
    model=Booking(FakeStorage()); model.create(interval())
    before=model.read()
    result=model.create(replace(interval(), id='T20', **changes)) if 'id' not in changes else model.create(replace(interval(),**changes))
    assert result.kind is ResultKind.INVALID
    assert model.read()==before

def test_overlap_duplicate_adjacent_and_other_space():
    model=Booking(FakeStorage()); model.create(interval()); before=model.read()
    assert model.create(interval()).kind is ResultKind.FORBIDDEN
    assert model.create(replace(interval(),id='T20',space='зала a')).kind is ResultKind.FORBIDDEN
    assert model.read()==before
    assert model.create(replace(interval(),id='T21',start=interval().end,end='2026-12-01T12:00')).kind is ResultKind.SUCCESS
    assert model.create(replace(interval(),id='T22',space='Зала B')).kind is ResultKind.SUCCESS

def test_update_rejection_and_state_lock():
    model=Booking(FakeStorage()); model.create(interval()); before=model.read()
    assert model.update('T19',replace(interval(),id='T20')).kind is ResultKind.INVALID
    assert model.update('T19',replace(interval(),end=interval().start)).kind is ResultKind.INVALID
    assert model.read()==before
    model.confirm(ConsoleAccessControl())
    for result in (model.create(interval()),model.update('T19',interval()),model.delete('T19')):
        assert result.kind is ResultKind.FORBIDDEN
    assert model.read()==before

@pytest.mark.parametrize('body',['null','[]','1','"abc"','{bad', '{"id": []}', '{"unknown": 1}'])
def test_invalid_json_is_json_400(tmp_path,body):
    c=create_app(tmp_path/'db.sqlite').test_client()
    response=c.post('/api/coworking',data=body,content_type='application/json')
    assert response.status_code==400
    assert response.json=={'message':'Некоректний JSON-запит.'}
    assert c.get('/api/coworking').json=={'items':[]}

def test_routes_and_restart(tmp_path):
    path=tmp_path/'db.sqlite'; c=create_app(path).test_client()
    assert c.get('/').status_code==200
    assert c.get('/style.css').status_code==200 and c.get('/script.js').status_code==200
    assert c.post('/api/coworking',json=asdict(interval())).status_code==201
    assert c.post('/api/coworking',json=asdict(interval())).status_code==409
    c2=create_app(path).test_client()
    assert c2.get('/api/coworking').json['items']==[asdict(interval())]
    assert c2.put('/api/coworking/missing',json=asdict(interval())).status_code==404
    assert c2.put('/api/coworking/T19',json={**asdict(interval()),'resident':'Марія'}).status_code==200
    assert c2.delete('/api/coworking/T19').status_code==200
    assert c2.delete('/api/coworking/T19').status_code==404

def test_storage_schema_and_order(tmp_path):
    import sqlite3
    path=tmp_path/'db.sqlite'; storage=SqliteTimeIntervalStorage(path)
    storage.save(replace(interval(),id='Z')); storage.save(replace(interval(),id='A'))
    assert [x.id for x in storage.find_all()]==['A','Z']
    with sqlite3.connect(path) as db:
        assert [x[1] for x in db.execute('PRAGMA table_info(time_intervals)')]==['id','resident','space','start','end']

def test_architecture_and_legacy_assets():
    root=Path(__file__).resolve().parents[1]
    for name in ['model.py','controller.py','view.py']:
        tree=ast.parse((root/'app'/name).read_text(encoding='utf-8'))
        for node in ast.walk(tree):
            if isinstance(node,ast.Import): assert all(x.name not in {'flask','sqlite3'} for x in node.names)
            if isinstance(node,ast.ImportFrom): assert node.module not in {'flask','sqlite3'}
    for name,folder in [('index.html','templates'),('script.js','static'),('style.css','static')]:
        assert (root/folder/name).read_bytes()==(root/'legacy-java/src/main/resources/public'/name).read_bytes()
