# run from the repo root:  python lab06/make_baseline.py
import csv, re, math

TR2_WEEK, TR3_WEEK = 7, 11     # tranche 2 / 3 become available at the START of these weeks
RATES = {'student': 5, 'lecturer': 20}
COLS = [chr(ord('D') + k) for k in range(14)]          # D..Q = W1..W14

def num(x):
    try: return float(str(x).replace(',', '').strip())
    except ValueError: return None

def total(r):
    t = num(r['Total'])
    if t is None:
        rate = num(r['Rate'])
        if rate is None: rate = RATES.get(r['Resource'].strip().lower(), 0)
        t = (num(r['Hours']) or 0) * rate + (num(r['NonLabour']) or 0)
    return round(t, 2)

def weeks(r):
    w = str(r['Weeks']).strip().lower().replace('w', '')
    m = re.match(r'^(\d+)\s*[-–]\s*(\d+)$', w)
    try:
        a, b = (int(m[1]), int(m[2])) if m else (int(w), int(w))
    except ValueError:
        raise SystemExit(f"Cannot read Weeks '{r['Weeks']}' of {r['ID']}: type it as 3-4 or 5")
    return list(range(a, b + 1))

def spread(r):
    t = total(r)
    text = (r['Activity'] + ' ' + r['Resource']).lower()
    if r['Resource'].strip().lower() == 'cash':
        ws = [1, 5, 9, 13] if ('vps' in text or 'linode' in text) else [1] if 'domain' in text else [3] if 'tools' in text else weeks(r)
    else:
        ws = weeks(r)
    cents = round(t * 100); n = len(ws); base = cents // n
    parts = [base] * n; parts[-1] += cents - base * n
    out = [0.0] * 14
    for w, p in zip(ws, parts): out[w - 1] += p / 100
    return t, out

def f(x): return int(x) if abs(x - round(x)) < 1e-9 else round(x, 2)

rows = [r for r in csv.DictReader(open('lab06/estimate.csv', encoding='utf-8-sig'))
        if r['ID'].strip() and r['ID'].strip().upper() != 'TOTAL']
data = [(r['ID'], r['Activity'], *spread(r)) for r in rows]

# ---- cost-baseline.csv (formulas as in the starter)
last = len(data) + 1; wr, cr = last + 1, last + 2
with open('lab06/cost-baseline.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh)
    w.writerow(['ID', 'Activity', 'Total'] + [f'W{k}' for k in range(1, 15)] + ['Check'])
    for i, (id_, act, t, wk) in enumerate(data, start=2):
        w.writerow([id_, act, f(t)] + [f(x) for x in wk] + [f'=ROUND(SUM(D{i}:Q{i})-C{i};2)'])
    w.writerow(['Weekly PV', '', f'=SUM(C2:C{last})'] + [f'=SUM({c}2:{c}{last})' for c in COLS] + [''])
    w.writerow(['Cumulative PV', '', '', f'=D{wr}'] +
               [f'={COLS[k-1]}{cr}+{COLS[k]}{wr}' for k in range(1, 14)] + [''])

weekly = [sum(d[3][k] for d in data) for k in range(14)]
cum = [sum(weekly[:k + 1]) for k in range(14)]
est = round(sum(d[2] for d in data), 2)

# ---- reserves.csv
risks = [('R1', 'Spring Boot 4 learning curve', 0.5, '=40*5', 100),
         ('R2', 'WebSocket blocked by campus proxy', 0.3, '=20*5', 30),
         ('R3', 'Load test with 100 students fails', 0.4, '=30*5', 60),
         ('R4', 'VPS resized to 8 GB for the pilot', 0.4, '=2*25', 20),
         ('R5', 'A student leaves; lecturer covers', 0.2, '=10*20', 40)]
cont = sum(r[4] for r in risks)
baseline = est + cont
mr = math.floor(baseline * 0.1 + 0.5)
budget = baseline + mr
with open('lab06/reserves.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(['ID', 'Risk', 'P', 'Impact', 'EMV'])
    for i, (id_, name, p, imp, _) in enumerate(risks, start=2): w.writerow([id_, name, p, imp, f'=C{i}*D{i}'])
    w.writerow(['Contingency', '', '', '', '=SUM(E2:E6)'])
    w.writerow(['Cost estimate', '', '', '', f(est)])
    w.writerow(['Cost baseline', '', '', '', '=E8+E7'])
    w.writerow(['Management reserve', '', '', '', '=ROUND(E9*0.1;0)'])
    w.writerow(['Project budget', '', '', '', '=E9+E10'])

# ---- funding tranches
up50 = lambda x: int(math.ceil(x / 50.0) * 50)
t1 = up50(cum[TR2_WEEK - 2]); t2 = up50(cum[TR3_WEEK - 2]) - t1; t3 = budget - t1 - t2
def released(wk): return t1 + (t2 if wk >= TR2_WEEK else 0) + (t3 if wk >= TR3_WEEK else 0)
ok_all = all(cum[k] <= released(k + 1) for k in range(14))
ymax = int(math.ceil(budget * 1.05 / 200) * 200)

md = f"""# Cost baseline

## 1. Reserves
| ID | Risk | P | Impact (USD) | EMV (USD) |
|---|---|---:|---:|---:|
""" + "".join(f"| {a} | {b} | {int(p*100)} % | {int(eval(i[1:]))} | {e} |\n" for a, b, p, i, e in risks) + f"""
| Item | USD | Owner | Release |
|---|---:|---|---|
| Cost estimate (Task 2) | {f(est)} | project manager | the base of the baseline |
| Contingency (sum of EMV) | {cont} | project manager | through the change log, up to 100 USD per request |
| **Cost baseline** | **{f(baseline)}** | project manager | measured by EVM (PV, EV, AC) |
| Management reserve (10 %) | {mr} | sponsor | only on a written request, decided by the sponsor |
| **Project budget** | **{f(budget)}** | sponsor | released in three tranches |

The contingency covers the five known risks R1 to R5 (EMV = probability x impact). The management reserve covers unknown risks and is not part of the baseline that EVM measures.

## 2. Funding tranches
| Tranche | Released at | Available from | Amount (USD) | Cumulative released |
|---|---|---|---:|---:|
| 1 | Project kick-off (plan approved) | week 1 | {t1} | {t1} |
| 2 | Sprint 2 review passed | week {TR2_WEEK} | {t2} | {t1+t2} |
| 3 | MVP milestone M2 reached | week {TR3_WEEK} | {t3} | {t1+t2+t3} |

Tranches sum to the project budget: {t1} + {t2} + {t3} = {f(budget)}.

| Week | Cumulative PV | Released funding | Covered |
|---:|---:|---:|---|
""" + "".join(f"| {k+1} | {f(round(cum[k]))} | {released(k+1)} | {'yes' if cum[k] <= released(k+1) else 'NO'} |\n" for k in range(14)) + f"""
Check: cumulative PV never exceeds the released funding in any of the 14 weeks.

## 3. S-curve
```mermaid
xychart-beta
  title "Cost baseline S-curve (cumulative PV, USD)"
  x-axis [1,2,3,4,5,6,7,8,9,10,11,12,13,14]
  y-axis "USD" 0 --> {ymax}
  bar [{",".join(str(round(c)) for c in cum)}]
  line [{",".join([str(round(baseline))] * 14)}]
```
The bars are the cumulative planned value from `cost-baseline.csv` and end at the cost estimate of {f(est)} USD. The line is the cost baseline of {f(baseline)} USD; the gap between the two is the contingency.
"""
open('lab06/baseline.md', 'w', encoding='utf-8').write(md)

print('activities:', len(data), '| estimate total:', f(est), '| sum of weekly PV:', f(round(sum(weekly), 2)))
print('contingency', cont, '| baseline', f(baseline), '| mgmt reserve', mr, '| budget', f(budget))
print('tranches', t1, t2, t3, '| funding covers every week:', ok_all)