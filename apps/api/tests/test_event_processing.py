from fastapi.testclient import TestClient

from apps.api.app.main import app
from apps.api.app.state import STATE

client = TestClient(app)


def setup_function():
    STATE.ordering.clear()
    STATE.seen_event_ids.clear()


def test_event_processing_accepts_expected_sequence():
    response = client.post("/event-processing", json={
        "event_id": "EVT-001",
        "account_id": "ACC-10",
        "sequence": 1,
        "event_type": "transaction.created",
        "source_cloud": "onprem"
    })
    assert response.status_code == 200
    assert response.json()["status"] == "accepted"


def test_event_processing_flags_duplicate_event_id():
    payload = {
        "event_id": "EVT-009",
        "account_id": "ACC-10",
        "sequence": 1,
        "event_type": "transaction.created",
        "source_cloud": "onprem"
    }
    client.post("/event-processing", json=payload)
    second = client.post("/event-processing", json=payload)
    assert second.status_code == 200
    assert second.json()["status"] == "duplicate"
