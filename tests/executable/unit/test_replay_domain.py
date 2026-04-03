import pytest

from finbank_multicloud_event_backbone.domain.replay import (
    ReplayAuthorizationContext,
    ReplayJob,
    check_replay_eligibility,
)


def test_replay_job_rejects_inverted_range():
    job = ReplayJob("finbank.transaction", 10, 5, "incident_recovery", "analytics")
    with pytest.raises(ValueError):
        job.validate()


def test_replay_job_rejects_blank_reason():
    job = ReplayJob("finbank.transaction", 10, 10, "   ", "analytics")
    with pytest.raises(ValueError):
        job.validate()


def test_valid_replay_job_passes():
    job = ReplayJob("finbank.transaction", 10, 12, "incident_recovery", "analytics")
    job.validate()


def test_replay_eligibility_denies_missing_reason_code():
    ctx = ReplayAuthorizationContext(role="sre", stream_name="tx", reason_code="")
    authorized, reason = check_replay_eligibility(ctx)
    assert authorized is False
    assert "reason_code is required" in reason


def test_replay_eligibility_denies_operator_role():
    ctx = ReplayAuthorizationContext(
        role="operator", stream_name="tx", reason_code="test"
    )
    authorized, reason = check_replay_eligibility(ctx)
    assert authorized is False
    assert "not authorized" in reason


def test_replay_eligibility_sre_allowed_for_non_critical():
    ctx = ReplayAuthorizationContext(
        role="sre", stream_name="analytics", reason_code="test"
    )
    authorized, reason = check_replay_eligibility(ctx)
    assert authorized is True


def test_replay_eligibility_sre_denied_for_critical():
    ctx = ReplayAuthorizationContext(role="sre", stream_name="risk", reason_code="test")
    authorized, reason = check_replay_eligibility(ctx)
    assert authorized is False
    assert "not authorized for critical streams" in reason


def test_replay_eligibility_platform_admin_allowed_for_critical():
    ctx = ReplayAuthorizationContext(
        role="platform-admin", stream_name="risk", reason_code="test"
    )
    authorized, reason = check_replay_eligibility(ctx)
    assert authorized is True


def test_replay_eligibility_platform_admin_allowed_for_non_critical():
    ctx = ReplayAuthorizationContext(
        role="platform-admin", stream_name="analytics", reason_code="test"
    )
    assert check_replay_eligibility(ctx)[0] is True


def test_replay_eligibility_unknown_role_denied():
    ctx = ReplayAuthorizationContext(
        role="unknown", stream_name="tx", reason_code="test"
    )
    authorized, reason = check_replay_eligibility(ctx)
    assert authorized is False
    assert "not recognized" in reason
