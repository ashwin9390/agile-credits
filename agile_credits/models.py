from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Ticket:
    """A finished (or rejected) ticket from history."""

    id: str
    type: str
    credits: float  # AI spend attributed to the ticket, in USD
    human_hours: float = 0.0
    accepted: bool = True  # merged + tests pass + acceptance criteria met
    rework_credits: float = 0.0  # extra spend if reopened within the rework window
    value: float = 0.0  # business value score set by the product owner (unitless)

    @property
    def total_cost(self) -> float:
        return self.credits + self.rework_credits


@dataclass(frozen=True)
class BacklogItem:
    id: str
    type: str
    skill: str | None = None
    value: float = 0.0  # product owner's value score; list order is priority


@dataclass
class Engineer:
    name: str
    credit_budget: float  # USD of AI credit for the sprint
    hours_capacity: float  # human hours for the sprint
    leave_hours: float = 0.0
    skills: set[str] = field(default_factory=set)

    @property
    def available_hours(self) -> float:
        return max(self.hours_capacity - self.leave_hours, 0.0)

    @property
    def effective_budget(self) -> float:
        """Leave shrinks hours and credit together (credit is not transferable capacity)."""
        if self.hours_capacity <= 0:
            return 0.0
        return self.credit_budget * self.available_hours / self.hours_capacity
