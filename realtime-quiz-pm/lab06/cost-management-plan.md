# Cost management plan · Realtime Quiz

## 1. Cost categories and rates
| Resource | Kind | Rate (USD) | Unit | Basis | Source |
|---|---|---:|---|---|---|
| Student developer | Labour | 5 | hour | notional internal rate | course convention 2026-09 |
| Lecturer (PM) | Labour | 20 | hour | notional internal rate | course convention 2026-09 |
| Linode 4 GB VPS | Cash | 25 | month | billed monthly | linode.com pricing 2026-09-26 |
| Domain gicitc.com | Cash | 15 | year | renewal each October | registrar invoice 2025-10 |
| Paid tools | Cash | 45 | one-off | sponsor approved | quote 2026-09-20 |
| TLS certificate | Cash | 0 | year | free certificate | Let's Encrypt 2026-09 |
| Backups | Cash | 0 | month | declined | course convention 2026-09 |

| | Fixed | Variable |
|---|---|---|
| **Direct** | domain (15/yr); paid tools (45 one-off) | student hours (5/h); lecturer hours (20/h); VPS (25/month) |
| **Indirect** | lab room; GitHub organisation; lecturer base salary | campus Wi-Fi; electricity; shared CI minutes |

- Sunk cost at week 7: about 1,900 USD of hours and VPS bills. It cannot be recovered, so it must not decide whether to continue.
- Opportunity cost: the 576 student hours (2,880 USD) could instead build a mobile client.

## 2. Units and accuracy
- Currency: USD, whole numbers. Hours to one decimal at most.
- Accuracy classes: ROM −50/+100 %, budgetary −15/+30 %, definitive −5/+10 %.
- The Task 2 estimate is definitive, because it uses activity-level PERT hours and priced cash items.
- Assumption: rates stay unchanged for the 14 weeks.
- Exclusions: laptops (students' own), lab room, Wi-Fi, electricity and GitHub organisation (shared costs not charged to the project).