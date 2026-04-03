from dataclasses import dataclass
from typing import List, Optional

CRITICAL_STREAMS = {"risk", "fraud", "compliance"}


def stable_bucket(account_id: str, bucket_count: int = 16) -> int:
    return sum(ord(c) for c in account_id) % bucket_count


def is_cross_cloud(source_cloud: str, target_domains: Optional[List[str]]) -> bool:
    if not target_domains:
        return False
    domain_cloud_map = {
        "risk": "aws",
        "analytics": "azure",
        "reconciliation": "onprem",
    }
    for domain in target_domains:
        target_cloud = domain_cloud_map.get(domain, "unknown")
        if target_cloud != source_cloud:
            return True
    return False


def is_critical_stream(stream_name: str) -> bool:
    return stream_name.lower() in CRITICAL_STREAMS


@dataclass
class TransactionIntent:
    transaction_id: str
    account_id: str
    amount: float
    currency: str
    sequence: int
    source_cloud: str
    target_domains: Optional[List[str]] = None
    criticality: str = "normal"

    def __post_init__(self):
        if self.target_domains is None:
            self.target_domains = ["risk", "analytics"]

    def validate(self) -> None:
        if self.amount <= 0:
            raise ValueError("transaction amount must be positive")
        if self.sequence <= 0:
            raise ValueError("sequence must be positive")

    def publish_profile(self) -> dict:
        self.validate()
        cross_cloud = is_cross_cloud(self.source_cloud, self.target_domains)
        return {
            "partition_bucket": stable_bucket(self.account_id),
            "timeout_ms": 250 if self.criticality == "high" else 400,
            "compression_enabled": cross_cloud,
            "batch_window_ms": 25,
        }
