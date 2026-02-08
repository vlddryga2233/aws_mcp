from dataclasses import dataclass

@dataclass
class Plan:
    allowed: bool
    reason: str
    actions: list[dict]
    requires_approval: bool