from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

from .ledger import CostProfile
from .models import BacklogItem, Engineer


@dataclass
class MixRow:
    n: int = 0
    credits: float = 0.0
    value: float = 0.0


@dataclass
class SprintPlan:
    assigned: dict[str, list[str]] = field(default_factory=dict)
    unassigned: list[str] = field(default_factory=list)  # did not fit capacity
    deferred: list[str] = field(default_factory=list)  # held back to respect priority order
    needs_estimate: list[str] = field(default_factory=list)
    committed_credits: dict[str, float] = field(default_factory=dict)
    pool: float = 0.0  # unspent effective budget; never penalized
    mix: dict[str, MixRow] = field(default_factory=dict)  # committed work by ticket type
    skipped_value: float = 0.0  # value of unassigned + deferred items


def plan_sprint(
    backlog: Iterable[BacklogItem],
    team: list[Engineer],
    profiles: dict[str, CostProfile],
    tail_buffer: float = 0.2,
    strict_priority: bool = True,
) -> SprintPlan:
    """Fill the sprint in backlog order (priority is set by product, never by cost).

    With strict_priority, once an item cannot fit, lower-priority items that need the
    same skill (or any skill) are deferred instead of taking its capacity. This stops
    cheap tickets from displacing expensive, higher-priority work.

    Leave reduces both hours and credit (Engineer.effective_budget). Items whose type
    has no history go to `needs_estimate` instead of being guessed.
    """
    plan = SprintPlan(
        assigned={e.name: [] for e in team},
        committed_credits={e.name: 0.0 for e in team},
    )
    hours_used = {e.name: 0.0 for e in team}
    blocked: set[str | None] = set()

    for item in backlog:
        prof = profiles.get(item.type)
        if prof is None:
            plan.needs_estimate.append(item.id)
            continue

        if strict_priority and blocked and (
            item.skill is None or item.skill in blocked or None in blocked
        ):
            plan.deferred.append(item.id)
            plan.skipped_value += item.value
            continue

        candidates = [e for e in team if item.skill is None or item.skill in e.skills]
        candidates.sort(
            key=lambda e: e.effective_budget - plan.committed_credits[e.name],
            reverse=True,
        )
        for e in candidates:
            ceiling = e.effective_budget * (1 - tail_buffer)
            fits_credit = plan.committed_credits[e.name] + prof.p50 <= ceiling
            fits_hours = hours_used[e.name] + prof.hours_p50 <= e.available_hours
            if fits_credit and fits_hours:
                plan.assigned[e.name].append(item.id)
                plan.committed_credits[e.name] += prof.p50
                hours_used[e.name] += prof.hours_p50
                row = plan.mix.setdefault(item.type, MixRow())
                row.n += 1
                row.credits += prof.p50
                row.value += item.value
                break
        else:
            plan.unassigned.append(item.id)
            plan.skipped_value += item.value
            blocked.add(item.skill)

    plan.pool = sum(e.effective_budget - plan.committed_credits[e.name] for e in team)
    return plan
