from .model import Booking, TimeInterval
from .view import CoworkingWebView, WebResponse

class CoworkingController:
    def __init__(self, model: Booking, view: CoworkingWebView):
        self.model, self.view = model, view
    def read(self): return self.view.read(self.model.read())
    def create(self, value): return self.view.result(self.model.create(value), True)
    def update(self, interval_id, value): return self.view.result(self.model.update(interval_id, value))
    def delete(self, interval_id): return self.view.result(self.model.delete(interval_id))
