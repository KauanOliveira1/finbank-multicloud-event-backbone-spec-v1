from fastapi.testclient import TestClient

from apps.api.app.main import app
from apps.api.app.state import STATE

client = TestClient(app)


def test_replay_job_is_scheduled():
    response = client.post(
        "/replay-jobs",
        json={
            "stream_name": "finbank.transaction",
            "start_offset": 10,
            "end_offset": 20,
            "reason_code": "incident_recovery",
            "target_domain": "analytics",
            "role": "platform-admin",
        },
    )
    assert response.status_code == 200
    assert response.json()["status"] == "scheduled"


def test_replay_job_denied_for_operator():
    response = client.post(
        "/replay-jobs",
        json={
            "stream_name": "analytics",
            "start_offset": 10,
            "end_offset": 20,
            "reason_code": "test",
            "target_domain": "analytics",
            "role": "operator",
        },
    )
    assert response.status_code == 200
    assert response.json()["status"] == "denied"
    assert "not authorized" in response.json()["rejection_reason"]


def test_replay_job_denied_for_sre_on_critical_stream():
    response = client.post(
        "/replay-jobs",
        json={
            "stream_name": "risk",
            "start_offset": 10,
            "end_offset": 20,
            "reason_code": "test",
            "target_domain": "risk",
            "role": "sre",
        },
    )
    assert response.status_code == 200
    assert response.json()["status"] == "denied"
    assert "critical streams" in response.json()["rejection_reason"]


def test_replay_job_allowed_for_sre_on_non_critical():
    response = client.post(
        "/replay-jobs",
        json={
            "stream_name": "analytics",
            "start_offset": 10,
            "end_offset": 20,
            "reason_code": "test",
            "target_domain": "analytics",
            "role": "sre",
        },
    )
    assert response.status_code == 200
    assert response.json()["status"] == "scheduled"


def test_replay_job_rejected_for_invalid_range():
    response = client.post(
        "/replay-jobs",
        json={
            "stream_name": "analytics",
            "start_offset": 20,
            "end_offset": 10,
            "reason_code": "test",
            "target_domain": "analytics",
            "role": "platform-admin",
        },
    )
    assert response.status_code == 400


def test_end_to_end_replay_execution():
    STATE.outbox.clear()
    STATE.next_offset = 0
    STATE.replay_jobs.clear()
    STATE.replay_executions.clear()

    client.post(
        "/transactions",
        json={
            "transaction_id": "TX-001",
            "account_id": "ACC-1",
            "amount": 100.0,
            "currency": "USD",
            "sequence": 1,
            "source_cloud": "onprem",
            "target_domains": ["risk"],
            "criticality": "normal",
        },
    )
    client.post(
        "/transactions",
        json={
            "transaction_id": "TX-002",
            "account_id": "ACC-2",
            "amount": 200.0,
            "currency": "USD",
            "sequence": 2,
            "source_cloud": "onprem",
            "target_domains": ["analytics"],
            "criticality": "normal",
        },
    )
    client.post(
        "/transactions",
        json={
            "transaction_id": "TX-003",
            "account_id": "ACC-3",
            "amount": 300.0,
            "currency": "USD",
            "sequence": 3,
            "source_cloud": "onprem",
            "target_domains": ["risk", "analytics"],
            "criticality": "high",
        },
    )

    metrics = client.get("/metrics").json()
    assert metrics["outbox_size"] == 3

    create_resp = client.post(
        "/replay-jobs",
        json={
            "stream_name": "finbank.transaction",
            "start_offset": 0,
            "end_offset": 2,
            "reason_code": "incident_recovery",
            "target_domain": "analytics",
            "role": "platform-admin",
        },
    )
    job_id = create_resp.json()["job_id"]

    exec_resp = client.post(
        "/replay-jobs/execute",
        json={"job_id": job_id},
    )
    assert exec_resp.status_code == 200
    assert exec_resp.json()["status"] == "completed"
    assert exec_resp.json()["processed_count"] == 3

    list_resp = client.get("/replay-jobs/executions")
    assert len(list_resp.json()) == 1

    metrics = client.get("/metrics").json()
    assert metrics["replay_executions_completed"] == 1
    assert metrics["replayed_events_count"] == 3


def test_replay_execution_not_found():
    response = client.post(
        "/replay-jobs/execute",
        json={"job_id": "RPJ-INVALID"},
    )
    assert response.status_code == 404
