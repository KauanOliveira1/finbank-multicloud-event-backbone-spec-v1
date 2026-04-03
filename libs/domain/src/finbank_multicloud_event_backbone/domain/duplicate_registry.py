from dataclasses import dataclass, field


@dataclass
class DuplicateRegistry:
    seen_event_ids: set[str] = field(default_factory=set)

    def is_duplicate(self, event_id: str) -> bool:
        return event_id in self.seen_event_ids

    def register(self, event_id: str) -> None:
        self.seen_event_ids.add(event_id)
