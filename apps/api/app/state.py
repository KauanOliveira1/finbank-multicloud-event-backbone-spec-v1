from dataclasses import dataclass, field
from datetime import datetime
from threading import Lock
from typing import List, Literal, Optional


@dataclass
class OutboxEvent:
    offset: int
    event_id: str
    account_id: str
    sequence: int
    event_type: str
    payload: dict
    timestamp: datetime


@dataclass
class ReplayExecution:
    job_id: str
    stream_name: str
    start_offset: int
    end_offset: int
    status: Literal["running", "completed", "failed"]
    processed_count: int = 0
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error: Optional[str] = None


@dataclass
class MemoryState:
    ordering: dict = field(default_factory=dict)
    seen_event_ids: set = field(default_factory=set)
    replay_jobs: list = field(default_factory=list)
    outbox: List[OutboxEvent] = field(default_factory=list)
    next_offset: int = 0
    replay_executions: List[ReplayExecution] = field(default_factory=list)
    lock: Lock = field(default_factory=Lock)
    transactions_processed: int = 0
    duplicates_detected: int = 0
    ordering_deferred: int = 0
    replay_jobs_created: int = 0
    replay_jobs_denied: int = 0
    replay_jobs_rejected: int = 0
    replay_executions_completed: int = 0
    replayed_events_count: int = 0


STATE = MemoryState()
