from fastapi.testclient import TestClient

from apps.api.app.main import app

client = TestClient(app)


def test_ordering_state_defaults_to_zero():
    response = client.get("/accounts/ACC-404/ordering-state")
    assert response.status_code == 200
    body = response.json()
    assert body["last_sequence"] == 0
    assert body["pending_sequences"] == []
