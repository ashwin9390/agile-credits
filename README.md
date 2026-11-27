# agile-credits

**Credit-based capacity planning for AI-assisted engineering teams.** Pre-alpha. Designed in public.

> Status: this is a hypothesis, not a validated method. Nothing here is proven yet. The first goal is to find out, with data, whether AI spend per accepted outcome is stable enough to plan with.

## The problem

Story points and velocity were built for teams where humans write all the code. When AI agents write much of it, estimates drift, review becomes the bottleneck, and AI spend has no connection to the plan.

## The idea

One dollar-denominated **credit** ledger with three linked readings:

1. **Budget (input):** each engineer gets $X of AI credit per sprint. It caps spend.
2. **Plan (forecast):** each ticket type has an expected cost (p50 / p85) learned from history. Fill the sprint up to the budget, minus a tail buffer.
3. **Outcome (result):** credit only counts as delivered when a ticket is accepted (merged, tests pass, acceptance criteria met). Rejected work and rework count as waste.

Core metric: **credits per accepted outcome, by ticket type.**

Unspent credit goes into a team pool and is never penalized. Leave reduces hours and credit together; credit is not transferable capacity.

## Quickstart

```bash
pip install -e ".[dev]"
pytest
agile-credits profile examples/history.csv
agile-credits plan examples/history.csv examples/backlog.csv examples/team.csv
```

Run it in **shadow mode** next to your current estimates for 2-3 sprints before trusting it. See [docs/ROADMAP.md](docs/ROADMAP.md).

## Docs

- [SPEC.md](docs/SPEC.md): ledger fields, formulas, definitions
- [ROADMAP.md](docs/ROADMAP.md): priorities and the 4-week pilot
- [THREAT_MODEL.md](docs/THREAT_MODEL.md): gaming, surveillance, and misuse risks
- [docs/design/](docs/design/): numbered decision records (ADRs)

## Design in public

Every significant decision is an ADR in `docs/design/`. Open an RFC issue before changing the spec. Disagreement and negative results are welcome and will be published.

## Maintainers

- **Author:** Ashwin H — [@ashwin9390](https://github.com/ashwin9390)
- **License:** [Apache License 2.0](LICENSE)
- **GitHub:** [agile-credits](https://github.com/ashwin9390/agile-credits)
