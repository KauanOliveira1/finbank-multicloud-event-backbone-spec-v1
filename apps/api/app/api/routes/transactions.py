import logging
from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException

from apps.api.app.schemas import CreateTransaction, TransactionAccepted
from apps.api.app.state import STATE, OutboxEvent
from finbank_multicloud_event_backbone.domain.transaction import TransactionIntent

logger = logging.getLogger("finbank.backbone")

router = APIRouter()


@router.post("", response_model=TransactionAccepted)
def create_transaction(payload: CreateTransaction):
    logger.info(
        "transaction_intake_request",
        extra={
            "transaction_id": payload.transaction_id,
            "account_id": payload.account_id,
            "source_cloud": payload.source_cloud,
            "target_domains": payload.target_domains,
            "criticality": payload.criticality,
        },
    )
    try:
        intent = TransactionIntent(
            transaction_id=payload.transaction_id,
            account_id=payload.account_id,
            amount=payload.amount,
            currency=payload.currency,
            sequence=payload.sequence,
            source_cloud=payload.source_cloud,
            target_domains=payload.target_domains,
            criticality=payload.criticality,
        )
        profile = intent.publish_profile()
    except ValueError as exc:
        logger.warning(
            "transaction_intake_invalid",
            extra={"transaction_id": payload.transaction_id, "error": str(exc)},
        )
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    with STATE.lock:
        STATE.transactions_processed += 1
        event = OutboxEvent(
            offset=STATE.next_offset,
            event_id=payload.transaction_id,
            account_id=payload.account_id,
            sequence=payload.sequence,
            event_type="transaction",
            payload={
                "amount": payload.amount,
                "currency": payload.currency,
                "source_cloud": payload.source_cloud,
                "target_domains": payload.target_domains,
                "criticality": payload.criticality,
            },
            timestamp=datetime.now(timezone.utc),
        )
        STATE.outbox.append(event)
        STATE.next_offset += 1

    logger.info(
        "transaction_intake_accepted",
        extra={
            "transaction_id": intent.transaction_id,
            "account_id": intent.account_id,
            "partition_bucket": profile["partition_bucket"],
            "timeout_ms": profile["timeout_ms"],
            "compression_enabled": profile["compression_enabled"],
            "outbox_offset": event.offset,
        },
    )

    return {
        "transaction_id": intent.transaction_id,
        "account_id": intent.account_id,
        "status": "accepted",
        "partition_key": intent.account_id,
        "partition_bucket": profile["partition_bucket"],
        "timeout_ms": profile["timeout_ms"],
        "compression_enabled": profile["compression_enabled"],
        "batch_window_ms": profile["batch_window_ms"],
    }
