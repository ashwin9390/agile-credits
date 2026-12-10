from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Iterable

from .models import Ticket


def percentile(values: list[float], p: float) -> float:
    """Linear-interpolated percentile, p in [0, 100]."""
    if not values:
        raise ValueError("percentile of empty list")
    s = sorted(values)
    if len(s) == 1:
        return s[0]
    k = (len(s) - 1) * p / 100
    lo = int(k)
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


@dataclass(frozen=True)
class CostProfile:
    ticket_type: str
    n_accepted: int
    n_rejected: int
    p50: float
    p85: float
    hours_p50: float
    credits_per_outcome: float  # all spend (incl. rejected + rework) / accepted outcomes
    value_per_credit: float  # value of accepted tickets / all spend (waste included)


def cost_profiles(history: Iterable[Ticket]) -> dict[str, CostProfile]:
    groups: dict[str, list[Ticket]] = defaultdict(list)
    for t in history:
        groups[t.type].append(t)

    profiles: dict[str, CostProfile] = {}
    for ttype, items in groups.items():
        accepted = [t for t in items if t.accepted]
        if not accepted:
            continue  # no outcomes yet: cannot forecast this type
        costs = [t.total_cost for t in accepted]
        hours = [t.human_hours for t in accepted]
        all_spend = sum(t.total_cost for t in items)
        profiles[ttype] = CostProfile(
            ticket_type=ttype,
            n_accepted=len(accepted),
            n_rejected=len(items) - len(accepted),
            p50=percentile(costs, 50),
            p85=percentile(costs, 85),
            hours_p50=percentile(hours, 50),
            credits_per_outcome=all_spend / len(accepted),
            value_per_credit=(sum(t.value for t in accepted) / all_spend) if all_spend > 0 else 0.0,
        )
    return profiles
