from app import app


def test_healthz():
    res = app.test_client().get("/healthz")
    assert res.status_code == 200
    assert res.get_data(as_text=True) == "ok"


def test_index():
    res = app.test_client().get("/")
    assert res.status_code == 200
    assert res.get_json()["app"] == "paas-demo-app"
