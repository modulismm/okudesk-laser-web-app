"""/api, /api/health and /api/config report the same app version."""
import app as backend_app


def test_version_is_consistent_across_endpoints():
    client = backend_app.app.test_client()
    expected = backend_app.APP_VERSION
    assert client.get('/api').json['version'] == expected
    assert client.get('/api/health').json['version'] == expected
    assert client.get('/api/config').json['version'] == expected


def test_work_area_comes_from_gcode_service():
    import gcode_service as gs
    area = backend_app.app.test_client().get('/api/config').json['machine']['work_area_mm']
    assert (area['w'], area['h']) == (gs.BED_W_MM, gs.BED_H_MM)
