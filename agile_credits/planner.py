from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable

from .ledger import CostProfile
from .models import BacklogItem, Engineer


@dataclass
class SprintPlan:
    assigned: dict[str, list[str]] = field(default_factory=dict)
    unassigned: list[str] = field(default_factory=list)
    needs_estimate: list[str] = field(default_factory=list)
    committed_credits: dict[str, float] = field(default_factory=dict)
    pool: float = 0.0  # unspent effective budget; never penalized


def plan_sprint(
    backlog: Iterable[BacklogItem],
    team: list[Engineer],
    profiles: dict[str, CostProfile],
    tail_buffer: float = 0.2,
) -> SprintPlan:
    """Greedy, priority-ordered fill using p50 costs, holding back a tail buffer.

    Leave reduces both hours and credit (Engineer.effective_budget). Items whose
    type has no history go to `needs_estimate` instead of being guessed.
    """
    plan = SprintPlan(
        assigned={e.name: [] for e in team},
        committed_credits={e.name: 0.0 for e in team},
    )
    hours_used = {e.name: 0.0 for e in team}

    for item in backlog:
        prof = profiles.get(item.type)
        if prof is None:
            plan.needs_estimate.append(item.id)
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
                break
        else:
            plan.unassigned.append(item.id)

    plan.pool = sum(e.effective_budget - plan.committed_credits[e.name] for e in team)
    return plan
