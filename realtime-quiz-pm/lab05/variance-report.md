# Schedule variance report

Status date: Fri 20 Nov 2026 (end of week 8)
Baseline: v1.0 (M1, 9 Oct 2026), unchanged (see baseline.csv)
Variance = baseline finish - actual or forecast finish, in working days (negative = late).

| id | Activity | Baseline finish | Actual / forecast | Var | Status | Cause |
|----|----------|-----------------|-------------------|-----|--------|-------|
| A05 | Register, login and JWT | 2026-11-10 | 2026-11-06 actual | +2 | done | finished early |
| A10 | Question open/close and timer | 2026-11-11 | 2026-11-17 actual | -4 | done | timer race conditions |
| A11 | WebSocket client library | 2026-11-24 | 2026-11-27 forecast | -3 | active | S3 ill 3 days in week 8 |
| A12 | Scoring and leaderboard | 2026-11-19 | 2026-11-25 forecast | -4 | active | starts after A10 (FS) |
| A15 | Results and CSV export | 2026-11-25 | 2026-12-01 forecast | -4 | not started | follows A12 |
| A16 | Integration tests | 2026-12-02 | 2026-12-08 forecast | -4 | not started | follows A15 |
| A13 | Host console page | 2026-12-08 | 2026-12-11 forecast | -3 | not started | waits for A11 |
| A14 | Student play page | 2026-12-04 | 2026-12-09 forecast | -3 | not started | waits for A11 |
| A17 | Fix defects and harden | 2026-12-09 | 2026-12-14 forecast | -3 | not started | waits for A14 |
| A18 | User guide and pilot script | 2026-12-09 | 2026-12-14 forecast | -3 | not started | FF with A17 |
| A19 | Load test, 100 students | 2026-12-15 | 2026-12-18 forecast | -3 | not started | waits for A13 |
| A20 | Deploy on the VPS | 2026-12-14 | 2026-12-17 forecast | -3 | not started | follows A17 |
| A21 | Rehearse the pilot | 2026-12-18 | 2026-12-23 forecast | -3 | not started | waits for A19 |
| A22 | Run the pilot | 2026-12-30 | 2027-01-04 if the lag stays 5 d | -3 | not started | follows A21 + 5 d |

## Net effect on the critical path
A10 (-4) and A11 (-3) are **partly in parallel**. A11 starts on A10's *start* (SS+8), so A10's late finish does not move A11. A10's 4 days only push the non-critical chain A12 - A15 - A16 (float 3 d), and alone they would cost 1 day at A17. A11 (-3) drives A13, A19, A21 and the pilot. The net effect at the merge point A17 is **-3 d, not -7 d**.

Critical path forecast: **63 d** to the end of A21 (baseline 60 d). M2 forecast: Fri 11 Dec (A13) instead of Tue 8 Dec.

## Reserve and probability
Reserve: 5 d, **3 used** if the proposal is approved, **2 left**. If it is not used (lag stays 5 d), the pilot ends Mon 4 Jan 2027, outside week 14.

Remaining critical work: A11 (in progress), A13, A19, A21, A22. Sum of variances = 1.00 + 0.69 + 1.78 + 0.69 + 0.25 = 4.41, sigma = 2.10 d. Forecast A11 ends on day 45.
- Reserve used (2 d left): E = 45 + 10.17 + 5.00 + 2.83 + 2 + 3.17 = 68.2; Z = (70 - 68.2) / 2.10 = 0.87 -> **P(pilot by 1 Jan) = 81 %**.
- Reserve not used (5 d lag): E = 71.2; Z = (70 - 71.2) / 2.10 = -0.56 -> **29 %**.

## Escalation
A10 (-4 d) and A11 (-3 d) are critical and exceed the 2-day threshold of the schedule management plan: escalate to the sponsor within one week.

## Proposal (decision needed by Mon 23 Nov 2026)
**Use 3 of the 5 reserve days** (change the FS+5 lag before the pilot to FS+2). The pilot stays Mon 28 to Wed 30 Dec; 2 reserve days remain; no change to scope or cost. Contingency if A11 slips again by more than 2 d: drop the media stories from A19's test scope, or request a re-baseline with sponsor approval.
