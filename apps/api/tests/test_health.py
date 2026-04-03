from fastapi.testclient import TestClient

from apps.api.app.main import app
from apps.api.app.state import STATE

client = TestClient(app)


def test_health_route():
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"


def test_metrics_endpoint():
    response = client.get("/metrics")
    assert response.status_code == 200
    body = response.json()
    assert "transactions_processed" in body
    assert "duplicates_detected" in body
    assert "ordering_deferred" in body
    assert "replay_jobs_created" in body
    assert "replay_jobs_denied" in body
    assert "replay_jobs_rejected" in body


def test_metrics_reflect_api_activity():
    STATE.transactions_processed = 0
    STATE.duplicates_detected = 0

    client.post(
        "/transactions",
        json={
            "transaction_id": "TX-1",
            "account_id": "ACC-1",
            "amount": 100.0,
            "currency": "USD",
            "sequence": 1,
            "source_cloud": "onprem",
            "target_domains": ["risk"],
            "criticality": "normal",
        },
    )

    response = client.get("/metrics")
    body = response.json()
    assert body["transactions_processed"] >= 1
