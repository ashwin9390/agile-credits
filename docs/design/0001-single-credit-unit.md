# ADR 0001: One dollar credit as budget, plan, and outcome

Status: proposed

## Context
Token counts shift with model, caching, and prompting style, so they are a poor planning unit. Story points are subjective and unrelated to AI spend.

## Decision
Use USD credit as one ledger unit that reads as budget (input), forecast (p50/p85 by ticket type), and outcome (credits per accepted outcome).

## Consequences
- Finance and engineering share one number.
- Spend is not effort: a hard problem solved by thinking costs little. Mitigated by tracking `human_hours` alongside credit.
- Price changes alter the meaning of the unit. Mitigated by per-sprint recalibration.

## Open
Is a single unit enough, or do we need two separate numbers (capacity in hours, budget in dollars)? Decide with pilot data.
