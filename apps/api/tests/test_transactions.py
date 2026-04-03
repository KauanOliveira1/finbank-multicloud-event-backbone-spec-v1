from fastapi.testclient import TestClient

from apps.api.app.main import app

client = TestClient(app)


def test_transaction_intake_returns_publish_profile():
    response = client.post("/transactions", json={
        "transaction_id": "TX-001",
        "account_id": "ACC-500",
        "amount": 100.0,
        "currency": "USD",
        "sequence": 1,
        "source_cloud": "onprem"
    })
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "accepted"
    assert body["partition_key"] == "ACC-500"
    assert body["compression_enabled"] is True
