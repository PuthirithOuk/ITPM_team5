# Business case · build Realtime Quiz or subscribe to a SaaS quiz tool

## 1. Total cost of ownership, 3 years (USD)
| Option A: build and self-host | Year 1 | Year 2 | Year 3 | Total |
|---|---:|---:|---:|---:|
| Development (Task 2 estimate) | 3,600 | 0 | 0 | 3,600 |
| Hosting and domain | 200 | 315 | 315 | 830 |
| Maintenance (40 h, 80 h, 80 h) | 200 | 400 | 400 | 1,000 |
| **Total A** | **4,000** | **715** | **715** | **5,430** |
 
| Option B: SaaS, 10 seats | Year 1 | Year 2 | Year 3 | Total |
|---|---:|---:|---:|---:|
| Subscription 10 × 17 × 12 | 2,040 | 2,040 | 2,040 | 6,120 |
| Onboarding 20 h × 20 | 400 | 0 | 0 | 400 |
| **Total B** | **2,440** | **2,040** | **2,040** | **6,520** |

## 2. Cumulative cost and chart
| Cumulative | End Y1 | End Y2 | End Y3 |
|---|---:|---:|---:|
| A | 4,000 | 4,715 | 5,430 |
| B | 2,440 | 4,480 | 6,520 |

```mermaid
xychart-beta
  title "Cumulative 3-year TCO (USD): bars = build, line = SaaS"
  x-axis ["Year 1", "Year 2", "Year 3"]
  y-axis "USD" 0 --> 7000
  bar [4000, 4715, 5430]
  line [2440, 4480, 6520]
```

The lines cross early in **Year 3**: building becomes cheaper than SaaS.

## 3. ROI, payback, NPV
**ROI**
1. SaaS cost avoided = 6,520
2. TCO of A = 5,430
3. 6,520 - 5,430 = 1,090
4. 1,090 / 5,430 = 0.2007 = **20.1%**

**Payback**
1. End of Y2: A - B = 4,715 - 4,480 = 235 (A little behind)
2. Year 3 monthly cost of B = 2,040 / 12 = 170.00
3. Year 3 monthly cost of A = 715 / 12 = 59.58
4. Monthly gain = 170.00 - 59.58 = 110.42
5. 235 / 110.42 = 2.13 months
6. 24 + 2.13 = **26.1 months** (during month 27)

**NPV at 10 %** (net flow = B - A)
| Year | Net flow | Discount factor | Present value |
|---|---:|---:|---:|
| 1 | 2,440 − 4,000 = −1,560 | 1.10 | −1,560 / 1.10 = −1,418.18 |
| 2 | 2,040 − 715 = 1,325 | 1.21 | 1,325 / 1.21 = 1,095.04 |
| 3 | 2,040 − 715 = 1,325 | 1.331 | 1,325 / 1.331 = 995.49 |
| **NPV** | | | **+672** |

## 4. Sensitivity
| Case | Total B | ROI | Payback | NPV |
|---|---:|---:|---|---:|
| Base: 10 seats at 17 | 6,520 | 20.1 % | 26 months | +672 |
| 10 seats at 12 | 4,720 | −13.1 % | none within 3 years | −820 |
| 10 seats at 25 | 9,400 | 73.1 % | 15 months | +3,060 |
| 5 seats at 17 | 3,460 | −36.3 % | none within 3 years | −1,864 |

Payback at 25 USD: end of Y1, A - B = 4,000 - 3,400 = 600. Monthly gain in Y2 = 250.00 - 59.58 = 190.42. 600 / 190.42 = 3.15, so 12 + 3.15 = 15.2 months.

**The deciding input is the size of the subscription (seats × seat price).** Over 3 years, building breaks even at about 13.97 USD per seat with 10 seats, since (5,430 − 400) / 360 = 13.97. At 17 USD it needs at least 9 seats, since (5,430 − 400) / 612 = 8.22.

## 5. Non-financial benefits and drawbacks
| Topic | A: build | B: SaaS |
|---|---|---|
| Data ownership | Student data stays on our server | Data held by the vendor |
| Export formats | We choose (CSV, PDF) | Limited to what the vendor offers |
| Seat limits | None set by licence; limited by server capacity | Each instructor needs a paid seat |
| Maintainer after graduation | Risk: a new student assistant must be found and trained | Vendor maintains it |
| Availability and security | Our responsibility | Vendor's responsibility |
| Learning outcome | Students gain real delivery and operations experience | Little |

## 6. Recommendation to the sponsor
To the Head of the IT department: we recommend building and self-hosting Realtime Quiz, on the condition that at least 9 instructor seats are really needed and that a maintainer is named before the current students graduate. At 10 seats the 3-year saving is 1,090 USD (NPV +672), with payback in about 26 months. The margin is small: if fewer than 9 seats are needed, or seats are needed, or a seat costs less than about 14 USD, subscribe instead.