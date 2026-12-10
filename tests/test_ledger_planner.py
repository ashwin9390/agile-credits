from agile_credits.ledger import cost_profiles, percentile
from agile_credits.models import BacklogItem, Engineer, Ticket
from agile_credits.planner import plan_sprint


def test_percentile_interpolates():
    assert percentile([1, 2, 3, 4], 50) == 2.5
    assert percentile([5], 85) == 5


def test_rework_counts_and_rejected_is_waste():
    hist = [
        Ticket("a", "bug", 10, 1, True, rework_credits=5),
        Ticket("b", "bug", 10, 1, True),
        Ticket("c", "bug", 20, 2, False),
    ]
    p = cost_profiles(hist)["bug"]
    assert p.n_accepted == 2 and p.n_rejected == 1
    assert p.p50 == 12.5  # accepted costs: 15, 10
    assert p.credits_per_outcome == (15 + 10 + 20) / 2


def test_type_without_outcomes_is_not_forecast():
    assert "x" not in cost_profiles([Ticket("a", "x", 10, 1, False)])


def test_leave_reduces_budget_and_hours_together():
    e = Engineer("e", credit_budget=1000, hours_capacity=60, leave_hours=30)
    assert e.available_hours == 30 and e.effective_budget == 500


def test_skill_routing_and_needs_estimate():
    prof = cost_profiles(
        [Ticket("a", "feat", 100, 5), Ticket("b", "feat", 100, 5)]
    )
    team = [
        Engineer("be", 1000, 60, skills={"backend"}),
        Engineer("fe", 1000, 60, skills={"frontend"}),
    ]
    plan = plan_sprint(
        [BacklogItem("1", "feat", "frontend"), BacklogItem("2", "unknown")],
        team,
        prof,
    )
    assert plan.assigned["fe"] == ["1"]
    assert plan.needs_estimate == ["2"]


def test_tail_buffer_leaves_pool():
    prof = cost_profiles([Ticket("a", "t", 400, 1)])
    team = [Engineer("e", 1000, 60)]
    backlog = [BacklogItem(str(i), "t") for i in range(3)]
    plan = plan_sprint(backlog, team, prof, tail_buffer=0.2)
    assert plan.assigned["e"] == ["0", "1"]  # 800 <= 1000*0.8
    assert plan.unassigned == ["2"]
    assert plan.pool == 200


def test_value_per_credit_counts_waste():
    hist = [
        Ticket("a", "bug", 10, 1, True, value=5),
        Ticket("b", "bug", 10, 1, False, value=5),  # rejected: spend counts, value does not
    ]
    assert cost_profiles(hist)["bug"].value_per_credit == 5 / 20


def test_strict_priority_stops_cheap_tickets_displacing_expensive_ones():
    prof = cost_profiles([Ticket("a", "big", 700, 1, value=9), Ticket("b", "small", 100, 1, value=1)])
    team = [Engineer("e", 1000, 60)]
    backlog = [
        BacklogItem("1", "big", value=9),
        BacklogItem("2", "big", value=9),   # does not fit
        BacklogItem("3", "small", value=1),  # would fit, but must not jump the queue
    ]
    strict = plan_sprint(backlog, team, prof)
    assert strict.assigned["e"] == ["1"]
    assert strict.unassigned == ["2"] and strict.deferred == ["3"]
    assert strict.skipped_value == 10
    loose = plan_sprint(backlog, team, prof, strict_priority=False)
    assert loose.assigned["e"] == ["1", "3"]


def test_mix_report_shares():
    prof = cost_profiles([Ticket("a", "t", 100, 1), Ticket("b", "u", 300, 1)])
    plan = plan_sprint(
        [BacklogItem("1", "t", value=2), BacklogItem("2", "u", value=7)],
        [Engineer("e", 2000, 60)],
        prof,
    )
    assert plan.mix["t"].credits == 100 and plan.mix["u"].value == 7
