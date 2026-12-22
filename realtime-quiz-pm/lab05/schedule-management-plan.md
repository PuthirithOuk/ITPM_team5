# Schedule management plan: Realtime Quiz

Version 1.0 · owner: project manager (lecturer) · approved by the sponsor (Head of the IT department)

## 1. Scheduling method
Hybrid, as decided in Lab-03: the critical path method (CPM) for the predecessor logic and the milestones, and 2-week sprints inside the build with a velocity-based forecast. Milestones: M1 Plan approved (week 2), M2 MVP session runs end to end (week 10), M3 Ready for pilot (week 13), M4 Pilot done (week 14).

## 2. Tool and file
Mermaid Gantt fallback (`lab05/gantt.md`) used in place of ProjectLibre `schedule.pod` for this submission; exports/records: `baseline.csv`, `levelling-notes.md`. Everything is versioned in the project Git repository, one commit per change.

## 3. Units and calendar
All durations are in working days of one person at 100 %. Calendar: Monday to Friday, 8 h per day, 14 weeks, 70 working days. Week 1 starts Monday 28 September 2026 and the pilot is in week 14 (28 December to 1 January). No institute holidays were excluded in this baseline.

## 4. Estimating approach
Three-point estimates (optimistic, most likely, pessimistic) for every activity. Each owner writes the most likely value alone, then the team agrees on the optimistic and pessimistic values. Expected duration E = (O + 4M + P) / 6 and sigma = (P - O) / 6. For new technology (STOMP, JWT) P is at least 1.5 times M. Each activity is between 8 and 80 hours (8/80 rule).

## 5. Reserve policy
A single visible schedule reserve of 5 working days sits before the pilot (FS+5 lag, owned by the project manager). It was sized from the PERT sigma of the critical path (about 3 days) plus a margin for the external VPS dependency. There is no padding inside the activity estimates. Using the reserve needs a decision by the project manager and a note in the weekly status.

## 6. Control thresholds
- A variance of more than 2 working days on a critical-path activity is escalated to the sponsor within one week.
- A variance of more than 5 days on any activity, or any forecast that puts the pilot after Friday 1 January, needs a re-planning proposal (use the reserve, fast-track, crash, or change scope) with a decision date.
- A velocity below 20 points in two sprints in a row triggers a scope review.

## 7. Reporting cadence
A weekly status every Friday with the status date, the percent complete per active activity, the variance against the baseline, the forecast finish of the critical path and the reserve left. At the end of each sprint: the velocity and the burnup chart.

## 8. Changing the baseline
The baseline is changed only through a change request under the integrated change control of Lab-04: written request, impact on schedule, cost and scope, approval by the sponsor, then a new version of `baseline.csv` and a new baseline in the schedule file. The old baseline is kept in Git. A slip is never hidden by editing the baseline.
