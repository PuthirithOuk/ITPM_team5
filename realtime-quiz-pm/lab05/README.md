# Lab-05: Activity list, network, critical path and Gantt

## Files
| File | Description |
|------|-------------|
| activity-list.csv | 22 activities with predecessors, relationships, lags, owners |
| milestones.csv | M1 to M4 with observable criteria |
| estimates.csv | Three-point estimates, PERT E, sigma, variance, duration, effort |
| network.md | Precedence network (Mermaid) |
| cpm-table.csv | Forward and backward pass, total and free float |
| critical-path.md | All paths, critical path, probability of finishing on time |
| gantt.md | Mermaid Gantt fallback (ProjectLibre `schedule.pod` not used) |
| gantt.png / histogram-*.png | Not exported in this submission (Mermaid fallback used) |
| levelling-notes.md | Over-allocations and levelling decisions |
| sprint-plan.md | Sprints 0 to 5 and the pilot fortnight, 120 points, release forecast |
| burnup.md | Release burnup chart and descoping decision |
| baseline.csv | Schedule baseline v1.0 (dates per activity) |
| variance-report.md | Variance report at 20 Nov 2026 with forecast and proposal |
| schedule-management-plan.md | Schedule management plan |

## Inputs reused
| Input | From | Version |
|-------|------|---------|
| WBS (16 work packages) | lab04/wbs.csv | v1.1 (tag scope-v1.1) |
| Life cycle (hybrid, 2-week sprints, gates) | lab03/life-cycle-decision.md | v1.0 |

## Change log
| Date | Version | Change |
|------|---------|--------|
| 2026-12-22 | v1.0 | Schedule baseline v1.0 added; A05 reassigned to S3 (14 d) when levelling; MVP milestone moved to week 10; reserve of 5 days before the pilot |
