# Critical path analysis (Task 3)

## Path lengths

The network contains 14 Start-to-End paths. Lengths below use rounded `duration_days` and include relationship lags.

- **68 days:** A01 → A02 → A03 → A04 → A08 → A09 → A10 → A11 → A13 → A19 → A21 → A22
- **67 days:** A01 → A02 → A03 → A04 → A08 → A09 → A10 → A11 → A14 → A17 → A20 → A21 → A22
- **66 days:** A01 → A02 → A03 → A04 → A08 → A09 → A10 → A11 → A14 → A19 → A21 → A22
- **65 days:** A01 → A02 → A03 → A04 → A08 → A09 → A10 → A12 → A15 → A16 → A17 → A20 → A21 → A22
- **64 days:** A01 → A02 → A03 → A04 → A08 → A09 → A10 → A11 → A14 → A17 → A18 → A21 → A22
- **62 days:** A01 → A02 → A03 → A04 → A08 → A09 → A10 → A12 → A15 → A16 → A17 → A18 → A21 → A22
- **55 days:** A01 → A02 → A03 → A04 → A05 → A13 → A19 → A21 → A22
- **54 days:** A01 → A02 → A03 → A04 → A05 → A14 → A17 → A20 → A21 → A22
- **53 days:** A01 → A02 → A03 → A04 → A05 → A14 → A19 → A21 → A22
- **52 days:** A01 → A02 → A03 → A04 → A06 → A07 → A16 → A17 → A20 → A21 → A22
- **51 days:** A01 → A02 → A03 → A04 → A05 → A14 → A17 → A18 → A21 → A22
- **49 days:** A01 → A02 → A03 → A04 → A06 → A07 → A16 → A17 → A18 → A21 → A22
- **48 days:** A01 → A02 → A03 → A04 → A06 → A16 → A17 → A20 → A21 → A22
- **45 days:** A01 → A02 → A03 → A04 → A06 → A16 → A17 → A18 → A21 → A22

## Critical and near-critical paths

- **Critical path (68 days):** A01 → A02 → A03 → A04 → A08 → A09 → A10 → A11 → A13 → A19 → A21 → A22.
- **Within 3 days of critical (65–67 days):**
  - 67 days: A01 → A02 → A03 → A04 → A08 → A09 → A10 → A11 → A14 → A17 → A20 → A21 → A22
  - 66 days: A01 → A02 → A03 → A04 → A08 → A09 → A10 → A11 → A14 → A19 → A21 → A22
  - 65 days: A01 → A02 → A03 → A04 → A08 → A09 → A10 → A12 → A15 → A16 → A17 → A20 → A21 → A22

## PERT probability

Use the critical activities' PERT expected times and variances:

- Expected activity-time sum on the critical path: **63.333 days**.
- Adjust for the A10→A11 SS+8 link: A10's expected duration is 6.500 days, but A11 cannot start before day 8 after A10 starts. Add **1.500 days**.
- Add the A21→A22 FS+5 reserve: **5 days**.
- Expected project completion time, μ: **69.833 days**.
- Sum of critical-path variances: **8.2778 days²**.
- Standard deviation, σ = √variance: **2.877 days**.

| Target | Z = (target − μ) / σ | Probability |
|---|---:|---:|
| Day 70 | 0.058 | **52.3%** |
| Day 65 | -1.680 | **4.6%** |

These are normal-approximation estimates using the assignment's PERT variance method. The 5-day reserve is treated as a deterministic lag. The SS+8 relationship is also treated as a fixed start constraint; the variance sum follows the assignment's instruction to sum variances for all critical activities.

## Schedule implication

The rounded CPM finish is **day 68**, which is later than day 65. The current schedule therefore needs at least **3 days** of shortening to reach day 65. Prioritize reviewing critical-path activities with feasible compression options (for example, splitting work, adding a capable person, or reducing scope only with approval). Avoid shortening A22's 5-day reserve unless the project sponsor explicitly accepts the risk.
