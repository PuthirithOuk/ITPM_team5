# Task 4 — Earned value at two status dates

## Basis and assumptions

- **BAC = $4,000**, from the supplied `estimate.csv` total (Task 2). The `estimate-summary.md` in this folder contains an older conflicting $3,600 figure; this report follows the detailed estimate CSV and the Task 4 instruction to use the Task 2 total.
- **PV** is the cumulative PV row from `cost-baseline.csv`: Week 4 = $1,425; Week 8 = $2,800. The baseline document identifies $4,250 as the cost baseline including $250 contingency; the weekly PV curve itself ends at the $4,000 estimate.
- **EV and AC trend inputs** use the exact cumulative weekly totals supplied in the Task 4 instructions. The Week 8 element-level EV work-up totals $1,980, while the supplied cumulative trend total is $2,000. The $20 difference is disclosed in `ev-detail`; the instructed $2,000 is retained in `evm.csv` so the trend and status report follow the lab data.
- EAC formula 2 (BAC/CPI) is the selected forecast. EAC formula 1 assumes remaining work follows the original budget; formula 3 assumes both cost and schedule inefficiency continue. ETC = EAC formula 2 − AC; TCPI is shown against both BAC and the selected EAC.

## Status report — Week 4

| Measure | Week 4 | Threshold | Status |
|---|---:|---|---|
| BAC | $4,000 | — | — |
| PV · EV · AC | $1,425 · $885 · $985 | — | — |
| SV · CV | $-540 · $-100 | ≥ $0 | red · red |
| SPI · CPI | 0.62 · 0.90 | green ≥ 0.95; amber 0.85–0.95; red < 0.85 | red · amber |
| EAC (1 · 2 · 3) | $4,100 · $4,452 · $6,567 | ≤ $4,250 cost baseline | green · red · red |
| ETC (formula 2) · VAC | $3,467 · $-452 | — | — |
| TCPI to BAC · to EAC | 1.03 · 0.90 | ≤ CPI + 0.10 | red · green |

At Week 4, the project has earned $885 of work against $1,425 planned and spent $985. The negative SV of $-540 and SPI of 0.62 mean the project is behind schedule; the negative CV of $-100 and CPI of 0.90 mean it is spending more than the value earned. WBS 4 Quiz authoring is only started, so it has earned half of its $480 budget ($240) after 60 student hours costing $300. WBS 5 Live session core has not started, while WBS 2 and 3 are complete but cost $400 against $360 earned. These unfinished/over-cost work packages explain the early schedule and cost pressure.

The three EAC methods give a forecast range of $4,100 to $6,567; formula 2 gives $4,452, which I use because CPI has deteriorated from 1.00 in Week 1 to 0.90 by Week 4 and is a direct cost-efficiency forecast. The estimate is already above the $4,250 cost baseline. I recommend the PM and technical lead prepare a recovery plan for the delayed Live session core and review Quiz authoring effort, then take a scope/schedule trade-off to the Change Control Board by the end of Week 5.

## Status report — Week 8

| Measure | Week 8 | Threshold | Status |
|---|---:|---|---|
| BAC | $4,000 | — | — |
| PV · EV · AC | $2,800 · $2,000 · $2,300 | — | — |
| SV · CV | $-800 · $-300 | ≥ $0 | red · red |
| SPI · CPI | 0.71 · 0.87 | green ≥ 0.95; amber 0.85–0.95; red < 0.85 | red · amber |
| EAC (1 · 2 · 3) | $4,300 · $4,600 · $5,520 | ≤ $4,250 cost baseline | red · red · red |
| ETC (formula 2) · VAC | $2,300 · $-600 | — | — |
| TCPI to BAC · to EAC | 1.18 · 0.87 | ≤ CPI + 0.10 | red · green |

At Week 8, the project has earned $2,000 against $2,800 planned and spent $2,300. SV is $-800 and SPI is 0.71, so delivery is still behind plan; CV is $-300 and CPI is 0.87, so cost efficiency remains below target. WBS 5 Live session core is the main cause: it has consumed 96 student hours costing $480 against a $600 budget, but the 50/50 rule awards only half its budget ($300) because it has only started. WBS 6 has only 3 of 4 test suites green (75%), WBS 7 has completed 2 of 4 milestones (50%), and WBS 8–10 have not started. The detailed element EV is $1,980; the supplied cumulative trend EV of $2,000 is retained as instructed, with the $20 difference disclosed.

The EAC methods give a forecast range of $4,300 to $5,520; formula 2 gives $4,600 and is the selected forecast because CPI has generally declined from 1.00 in Week 1 to 0.87 by Week 8 (with only a slight Week 8 uptick), indicating persistent cost-efficiency pressure. This exceeds the $4,250 cost baseline by $350. I recommend that the PM and technical lead present a scope trade-off for the Live session core (including whether to defer lower-priority features) and a recovery estimate to the CCB, with a decision no later than the end of Week 9.

## SPI and CPI trend (Weeks 1–8)

The two lines are SPI first and CPI second; values are calculated from the PV, EV and AC columns in `evm.csv`.

```mermaid
xychart-beta
    title "Realtime Quiz — SPI and CPI (Weeks 1–8)"
    x-axis "Week" [1, 2, 3, 4, 5, 6, 7, 8]
    y-axis "Index" 0 --> 1.1
    line [1.00, 0.45, 0.55, 0.62, 0.68, 0.69, 0.72, 0.71]
    line [1.00, 0.96, 0.92, 0.90, 0.89, 0.88, 0.87, 0.87]
```

## Formula notes

- SV = EV − PV; CV = EV − AC; SPI = EV / PV; CPI = EV / AC.
- EAC 1 = AC + (BAC − EV); EAC 2 = BAC / CPI; EAC 3 = AC + (BAC − EV) / (CPI × SPI).
- ETC = selected EAC − AC; VAC = BAC − selected EAC.
- TCPI to BAC = (BAC − EV) / (BAC − AC); TCPI to EAC = (BAC − EV) / (selected EAC − AC).
- Status colours use the brief’s index bands: green ≥ 0.95, amber 0.85–0.95, red < 0.85. Negative SV/CV are red against the ≥ 0 threshold. For TCPI, a value above CPI + 0.10 is red; values at or below it are green.
