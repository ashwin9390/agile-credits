from __future__ import annotations

import argparse
import csv
import sys

from .ledger import cost_profiles
from .models import BacklogItem, Engineer, Ticket
from .planner import plan_sprint


def _bool(v: str) -> bool:
    return v.strip().lower() in {"1", "true", "yes", "y"}


def load_history(path: str) -> list[Ticket]:
    with open(path, newline="") as f:
        return [
            Ticket(
                id=r["id"],
                type=r["type"],
                credits=float(r["credits"]),
                human_hours=float(r.get("human_hours") or 0),
                accepted=_bool(r.get("accepted", "true")),
                rework_credits=float(r.get("rework_credits") or 0),
            )
            for r in csv.DictReader(f)
        ]


def load_backlog(path: str) -> list[BacklogItem]:
    with open(path, newline="") as f:
        return [
            BacklogItem(id=r["id"], type=r["type"], skill=(r.get("skill") or None))
            for r in csv.DictReader(f)
        ]


def load_team(path: str) -> list[Engineer]:
    with open(path, newline="") as f:
        return [
            Engineer(
                name=r["name"],
                credit_budget=float(r["credit_budget"]),
                hours_capacity=float(r["hours_capacity"]),
                leave_hours=float(r.get("leave_hours") or 0),
                skills={s for s in (r.get("skills") or "").split(";") if s},
            )
            for r in csv.DictReader(f)
        ]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="agile-credits")
    sub = p.add_subparsers(dest="cmd", required=True)

    pp = sub.add_parser("profile", help="cost profile per ticket type")
    pp.add_argument("history")

    pl = sub.add_parser("plan", help="shadow-mode sprint plan")
    pl.add_argument("history")
    pl.add_argument("backlog")
    pl.add_argument("team")
    pl.add_argument("--tail-buffer", type=float, default=0.2)

    args = p.parse_args(argv)
    profiles = cost_profiles(load_history(args.history))

    if args.cmd == "profile":
        print(f"{'type':<12}{'n_ok':>5}{'n_rej':>6}{'p50':>9}{'p85':>9}{'$/outcome':>11}")
        for pr in sorted(profiles.values(), key=lambda x: x.ticket_type):
            print(
                f"{pr.ticket_type:<12}{pr.n_accepted:>5}{pr.n_rejected:>6}"
                f"{pr.p50:>9.2f}{pr.p85:>9.2f}{pr.credits_per_outcome:>11.2f}"
            )
        return 0

    plan = plan_sprint(
        load_backlog(args.backlog), load_team(args.team), profiles, args.tail_buffer
    )
    for name, ids in plan.assigned.items():
        print(f"{name}: {', '.join(ids) or '-'}  (${plan.committed_credits[name]:.2f})")
    print(f"unassigned: {', '.join(plan.unassigned) or '-'}")
    print(f"needs estimate: {', '.join(plan.needs_estimate) or '-'}")
    print(f"pool (unspent, not penalized): ${plan.pool:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
