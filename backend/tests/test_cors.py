"""CORS is opt-in: off unless CORS_ORIGINS lists the allowed origins.

The UI is served by the same Flask app, so the browser never needs CORS for
it. A wide-open CORS(app) would let any website drive the generation
endpoints from a visitor's browser.
"""
from flask import Flask

import app as backend_app


def _app_with_routes(origins_setting):
    flask_app = Flask(__name__)

    @flask_app.route('/api/ping')
    def api_ping():
        return 'ok'

    @flask_app.route('/page')
    def page():
        return 'ok'

    backend_app.configure_cors(flask_app, origins_setting)
    return flask_app.test_client()


def test_default_app_sends_no_cors_headers():
    client = backend_app.app.test_client()
    resp = client.get('/api/health', headers={'Origin': 'https://evil.example'})
    assert resp.status_code == 200
    assert 'Access-Control-Allow-Origin' not in resp.headers


def test_unset_or_blank_setting_disables_cors():
    for setting in ('', '  ', ' , '):
        client = _app_with_routes(setting)
        resp = client.get('/api/ping', headers={'Origin': 'https://a.example'})
        assert 'Access-Control-Allow-Origin' not in resp.headers


def test_listed_origins_allowed_on_api_only():
    client = _app_with_routes('https://a.example, https://b.example')

    resp = client.get('/api/ping', headers={'Origin': 'https://b.example'})
    assert resp.headers.get('Access-Control-Allow-Origin') == 'https://b.example'

    resp = client.get('/api/ping', headers={'Origin': 'https://evil.example'})
    assert 'Access-Control-Allow-Origin' not in resp.headers

    resp = client.get('/page', headers={'Origin': 'https://a.example'})
    assert 'Access-Control-Allow-Origin' not in resp.headers
