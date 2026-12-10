# ADR 0004: Value sets priority; cost never ranks work

Status: proposed

## Context
A credit ledger measures cost. If teams (or a planner) optimize cost per outcome, they drift toward cheap tickets and away from expensive work with greater business impact. This was raised in public review.

## Decision
1. **Priority comes from value, set by product.** Backlog order is fixed by the product owner before any credit is allocated. Engineers do not choose tickets by price.
2. **Each ticket carries a `value` score** (unitless, product-owned). The headline efficiency metric is `value_per_credit` by ticket type, alongside `credits_per_outcome`.
3. **Strict priority in the planner (default on).** When a higher-priority item cannot fit, lower-priority items that need the same skill, or any skill, are deferred instead of taking its capacity. Opt out with `strict_priority=False`.
4. **Report the mix.** Every plan reports committed credits and value by ticket type, plus the value of work that was skipped or deferred.
5. Complex ticket types get their own cost profile and p85 budget, so they are planned for, not avoided.

## Consequences
- Cost is an input to planning, never a ranking or a target.
- Value scores are subjective and can be gamed by whoever sets them. Mitigation: product owns the score, scores are reviewed in retros, and value is compared with outcomes after delivery.
- Strict priority lowers utilization when a large item blocks a queue. This is intended; leftover capacity returns to the pool.

## Open
- Should value be a score, an expected-revenue estimate, or a rank only?
- How do we calibrate value scores against realized impact?
