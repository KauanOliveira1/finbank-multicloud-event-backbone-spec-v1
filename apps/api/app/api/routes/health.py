from fastapi import APIRouter

from apps.api.app.schemas import HealthResponse
from apps.api.app.state import STATE

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health():
    return {"status": "ok", "service": "finbank-multicloud-event-backbone-api"}


@router.get("/metrics")
def metrics():
    with STATE.lock:
        return {
            "transactions_processed": STATE.transactions_processed,
            "duplicates_detected": STATE.duplicates_detected,
            "ordering_deferred": STATE.ordering_deferred,
            "replay_jobs_created": STATE.replay_jobs_created,
            "replay_jobs_denied": STATE.replay_jobs_denied,
            "replay_jobs_rejected": STATE.replay_jobs_rejected,
            "outbox_size": len(STATE.outbox),
            "next_offset": STATE.next_offset,
            "replay_executions_completed": STATE.replay_executions_completed,
            "replayed_events_count": STATE.replayed_events_count,
        }
