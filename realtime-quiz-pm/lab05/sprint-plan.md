
### 4. `sprint-plan.md`

```markdown
# Sprint plan

Each build activity is in the sprint where it **starts** (its ES from cpm-table.csv). Points are a planning allocation per activity (relative size), 24 per sprint.

| Sprint | Weeks / dates | Goal | Activities | Points |
|--------|---------------|------|------------|--------|
| S0 | 1-2 · 28 Sep-9 Oct | Charter, plan and baseline v1.0 approved (M1); repo and CI started | A01, A02, A03 | not counted |
| S1 | 3-4 · 12-23 Oct | Schema, auth, quiz API, session design | A04 (5), A05 (9), A06 (6), A08 (4) | 24 |
| S2 | 5-6 · 26 Oct-6 Nov | Quiz editor, session registry, question open/close and timer | A07 (8), A09 (6), A10 (10) | 24 |
| S3 | 7-8 · 9-20 Nov | WebSocket client, scoring and leaderboard, results export | A11 (12), A12 (8), A15 (4) | 24 |
| S4 | 9-10 · 23 Nov-4 Dec | Host console, student play page, integration tests: MVP end to end | A13 (10), A14 (8), A16 (6) | 24 |
| S5 | 11-12 · 7-18 Dec | Hardening, user guide, load test, deployment, pilot rehearsal | A17 (6), A18 (3), A19 (6), A20 (3), A21 (6) | 24 |
| Pilot fortnight | 13-14 · 21 Dec-1 Jan | Week 13: reserve (5 d). Week 14: pilot | A22 | not counted |

Total Sprints 1-5: 5 x 24 = **120 points**. Some activities finish in the next sprint (A03 in S1, A05 in S2, A13 in S5), which is normal with 2-week sprints.

## Capacity check
4 students x 10 days x 4 h = 160 h per sprint; focus 75 % = 120 h; 5 h per point -> **24 points per sprint**. The plan uses 100 % of that capacity, and similar teams show 20 to 25 points, so there is no slack: 24 is the upper end.

## Release forecast
- Velocity 25: 120 / 25 = 4.8 -> 5 sprints -> MVP complete at the end of S5 (**week 12**, 18 Dec).
- Velocity 20: 120 / 20 = 6 sprints -> the 6th sprint is weeks 13-14 -> MVP complete in **week 14**.
- Forecast: **5 to 6 sprints, MVP complete in week 12 to 14.**

## Does the week-10 MVP milestone (M2) hold?
After 4 sprints, velocity 20 to 25 gives 80 to 100 of 120 points (67 to 83 %), so the full backlog is not done in week 10. M2 only holds as a thin end-to-end slice (host opens a question, a phone answers, the timer closes it). In the network, A11 ends 24 Nov and A14 ends 4 Dec, but **A13 (host console) ends Tue 8 Dec, 2 working days into week 11**. Decision for the team: Hold M2 in week 10 with a minimal host page demo and defer A13's final 2 days of polish to S5 (or formally move M2 to Tue 8 Dec with sponsor sign-off).
