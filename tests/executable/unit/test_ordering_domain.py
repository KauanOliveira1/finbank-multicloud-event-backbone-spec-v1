from finbank_multicloud_event_backbone.domain.ordering import OrderingState


def test_expected_sequence_is_accepted():
    state = OrderingState(account_id="ACC-1")
    result = state.process(1)
    assert result["status"] == "accepted"
    assert state.last_sequence == 1


def test_future_sequence_is_deferred():
    state = OrderingState(account_id="ACC-1", last_sequence=1)
    result = state.process(3)
    assert result["status"] == "deferred_out_of_order"
    assert 3 in state.pending_sequences
