from dataclasses import asdict, dataclass
from .model import ResultKind, OperationResult

@dataclass(frozen=True)
class WebResponse:
    status: int
    body: dict

class CoworkingWebView:
    def read(self, items): return WebResponse(200, {"items": [asdict(x) for x in items]})
    def result(self, result, created=False):
        status = {ResultKind.SUCCESS: 201 if created else 200, ResultKind.INVALID: 400,
                  ResultKind.NOT_FOUND: 404, ResultKind.FORBIDDEN: 409, ResultKind.ERROR: 500}[result.kind]
        return WebResponse(status, {"message": result.message})
    def invalid(self): return WebResponse(400, {"message": "Некоректний JSON-запит."})
    def error(self): return WebResponse(500, {"message": "Помилка обробки запиту. Спробуйте ще раз."})
