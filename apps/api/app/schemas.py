from typing import List, Literal, Optional

from pydantic import BaseModel, Field


class CreateTransaction(BaseModel):
    transaction_id: str
    account_id: str
    amount: float
    currency: str
    sequence: int = Field(ge=1)
    source_cloud: Literal["onprem", "aws", "azure"]
    target_domains: List[str] = ["risk", "analytics"]
    criticality: Literal["normal", "high"] = "normal"


class TransactionAccepted(BaseModel):
    transaction_id: str
    account_id: str
    status: Literal["accepted"]
    partition_key: str
    partition_bucket: int
    timeout_ms: int
    compression_enabled: bool
    batch_window_ms: int


class ProcessEventRequest(BaseModel):
    event_id: str
    account_id: str
    sequence: int = Field(ge=1)
    event_type: str
    source_cloud: Literal["onprem", "aws", "azure"]


class EventProcessingResult(BaseModel):
    event_id: str
    account_id: str
    sequence: int
    status: Literal["accepted", "deferred_out_of_order", "duplicate"]
    reason: str
    last_sequence: int
    pending_sequences: List[int]


class CreateReplayJob(BaseModel):
    stream_name: str
    start_offset: int = Field(ge=0)
    end_offset: int = Field(ge=0)
    reason_code: str
    target_domain: Literal["risk", "analytics", "reconciliation"]
    role: Literal["operator", "sre", "platform-admin"] = "sre"


class ReplayJobResponse(BaseModel):
    job_id: str
    stream_name: str
    start_offset: int
    end_offset: int
    reason_code: str
    target_domain: str
    status: Literal["scheduled", "denied"]
    rejection_reason: str | None = None


class ReplayExecutionRequest(BaseModel):
    job_id: str


class ReplayExecutionResponse(BaseModel):
    job_id: str
    stream_name: str
    start_offset: int
    end_offset: int
    status: Literal["running", "completed", "failed"]
    processed_count: int
    started_at: Optional[str] = None
    completed_at: Optional[str] = None
    error: Optional[str] = None


class OrderingStateResponse(BaseModel):
    account_id: str
    last_sequence: int
    pending_sequences: List[int]


class HealthResponse(BaseModel):
    status: str
    service: str
