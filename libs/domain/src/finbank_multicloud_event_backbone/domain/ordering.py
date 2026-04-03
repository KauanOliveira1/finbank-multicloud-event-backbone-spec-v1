from dataclasses import dataclass, field


@dataclass
class OrderingState:
    account_id: str
    last_sequence: int = 0
    pending_sequences: list[int] = field(default_factory=list)

    def process(self, sequence: int) -> dict:
        if sequence == self.last_sequence + 1:
            self.last_sequence = sequence
            return {"status": "accepted", "reason": "expected_next_sequence"}
        if sequence > self.last_sequence + 1:
            if sequence not in self.pending_sequences:
                self.pending_sequences.append(sequence)
                self.pending_sequences.sort()
            return {"status": "deferred_out_of_order", "reason": "future_sequence_detected"}
        return {"status": "duplicate", "reason": "stale_or_replayed_sequence"}
