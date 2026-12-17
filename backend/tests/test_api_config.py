"""/api, /api/health and /api/config report the same app version."""
import app as backend_app


def test_version_is_consistent_across_endpoints():
    client = backend_app.app.test_client()
    expected = backend_app.APP_VERSION
    assert client.get('/api').json['version'] == expected
    assert client.get('/api/health').json['version'] == expected
    assert client.get('/api/config').json['version'] == expected
