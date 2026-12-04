from pathlib import Path
from threading import RLock
from flask import Flask, jsonify, render_template, request
from werkzeug.exceptions import BadRequest
from .model import *
from .infrastructure import SqliteTimeIntervalStorage
from .controller import CoworkingController
from .view import CoworkingWebView

def create_app(database=None):
    root = Path(__file__).resolve().parents[1]
    view = CoworkingWebView()
    model = Booking(SqliteTimeIntervalStorage(Path(database) if database else root/'data/coworking.db'))
    controller = CoworkingController(model, view)
    lock = RLock()
    app = Flask(__name__, template_folder=str(root/'templates'), static_folder=str(root/'static'), static_url_path='')
    def send(response): return jsonify(response.body), response.status
    def input_value():
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or set(data) - {'id','resident','space','start','end'}:
            raise BadRequest()
        if any(v is not None and not isinstance(v, str) for v in data.values()): raise BadRequest()
        return TimeInterval(*(data.get(k) or '' for k in ('id','resident','space','start','end')))
    @app.get('/')
    def index(): return render_template('index.html')
    @app.get('/api/coworking')
    def read():
        with lock: return send(controller.read())
    @app.post('/api/coworking')
    def create():
        value = input_value()
        with lock: return send(controller.create(value))
    @app.put('/api/coworking/<interval_id>')
    def update(interval_id):
        value = input_value()
        with lock: return send(controller.update(interval_id,value))
    @app.delete('/api/coworking/<interval_id>')
    def delete(interval_id):
        with lock: return send(controller.delete(interval_id))
    @app.errorhandler(BadRequest)
    def invalid(error): return send(view.invalid())
    @app.errorhandler(Exception)
    def failed(error):
        from werkzeug.exceptions import HTTPException
        if isinstance(error, HTTPException): return error
        app.logger.exception('Request failed')
        return send(view.error())
    return app

if __name__ == '__main__': create_app().run(host='127.0.0.1', port=8080)
