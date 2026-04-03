import logging
from datetime import datetime, timezone
from typing import List, Literal, cast

from fastapi import APIRouter, HTTPException

from apps.api.app.schemas import (
    CreateReplayJob,
    ReplayExecutionRequest,
    ReplayExecutionResponse,
    ReplayJobResponse,
)
from apps.api.app.state import STATE, ReplayExecution
from finbank_multicloud_event_backbone.domain.replay import (
    ReplayAuthorizationContext,
    ReplayJob,
    check_replay_eligibility,
)

logger = logging.getLogger("finbank.backbone")

router = APIRouter()


@router.post("", response_model=ReplayJobResponse)
def create_replay_job(payload: CreateReplayJob):
    logger.info(
        "replay_job_request",
        extra={
            "stream_name": payload.stream_name,
            "start_offset": payload.start_offset,
            "end_offset": payload.end_offset,
            "reason_code": payload.reason_code,
            "target_domain": payload.target_domain,
            "role": payload.role,
        },
    )

    auth_context = ReplayAuthorizationContext(
        role=payload.role,
        stream_name=payload.stream_name,
        reason_code=payload.reason_code,
    )
    authorized, reason = check_replay_eligibility(auth_context)

    if not authorized:
        logger.warning(
            "replay_job_denied",
            extra={
                "stream_name": payload.stream_name,
                "role": payload.role,
                "reason": reason,
            },
        )
        with STATE.lock:
            STATE.replay_jobs_denied += 1
        return {
            "job_id": "",
            "stream_name": payload.stream_name,
            "start_offset": payload.start_offset,
            "end_offset": payload.end_offset,
            "reason_code": payload.reason_code,
            "target_domain": payload.target_domain,
            "status": "denied",
            "rejection_reason": reason,
        }

    try:
        job = ReplayJob(
            stream_name=payload.stream_name,
            start_offset=payload.start_offset,
            end_offset=payload.end_offset,
            reason_code=payload.reason_code,
            target_domain=payload.target_domain,
        )
        job.validate()
    except ValueError as exc:
        logger.warning(
            "replay_job_rejected",
            extra={
                "stream_name": payload.stream_name,
                "error": str(exc),
            },
        )
        with STATE.lock:
            STATE.replay_jobs_rejected += 1
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    STATE.replay_jobs.append(job)
    with STATE.lock:
        STATE.replay_jobs_created += 1

    logger.info(
        "replay_job_created",
        extra={
            "job_id": job.job_id,
            "stream_name": job.stream_name,
        },
    )

    return {
        "job_id": job.job_id,
        "stream_name": job.stream_name,
        "start_offset": job.start_offset,
        "end_offset": job.end_offset,
        "reason_code": job.reason_code,
        "target_domain": job.target_domain,
        "status": "scheduled",
        "rejection_reason": None,
    }


def execute_replay_job(job_id: str) -> ReplayExecutionResponse:
    with STATE.lock:
        job = None
        for j in STATE.replay_jobs:
            if j.job_id == job_id:
                job = j
                break

        if job is None:
            return ReplayExecutionResponse(
                job_id=job_id,
                stream_name="",
                start_offset=0,
                end_offset=0,
                status="failed",
                processed_count=0,
                error=f"Job {job_id} not found",
            )

    execution = ReplayExecution(
        job_id=job_id,
        stream_name=job.stream_name,
        start_offset=job.start_offset,
        end_offset=job.end_offset,
        status="running",
        started_at=datetime.now(timezone.utc),
    )

    with STATE.lock:
        STATE.replay_executions.append(execution)

    logger.info(
        "replay_execution_started",
        extra={
            "job_id": job_id,
            "stream_name": job.stream_name,
            "start_offset": job.start_offset,
            "end_offset": job.end_offset,
        },
    )

    processed_count = 0

    try:
        with STATE.lock:
            events_in_range = [
                e for e in STATE.outbox if job.start_offset <= e.offset <= job.end_offset
            ]

        for event in events_in_range:
            processed_count += 1
            logger.debug(
                "replay_event_processed",
                extra={
                    "job_id": job_id,
                    "event_offset": event.offset,
                    "event_id": event.event_id,
                },
            )

        execution.status = "completed"
        execution.processed_count = processed_count
        execution.completed_at = datetime.now(timezone.utc)

        with STATE.lock:
            STATE.replayed_events_count += processed_count
            STATE.replay_executions_completed += 1

        logger.info(
            "replay_execution_completed",
            extra={
                "job_id": job_id,
                "processed_count": processed_count,
            },
        )

    except Exception as e:
        execution.status = "failed"
        execution.error = str(e)
        execution.completed_at = datetime.now(timezone.utc)

        logger.error(
            "replay_execution_failed",
            extra={
                "job_id": job_id,
                "error": str(e),
            },
        )

    with STATE.lock:
        for i, exec in enumerate(STATE.replay_executions):
            if exec.job_id == job_id:
                STATE.replay_executions[i] = execution
                break

    return ReplayExecutionResponse(
        job_id=execution.job_id,
        stream_name=execution.stream_name,
        start_offset=execution.start_offset,
        end_offset=execution.end_offset,
        status=execution.status,
        processed_count=execution.processed_count,
        started_at=execution.started_at.isoformat() if execution.started_at else None,
        completed_at=execution.completed_at.isoformat() if execution.completed_at else None,
        error=execution.error,
    )


@router.post("/execute", response_model=ReplayExecutionResponse)
def execute_replay(request: ReplayExecutionRequest):
    job_id = request.job_id

    job = None
    with STATE.lock:
        for j in STATE.replay_jobs:
            if j.job_id == job_id:
                job = j
                break

    if not job:
        raise HTTPException(status_code=404, detail=f"Replay job {job_id} not found")

    logger.info(
        "replay_execute_requested",
        extra={"job_id": job_id},
    )

    return execute_replay_job(job_id)


@router.get("/executions", response_model=List[ReplayExecutionResponse])
def list_replay_executions():
    with STATE.lock:
        result = []
        for exec in STATE.replay_executions:
            result.append(
                ReplayExecutionResponse(
                    job_id=exec.job_id,
                    stream_name=exec.stream_name,
                    start_offset=exec.start_offset,
                    end_offset=exec.end_offset,
                    status=cast(Literal["running", "completed", "failed"], exec.status),
                    processed_count=exec.processed_count,
                    started_at=exec.started_at.isoformat() if exec.started_at else None,
                    completed_at=exec.completed_at.isoformat() if exec.completed_at else None,
                    error=exec.error,
                )
            )
        return result
