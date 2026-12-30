# Recovery options · week 9 · CPI 0.80

## Status at week 9
| Measure | Calculation | Result |
|---|---|---:|
| SV | 2,240 − 2,700 | −460 |
| CV | 2,240 − 2,800 | −560 |
| SPI | 2,240 / 2,700 | 0.83 |
| CPI | 2,240 / 2,800 | 0.80 |
| EAC 1 | 2,800 + (3,600 − 2,240) | 4,160 |
| EAC 2 | 3,600 / 0.80 | 4,500 |
| EAC 3 | 2,800 + 1,360 / (0.80 × 0.8296) | 4,849 |
| ETC (EAC 2) | 4,500 − 2,800 | 1,700 |
| VAC (EAC 2) | 3,600 − 4,500 | −900 |
| TCPI to BAC | 1,360 / (3,600 − 2,800) | 1.70 |
| TCPI to 3,850 | 1,360 / (3,850 − 2,800) | 1.30 |

EAC 2 is the planning forecast: it assumes the current cost efficiency continues. EAC 3 uses the unrounded SPI (rounding to 0.83 gives 4,848).
Contingency left: 250 − 100 (R1) − 60 (CR-07) = 90. Management reserve: 385.

## Option A: descope the Could features
- Change: remove chat, guest join and media in questions: 40 h = 200 USD. Assumes none of these has earned value yet; confirm against the WBS.
- New BAC 3,400. EAC = 3,400 / 0.80 = **4,250**. ETC = 1,450.
- TCPI to 4,250 = (3,400 − 2,240) / (4,250 − 2,800) = 0.80. To 3,850: 1,160 / 1,050 = 1.10.
- Pilot: kept, moderate risk. Main risk: 4,250 is still 15 over the 4,235 budget.

## Option B: crash with lecturer hours
- Change: add 10 lecturer hours (200 USD) on the critical path; scope unchanged, BAC 3,600.
- EAC = EAC 2 + 200 = **4,700** (assumes CPI 0.80 on planned work). ETC = 1,900.
- TCPI to 4,700 = 1,360 / 1,900 = 0.72.
- Pilot: better protected. Main risk: lecturer availability and handover time; 465 over budget.

## Option C: accept the overrun and re-baseline
- Change: none to scope or resources. BAC 3,600, EAC = **4,500**, ETC = 1,700.
- TCPI to 4,500 = 1,360 / 1,700 = 0.80.
- Funding: 4,500 − 4,235 = 265 of new money, after using all reserves.
- Pilot: at risk, because more money alone does not recover the 460 schedule variance.

## Comparison and recommendation
| Option | EAC | vs budget 4,235 | Scope | Week 14 | Main risk | Verdict |
|---|---:|---:|---|---|---|---|
| A | 4,250 | 15 over | Could features removed | Moderate risk | Small funding gap | **Recommended, with reserve** |
| B | 4,700 | 465 over | Full | Better protected | Cost, lecturer time | Rejected: unaffordable |
| C | 4,500 | 265 over | Full | At risk | Needs new money, schedule still late | Rejected: does not fix the cause |

**Recommendation:** Option A plus release of the management reserve (385). New baseline 4,235, the existing budget, so no new money is requested.
Remaining work is budgeted at 4,235 − 2,800 = 1,435 for 1,160 of earned value, so the team needs CPI ≥ 0.81 (1,160 / 1,435) from now on. This leaves no reserve.

**Schedule warning:** SV of −460 is roughly 92 student hours of work. Descoping removes 40 h of future work, leaving about 52 h to find over weeks 10 to 14 (roughly 2.6 h per student per week). This is an approximation; check it against the critical path.