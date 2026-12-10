# Threat model: gaming, surveillance, misuse

| risk | example | mitigation |
|---|---|---|
| Burning credit | Spend to look busy | Unspent credit is never penalized; judge on credits per *accepted* outcome |
| Avoiding AI | Hoarding credit to look efficient | Report cost and quality together; no per-person spend rankings |
| Rework hiding | Close and reopen as a new ticket | Reopen inside the rework window adds to the original |
| Surveillance | Per-engineer spend used for performance reviews | Team-level reporting by default; per-person views opt-in and out of scope for reviews |
| Stale calibration | Model prices fall, capacity inflates silently | Recalibrate every sprint; track price changes |
| Cheap-ticket bias | Teams or planners favor low-cost tickets over high-value complex work | Priority set by product by value before credit allocation; `value_per_credit`; strict priority in the planner; mix report shows skipped value |
| Value-score gaming | Whoever scores value inflates it | Product owns scores; review them in retros; compare to realized impact |
| Review blind spot | Dollars ignore human review time | Keep `human_hours` and review wait time as separate fields |
| Bad attribution | Shared agent runs charged to the wrong ticket | Tag at source; flag unattributed spend |
| Data sensitivity | Ledger reveals work patterns | Store IDs, not code or prompts; access control on the ledger |
