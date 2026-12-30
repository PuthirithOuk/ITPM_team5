# Estimate summary · Realtime Quiz

## Roll-up by WBS element

| WBS | Element | Hours | Cost USD | Share |
|---|---|---:|---:|---:|
| 1.1 | Project management | 68 | 940 | 23.5 % |
| 1.2 | Setup, data and accounts | 92 | 460 | 11.5 % |
| 1.3 | Quiz authoring | 88 | 440 | 11.0 % |
| 1.4 | Live session | 180 | 900 | 22.5 % |
| 1.5 | Scoring and results | 68 | 340 | 8.5 % |
| 1.6 | Testing, deployment and pilot | 128 | 760 | 19.0 % |
| NL | Non-labour | 0 | 160 | 4.0 % |
| | **Total** | **624** | **4,000** | **100 %** |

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