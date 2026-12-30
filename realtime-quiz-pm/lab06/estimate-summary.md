# Estimate summary · Realtime Quiz

## Roll-up by WBS element

| WBS | Element                       |         Hours |        Cost USD |           Share |
| --- | ----------------------------- | ------------: | --------------: | --------------: |
| 1.1 | Project management            |            68 |             940 |          23.5 % |
| 1.2 | Setup, data and accounts      |            92 |             460 |          11.5 % |
| 1.3 | Quiz authoring                |            88 |             440 |          11.0 % |
| 1.4 | Live session                  |           180 |             900 |          22.5 % |
| 1.5 | Scoring and results           |            68 |             340 |           8.5 % |
| 1.6 | Testing, deployment and pilot |           128 |             760 |          19.0 % |
| NL  | Non-labour                    |             0 |             160 |           4.0 % |
|     | **Total**               | **624** | **4,000** | **100 %** |

## Parametric cross-check

120 story points (lab default) × 6 h × 5 USD = 3,600 USD. The range at 5.4 to 6.8 h per point is 3,240 to 4,080 USD.

Bottom-up labour is 3,840 USD, 240 USD (6.7 %) above the parametric figure and inside the range. Bottom-up includes 960 USD of lecturer time priced at 20 USD/h, while the parametric figure uses the student rate. Student labour alone is 2,880 USD, 20 % below the parametric figure.

## Basis of estimate

- Activities, work packages and owners: Lab-05 activity-list.csv (A01 to A22).
- **Hours and weeks for A01 to A22 are assumed.** The activity list has no PERT hours or weeks, and the supplied schedule.pod holds only A05 and A08 to A10. Its dates and durations were not used.
- Student hours total 576, matching the lab reference, including 28 h of stand-ups.
- Lecturer hours total 48: 28 h supervision (the lab reference) plus 20 h for PM-owned activities A01, A02, A21 and A22.
- WBS element names are assumed from the activities in each work package.
- Rates and cash prices: rates.csv.
- Exclusions: laptops and shared indirect costs. Activity estimates contain no contingency.
- Accuracy: budgetary (−15/+30 %), 3,400 to 5,200 USD.


## Cost categories and rates

| Resource          | Kind   | Rate (USD) | Unit    | Basis                  | Source                        |
| ----------------- | ------ | ---------: | ------- | ---------------------- | ----------------------------- |
| Student developer | Labour |          5 | hour    | notional internal rate | course convention 2026-09     |
| Lecturer (PM)     | Labour |         20 | hour    | notional internal rate | course convention 2026-09     |
| Linode 4 GB VPS   | Cash   |         25 | month   | billed monthly         | linode.com pricing 2026-09-26 |
| Domain gicitc.com | Cash   |         15 | year    | renewal each October   | registrar invoice 2025-10     |
| Paid tools        | Cash   |         45 | one-off | sponsor approved       | quote 2026-09-20              |
| TLS certificate   | Cash   |          0 | year    | Let's Encrypt          | project decision              |
| Backups           | Cash   |          0 | month   | declined               | project decision              |

|                    | Fixed                                                 | Variable                                                   |
| ------------------ | ----------------------------------------------------- | ---------------------------------------------------------- |
| **Direct**   | domain 15; paid tools 45                              | student hours × 5; lecturer hours × 20; VPS 25 × months |
| **Indirect** | lab room; GitHub organisation; lecturer's base salary | campus Wi-Fi; electricity; shared CI minutes               |

- Sunk cost at week 7: about 1,980 USD of actual cost (reference data). It is already spent, so it must not decide whether to continue.
- Opportunity cost: 576 student hours (2,880 USD at 5 USD/h) could instead build another product, such as a mobile client.

## Units and accuracy

- USD in whole numbers; hours to one decimal.
- ROM −50/+100 %; budgetary −15/+30 %; definitive −5/+10 %.
- The Task 2 estimate is definitive because activities, PERT hours and prices exist.
- Excluded: laptops; indirect costs (lab room, Wi-Fi, electricity, GitHub organisation), because the project does not pay for or control them.

## Estimating approach

| Method                                   | Use                                                          | Accuracy   |
| ---------------------------------------- | ------------------------------------------------------------ | ---------- |
| Analogous / early estimate               | Charter budget (Lab-01)                                      | ROM        |
| Three-point (PERT), E = (O + 4M + P) / 6 | Activity hours                                               | Definitive |
| Bottom-up                                | Activity cost = hours × rate + cash items, rolled up by WBS | Definitive |
| Parametric                               | Cross-check: story points × 6 h × 5 USD                    | Budgetary  |

## Baseline and reserves

| Item                      |   USD | Owner and release          |
| ------------------------- | ----: | -------------------------- |
| Cost estimate             | 3,600 | PM                         |
| Contingency               |   250 | PM, through the change log |
| Cost baseline             | 3,850 | CCB approves changes       |
| Management reserve (10 %) |   385 | Sponsor, on request        |
| Project budget            | 4,235 | Sponsor                    |

| Tranche | Released | Amount | Total released | Condition                       |
| ------- | -------- | -----: | -------------: | ------------------------------- |
| 1       | Week 0   |  1,500 |          1,500 | Kick-off                        |
| 2       | Week 5   |  1,500 |          3,000 | Start of live-session milestone |
| 3       | Week 11  |  1,235 |          4,235 | Load test passed                |

Before committing these dates, check the cumulative PV in cost-baseline.csv: it must not exceed the total released in any week (at most 1,500 before week 5, 3,000 before week 11).

## Measurement and reporting

| WBS element               | EV rule                        |
| ------------------------- | ------------------------------ |
| 1 Project management      | Level of effort (EV = PV)      |
| 2 Setup and CI            | 0/100                          |
| 3 Accounts and security   | 0/100                          |
| 4 Quiz authoring          | 50/50                          |
| 5 Live session core       | 50/50                          |
| 6 Scoring and leaderboard | Percent of test suites green   |
| 7 Analytics and export    | Weighted milestones, 4 × 25 % |
| 8, 9, 10                  | 0/100                          |
| 11 Non-labour             | Earned when paid               |

The PM reports weekly to the sponsor and the team: PV, EV, AC, SV, CV, SPI, CPI and EAC.
Thresholds for SPI and CPI: green ≥ 0.95; amber 0.85 to below 0.95; red below 0.85. A red result needs a written recovery action within one week.

## Change control

- The PM approves changes up to 100 USD from contingency.
- Larger amounts, and any baseline change, go to the CCB (sponsor and PM).
- Every request gets a cost, schedule and scope estimate and a change-log entry.
