from app import app


def test_health():
    response = app.test_client().get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_add_note():
    response = app.test_client().post(
        "/notes",
        json={"text": "learn docker"}
    )

    assert response.status_code == 201