import logging

from fastapi import APIRouter

from apps.api.app.schemas import EventProcessingResult, ProcessEventRequest
from apps.api.app.state import STATE
from finbank_multicloud_event_backbone.domain.duplicate_registry import (
    DuplicateRegistry,
)
from finbank_multicloud_event_backbone.domain.ordering import OrderingState

logger = logging.getLogger("finbank.backbone")

router = APIRouter()


@router.post("", response_model=EventProcessingResult)
def process_event(payload: ProcessEventRequest):
    logger.info(
        "event_processing_request",
        extra={
            "event_id": payload.event_id,
            "account_id": payload.account_id,
            "sequence": payload.sequence,
            "source_cloud": payload.source_cloud,
        },
    )

    duplicate_registry = DuplicateRegistry(STATE.seen_event_ids)

    if duplicate_registry.is_duplicate(payload.event_id):
        state = STATE.ordering.get(
            payload.account_id, {"last_sequence": 0, "pending_sequences": []}
        )
        with STATE.lock:
            STATE.duplicates_detected += 1
        logger.info(
            "event_processed_duplicate",
            extra={"event_id": payload.event_id, "account_id": payload.account_id},
        )
        return {
            "event_id": payload.event_id,
            "account_id": payload.account_id,
            "sequence": payload.sequence,
            "status": "duplicate",
            "reason": "event_id_already_seen",
            "last_sequence": state["last_sequence"],
            "pending_sequences": state["pending_sequences"],
        }

    current = STATE.ordering.get(
        payload.account_id, {"last_sequence": 0, "pending_sequences": []}
    )
    ordering = OrderingState(
        account_id=payload.account_id,
        last_sequence=current["last_sequence"],
        pending_sequences=list(current["pending_sequences"]),
    )
    result = ordering.process(payload.sequence)
    duplicate_registry.register(payload.event_id)
    STATE.ordering[payload.account_id] = {
        "last_sequence": ordering.last_sequence,
        "pending_sequences": ordering.pending_sequences,
    }
    STATE.seen_event_ids = duplicate_registry.seen_event_ids

    if result["status"] == "deferred_out_of_order":
        with STATE.lock:
            STATE.ordering_deferred += 1
        logger.info(
            "event_processed_deferred",
            extra={
                "event_id": payload.event_id,
                "account_id": payload.account_id,
                "sequence": payload.sequence,
                "last_sequence": ordering.last_sequence,
            },
        )

    logger.info(
        "event_processed_accepted",
        extra={
            "event_id": payload.event_id,
            "account_id": payload.account_id,
            "status": result["status"],
        },
    )

    return {
        "event_id": payload.event_id,
        "account_id": payload.account_id,
        "sequence": payload.sequence,
        "status": result["status"],
        "reason": result["reason"],
        "last_sequence": ordering.last_sequence,
        "pending_sequences": ordering.pending_sequences,
    }
