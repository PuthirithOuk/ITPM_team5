# Lab-06 · Cost estimates, cost baseline and earned value

Lab-06 develops the project cost estimate, funding baseline, earned value reports and week-9 recovery decision for the Realtime Quiz project.

## Summary

| Item | Value |
|---|---:|
| Bottom-up cost estimate | **4,000 USD** |
| Estimated labour and cash | 624 hours; 3,840 USD labour + 160 USD non-labour |
| Known-risk contingency | **250 USD** |
| Cost baseline | **4,250 USD** |
| Management reserve | **425 USD** |
| Project budget | **4,675 USD** |
| Recovery budget request in CR-09 | **4,235 USD** |
| Budgetary estimate range | 3,400 to 5,200 USD |

The 4,250 USD cost baseline and 4,675 USD project budget in the baseline work do not use the later recovery scenario verbatim. The week-9 challenge in [CR-09.md](CR-09.md) proposes a revised 4,235 USD total budget after contingency and reserve use. The PM and CCB must treat CR-09 as the decision record for the recovery baseline.

## Deliverables

| File | Description |
|---|---|
| [estimate.csv](estimate.csv) | Bottom-up activity estimate: 624 hours, 3,840 USD labour and 160 USD non-labour |
| [rates.csv](rates.csv) | Student, lecturer and cash-resource rates |
| [estimate-summary.md](estimate-summary.md) | WBS roll-up, parametric cross-check and estimating assumptions |
| [cost-baseline.csv](cost-baseline.csv) | Planned value for activities and non-labour items across weeks 1–14 |
| [cost-baseline.xlsx](cost-baseline.xlsx) | Spreadsheet version of the cost baseline |
| [baseline.md](baseline.md) | Known-risk reserves, funding tranches and S-curve |
| [reserves.csv](reserves.csv) | Risk probabilities, impacts and contingency calculations |
| [s-curve.png.png](s-curve.png.png) | Exported cumulative planned-value S-curve |
| [make_baseline.py](make_baseline.py) | Generator for the cost baseline, reserves and baseline document |
| [evm.csv](evm.csv) | Earned value trend for weeks 1–8 |
| [evm-week9-row.csv](evm-week9-row.csv) | Week-9 PV, EV and AC data |
| [evm-status.md](evm-status.md) | Week-4 and week-8 EVM analysis, forecasts and status bands |
| [lab06-tco.xlsx](lab06-tco.xlsx) | Build-versus-SaaS TCO, sensitivity, payback and NPV calculations |
| [tco-business-case.md](tco-business-case.md) | Three-year build-versus-SaaS business case |
| [recovery-options.md](recovery-options.md) | Week-9 recovery choices, EVM calculations and recommendation |
| [CR-09.md](CR-09.md) | Proposed scope reduction, reserve release and revised baseline |
| [sponsor-briefing.md](sponsor-briefing.md) | One-page week-9 decision briefing |

## Inputs reused

| Input | Status |
|---|---|
| [lab05/activity-list.csv](../lab05/activity-list.csv) | Reused for activities A01–A22 |
| [lab05/baseline.csv](../lab05/baseline.csv) | Reused as scheduling context for the 14-week plan |
| Lab-04 WBS | No `lab04/` folder or WBS file is present in this workspace; the WBS codes in [estimate.csv](estimate.csv) are the source used for the Lab-06 roll-up |

The Lab-06 work assumes 624 hours and 4,000 USD from [estimate.csv](estimate.csv). Those totals do not originate from a PERT estimate; Lab-05's activity list supplied no PERT hours for A01–A22.

## Cost baseline

[baseline.md](baseline.md) defines:

- a 4,000 USD cost estimate;
- 250 USD contingency for R1–R5;
- a 4,250 USD cost baseline;
- a 425 USD management reserve;
- a 4,675 USD project budget.

The funding tranches are 2,150 USD in week 1, 1,150 USD in week 7 and 1,375 USD in week 11. Cumulative PV remains below the released funding in every week. The S-curve in [s-curve.png.png](s-curve.png.png) compares cumulative PV with the 4,250 USD baseline.

## Earned value status

The Week 4 and Week 8 analyses in [evm-status.md](evm-status.md) use BAC = 4,000 USD. Key results:

| Status date | PV | EV | AC | SV | CV | SPI | CPI | Forecast EAC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Week 4 | 1,425 USD | 885 USD | 985 USD | -540 USD | -100 USD | 0.62 | 0.90 | 4,452 USD |
| Week 8 | 2,800 USD | 2,000 USD | 2,300 USD | -800 USD | -300 USD | 0.71 | 0.87 | 4,600 USD |

The selected EAC uses BAC / CPI. Reporting thresholds are green at SPI/CPI >= 0.95, amber from 0.85 to below 0.95, and red below 0.85.

## Week-9 challenge

At week 9, PV is 2,700 USD, EV is 2,240 USD and AC is 2,800 USD. This gives SPI 0.83 and CPI 0.80. The CPI-based forecast is 4,500 USD, 265 USD above the 4,235 USD recovery budget. The detailed options are in [recovery-options.md](recovery-options.md).

The recommended response is [CR-09.md](CR-09.md):

- remove chat, guest join and media in questions;
- release the 385 USD management reserve;
- reset the scope budget to 3,400 USD;
- adopt a 4,235 USD total budget with no new funding;
- keep the week-14 pilot date.

[sponsor-briefing.md](sponsor-briefing.md) provides the decision paper for the sponsor and CCB.

## Build-versus-SaaS decision

[tco-business-case.md](tco-business-case.md) compares a three-year build-and-self-host option with a 10-seat SaaS option. The recommendation is to build and self-host if at least 9 instructor seats are needed and a maintainer is named before graduation.

| Option | Year-1 cost | Year-2 cost | Year-3 cost | Three-year TCO |
|---|---:|---:|---:|---:|
| Build and self-host | 4,000 USD | 715 USD | 715 USD | 5,430 USD |
| SaaS, 10 seats | 2,440 USD | 2,040 USD | 2,040 USD | 6,520 USD |

The build option has an estimated 20.1% ROI, 26-month payback and 672 USD NPV at 10%.

## Controlled assumptions and baseline differences

- The detailed estimate is in whole USD and all reserve calculations use the 4,000 USD Task-2 estimate.
- [evm-status.md](evm-status.md) explicitly uses the instructed 4,000 USD BAC rather than 4,250 USD as the baseline for EVM.
- [recovery-options.md](recovery-options.md) contains the course-scenario figures BAC 3,600 USD and cost baseline 3,850 USD before the CR-09 reserve release. CR-09 then proposes the 4,235 USD revised total budget.
- [tco-business-case.md](tco-business-case.md) uses 3,600 USD as the initial build-development cost, while [estimate.csv](estimate.csv) totals 4,000 USD; the workbook and business case use the Lab-06 reference value consistently within that scenario.

These differences are retained because they represent separate planning scenarios. A baseline-controlled project should select and document one approved BAC and one project budget before implementation reporting.

## Change log

| Date | Version | Change |
|---|---|---|
| 2026-12-30 | 1.0 | Added cost estimate, cost baseline, reserve and funding plan |
| 2026-12-30 | 1.1 | Added Week-4 and Week-8 earned value reporting |
| 2026-12-30 | 1.2 | Added Week-9 recovery options, CR-09 and sponsor briefing |
| 2026-12-30 | 1.3 | Completed README deliverable index and baseline assumptions |
