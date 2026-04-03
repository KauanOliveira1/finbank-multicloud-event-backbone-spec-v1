import pytest

from finbank_multicloud_event_backbone.domain.transaction import (
    TransactionIntent,
    is_critical_stream,
    is_cross_cloud,
    stable_bucket,
)


def test_transaction_amount_must_be_positive():
    with pytest.raises(ValueError):
        TransactionIntent("TX-1", "ACC-1", 0, "USD", 1, "onprem").publish_profile()


def test_partition_bucket_is_stable():
    assert stable_bucket("ACC-42") == stable_bucket("ACC-42")


def test_high_criticality_uses_lower_timeout():
    intent = TransactionIntent(
        "TX-1", "ACC-1", 100, "USD", 1, "onprem", criticality="high"
    )
    assert intent.publish_profile()["timeout_ms"] == 250


def test_cross_cloud_detects_different_target():
    assert is_cross_cloud("onprem", ["risk"]) is True
    assert is_cross_cloud("onprem", ["analytics"]) is True
    assert is_cross_cloud("aws", ["analytics"]) is True


def test_cross_cloud_same_cloud():
    assert is_cross_cloud("onprem", ["reconciliation"]) is False
    assert is_cross_cloud("aws", ["risk"]) is False


def test_cross_cloud_with_empty_targets():
    assert is_cross_cloud("onprem", []) is False
    assert is_cross_cloud("onprem", None) is False


def test_compression_enabled_for_cross_cloud():
    intent = TransactionIntent(
        "TX-1", "ACC-1", 100, "USD", 1, "onprem", target_domains=["risk"]
    )
    assert intent.publish_profile()["compression_enabled"] is True


def test_compression_disabled_for_same_cloud():
    intent = TransactionIntent(
        "TX-1", "ACC-1", 100, "USD", 1, "onprem", target_domains=["reconciliation"]
    )
    assert intent.publish_profile()["compression_enabled"] is False


def test_is_critical_stream():
    assert is_critical_stream("risk") is True
    assert is_critical_stream("fraud") is True
    assert is_critical_stream("compliance") is True
    assert is_critical_stream("analytics") is False
    assert is_critical_stream("RISK") is True
