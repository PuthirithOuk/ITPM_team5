# Cost baseline

## 1. Reserves
| ID | Risk | P | Impact (USD) | EMV (USD) |
|---|---|---:|---:|---:|
| R1 | Spring Boot 4 learning curve | 50 % | 200 | 100 |
| R2 | WebSocket blocked by campus proxy | 30 % | 100 | 30 |
| R3 | Load test with 100 students fails | 40 % | 150 | 60 |
| R4 | VPS resized to 8 GB for the pilot | 40 % | 50 | 20 |
| R5 | A student leaves; lecturer covers | 20 % | 200 | 40 |

| Item | USD | Owner | Release |
|---|---:|---|---|
| Cost estimate (Task 2) | 4000 | project manager | the base of the baseline |
| Contingency (sum of EMV) | 250 | project manager | through the change log, up to 100 USD per request |
| **Cost baseline** | **4250** | project manager | measured by EVM (PV, EV, AC) |
| Management reserve (10 %) | 425 | sponsor | only on a written request, decided by the sponsor |
| **Project budget** | **4675** | sponsor | released in three tranches |

The contingency covers the five known risks R1 to R5 (EMV = probability x impact). The management reserve covers unknown risks and is not part of the baseline that EVM measures.

## 2. Funding tranches
| Tranche | Released at | Available from | Amount (USD) | Cumulative released |
|---|---|---|---:|---:|
| 1 | Project kick-off (plan approved) | week 1 | 2150 | 2150 |
| 2 | Sprint 2 review passed | week 7 | 1150 | 3300 |
| 3 | MVP milestone M2 reached | week 11 | 1375.0 | 4675.0 |

Tranches sum to the project budget: 2150 + 1150 + 1375.0 = 4675.

| Week | Cumulative PV | Released funding | Covered |
|---:|---:|---:|---|
| 1 | 450 | 2150 | yes |
| 2 | 840 | 2150 | yes |
| 3 | 1155 | 2150 | yes |
| 4 | 1425 | 2150 | yes |
| 5 | 1720 | 2150 | yes |
| 6 | 2110 | 2150 | yes |
| 7 | 2380 | 3300 | yes |
| 8 | 2800 | 3300 | yes |
| 9 | 3065 | 3300 | yes |
| 10 | 3275 | 3300 | yes |
| 11 | 3425 | 4675.0 | yes |
| 12 | 3625 | 4675.0 | yes |
| 13 | 3870 | 4675.0 | yes |
| 14 | 4000 | 4675.0 | yes |

Check: cumulative PV never exceeds the released funding in any of the 14 weeks.

## 3. S-curve
```mermaid
xychart-beta
  title "Cost baseline S-curve (cumulative PV, USD)"
  x-axis [1,2,3,4,5,6,7,8,9,10,11,12,13,14]
  y-axis "USD" 0 --> 5000
  bar [450,840,1155,1425,1720,2110,2380,2800,3065,3275,3425,3625,3870,4000]
  line [4250,4250,4250,4250,4250,4250,4250,4250,4250,4250,4250,4250,4250,4250]
```
The bars are the cumulative planned value from `cost-baseline.csv` and end at the cost estimate of 4000 USD. The line is the cost baseline of 4250 USD; the gap between the two is the contingency.
