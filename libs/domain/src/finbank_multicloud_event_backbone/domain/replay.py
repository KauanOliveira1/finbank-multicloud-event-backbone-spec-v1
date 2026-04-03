from dataclasses import dataclass, field
from uuid import uuid4

from finbank_multicloud_event_backbone.domain.transaction import is_critical_stream

ROLE_SRE = "sre"
ROLE_PLATFORM_ADMIN = "platform-admin"
ROLE_OPERATOR = "operator"


@dataclass
class ReplayAuthorizationContext:
    role: str
    stream_name: str
    reason_code: str


def check_replay_eligibility(context: ReplayAuthorizationContext) -> tuple[bool, str]:
    if not context.reason_code or not context.reason_code.strip():
        return False, "reason_code is required"

    role = context.role.lower() if context.role else ""

    if role == ROLE_OPERATOR:
        return False, f"role '{context.role}' is not authorized to open replay jobs"

    stream_is_critical = is_critical_stream(context.stream_name)

    if role == ROLE_SRE:
        if stream_is_critical:
            return (
                False,
                f"role '{context.role}' is not authorized for critical streams",
            )
        return True, "authorized"

    if role == ROLE_PLATFORM_ADMIN:
        return True, "authorized"

    return False, f"role '{context.role}' is not recognized"


@dataclass
class ReplayJob:
    stream_name: str
    start_offset: int
    end_offset: int
    reason_code: str
    target_domain: str
    job_id: str = field(default_factory=lambda: f"RPJ-{uuid4().hex[:8]}")

    def validate(self) -> None:
        if self.start_offset < 0:
            raise ValueError("start_offset must be non-negative")
        if self.end_offset < self.start_offset:
            raise ValueError("end_offset must be greater than or equal to start_offset")
        if not self.reason_code.strip():
            raise ValueError("reason_code is required")
