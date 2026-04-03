from finbank_multicloud_event_backbone.domain.duplicate_registry import DuplicateRegistry


def test_duplicate_registry_flags_second_seen_event():
    registry = DuplicateRegistry()
    assert registry.is_duplicate("EVT-1") is False
    registry.register("EVT-1")
    assert registry.is_duplicate("EVT-1") is True
