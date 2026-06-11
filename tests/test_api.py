from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_predict_endpoint() -> None:
    response = client.post(
        "/api/v1/predict",
        json={"text": "The food was amazing but the service was terrible."},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["sentiment"] in {"positive", "negative", "neutral"}
    assert "food" in payload["aspects"]
