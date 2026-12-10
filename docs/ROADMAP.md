# Roadmap

## Priority order

1. **Instrument:** attribute AI spend to tickets; define ticket types and "accepted".
2. **Ticket readiness check:** flag vague tickets, missing acceptance criteria, duplicates, hidden dependencies; auto-suggest splits for oversized tickets.
3. **Credits-per-outcome tracking** by ticket type (this repo's ledger).
4. **Review-bottleneck metrics:** review wait time as its own number; AI pre-review (tests, lint, security, change summary).
5. **Early warning:** alert when a ticket passes its p85 cost without progress; flag scope drift.
6. **Routing:** skill tags, WIP limits, AI-first / human-first / pair mode by ticket type.
7. **Data-driven ceremonies:** standup digests from commits and tickets; retros from metrics.

## 4-week shadow-mode pilot

Run next to the current process. Do not change how the team plans yet.

**Week 1: Instrument**
- Pick 3-5 ticket types and write the "accepted" definition.
- Product owner scores the business value of each ticket and fixes backlog order before planning.
- Tag AI spend per ticket (API keys, project tags, or agent logs).
- Backfill 1-3 months of history if available.

**Week 2: Calibrate**
- Build cost profiles per type (`agile-credits profile`).
- Check stability: is p85/p50 reasonable? Which types are too noisy to forecast?
- Add the manual ticket readiness checklist to refinement.

**Week 3: Shadow sprint**
- Produce a credit-based plan beside the story-point plan (`agile-credits plan`).
- Simulate a leave scenario and pool movement.
- Record review wait time and rework rate.

**Week 4: Evaluate and publish**
- Compare forecast error: credit plan vs. story-point plan.
- Retro with the team on gaming, fairness, and usefulness.
- Publish the write-up including negative results.

## Success criteria (decide before starting)

- Credit forecast error is no worse than story points, and better for at least some ticket types.
- Credits per outcome is stable within a type (agree a threshold up front).
- The ticket mix does not drift toward cheap work: high-value, high-cost types keep their share of committed credits.
- The team does not report gaming or surveillance concerns.

## Kill criteria

- Spend is unrelated to effort for most types.
- Attribution of AI spend to tickets is too unreliable.
- Team-level reporting is not enough and the data is being used against individuals.
