from fastapi.testclient import TestClient

from apps.api.main import app


def test_api_contract() -> None:
    client = TestClient(app)
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/model-info").json()["human_approved"] is False
    response = client.post("/predict", json={"features": {"Amount": 10.0}})
    assert response.status_code == 200
    assert response.json()["decision"] is None
