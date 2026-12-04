import pytest
from app.model import Booking, ResultKind
from test_quality import FakeStorage, interval

@pytest.mark.parametrize('action',['create','update','delete'])
def test_storage_failure_returns_domain_error(action):
    storage=FakeStorage(); model=Booking(storage); model.create(interval())
    def fail(): raise RuntimeError('private database error')
    storage.find_all=fail
    args={'create':(interval(),),'update':('T19',interval()),'delete':('T19',)}
    result=getattr(model,action)(*args[action])
    assert result.kind is ResultKind.ERROR
    assert result.message=='Сховище тимчасово недоступне.'

def test_failed_access_does_not_confirm_booking():
    model=Booking(FakeStorage()); model.create(interval())
    class FailedAccess:
        def grant(self,id): raise RuntimeError('denied')
    with pytest.raises(RuntimeError): model.confirm(FailedAccess())
    assert model.state.value=='DRAFT'
