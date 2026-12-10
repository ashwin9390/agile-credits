# Spec v0 (draft)

## Definitions

- **Credit:** USD of AI spend (API, agent, or seat-allocated cost) attributed to a ticket.
- **Accepted outcome:** ticket merged, tests pass, acceptance criteria met.
- **Rework window:** N days (default 14). A ticket reopened inside it adds its new spend to the original ticket.
- **Ticket type:** a small fixed taxonomy (e.g. bugfix, feature, refactor, migration). Types are the unit of calibration.

## Ledger fields (per ticket)

| field | meaning |
|---|---|
| id, type | identifiers |
| credits | AI spend attributed to the ticket |
| human_hours | human time (coding, review, thinking) |
| accepted | outcome flag |
| rework_credits | spend added by reopen within the rework window |
| value | business value score set by the product owner (unitless) |

## Formulas

- `total_cost = credits + rework_credits`
- `p50, p85` of `total_cost` over accepted tickets of a type
- `credits_per_outcome = sum(total_cost over ALL tickets of type) / count(accepted)` (rejected spend is waste, so it raises the number)

- `value_per_credit = sum(value of accepted tickets of a type) / sum(total_cost of ALL tickets of the type)` (waste lowers it)

## Priority and value (see ADR 0004)

- Backlog order is set by product from business value **before** credit is allocated. Cost never ranks work.
- Planner fills in backlog order. With `strict_priority` (default), once an item cannot fit, lower-priority items needing the same skill (or any skill) are deferred rather than taking its capacity.
- Every plan reports the mix: committed credits and value by ticket type, plus the value of unassigned and deferred work.

## Capacity

- `available_hours = hours_capacity - leave_hours`
- `effective_budget = credit_budget * available_hours / hours_capacity` (leave shrinks hours and credit together)
- Commit while `sum(p50) <= effective_budget * (1 - tail_buffer)` and hours fit.
- Types with no accepted history are `needs_estimate`, never guessed.

## Pool

Unspent effective budget goes to a team pool. It is not a bonus and not a penalty. It moves to another person only if they have free hours and matching skills.

## Open questions

See `docs/design/` and open RFC issues.
