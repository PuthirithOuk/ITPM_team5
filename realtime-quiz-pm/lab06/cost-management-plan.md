# Cost management plan · Realtime Quiz

## Purpose and control

This plan defines how the Realtime Quiz project estimates, budgets,
measures, reports and controls costs. All project cost figures are in
whole USD; effort is recorded in hours to one decimal place. The project
schedule and planned-value baseline use weeks 1--14.

The working source files are `rates.csv`, `estimate.csv`,
`estimate-summary.md`, `cost-baseline.csv`, `baseline.md`, `evm.csv` and
`evm-status.md`. If a summary or workbook disagrees with the detailed
CSV and baseline, the discrepancy must be resolved and recorded before
submission; figures must not be silently mixed.

## 1. Cost categories and rates

### Resource rates

  -------------------------------------------------------------------------------
  Resource      Kind                  Rate Unit        Basis         Source
  ------------- ----------- -------------- ----------- ------------- ------------
  Student       Labour                   5 USD per     Notional      Course
  developer                                hour        internal rate convention
                                                                     2026-09

  Lecturer (PM) Labour                  20 USD per     Notional      Course
                                           hour        internal rate convention
                                                                     2026-09

  Linode Shared Cash                    25 USD per     Billed        linode.com
  4 GB VPS                                 month       monthly       pricing
                                                                     2026-09-26

  Domain        Cash                    15 USD per     Renewal each  Registrar
  gicitc.com                               year        October       invoice
                                                                     2025-10

  Paid tools    Cash                    45 USD one-off Sponsor       Quote
  (icon set +                                          approved      2026-09-20
  load-test                                                          
  credit)                                                            

  TLS           Cash                     0 USD per     Free          Let's
  certificate                              year        certificate   Encrypt,
                                                                     2026-09

  Backups       Cash                     0 USD per     Declined; no  Project
                                           month       purchase      decision,
                                                       budgeted      2026-09
  -------------------------------------------------------------------------------

### Cost type matrix

  -----------------------------------------------------------------------
  Cost type               Fixed                   Variable
  ----------------------- ----------------------- -----------------------
  **Direct**              Domain renewal: 15      Student development: 5
                          USD/year; paid tools:   USD/hour (576 planned
                          45 USD one-off; VPS     hours = 2,880 USD);
                          subscription: 25        lecturer/PM effort: 20
                          USD/month while         USD/hour (48 planned
                          provisioned             hours = 960 USD)

  **Indirect**            Lab room allocation     Campus Wi-Fi usage (not
                          (not separately         separately metered);
                          charged); GitHub        electricity for shared
                          organisation allocation facilities (not
                          (not separately         separately metered);
                          charged); lecturer's    shared CI minutes (no
                          standing salary (not    incremental charge
                          charged to this         identified)
                          project)                
  -----------------------------------------------------------------------

Direct costs are attributable to delivering Realtime Quiz. Indirect
items support the institution or several projects and are excluded from
this project's cash estimate because the project does not separately pay
for or control them. The zero-cost TLS certificate is recorded for
transparency; backups are not included because they were declined.

-   **Sunk cost at the MVP checkpoint (week 7):** approximately **1,980
    USD** of actual cost, as recorded in the existing estimate summary.
    Once incurred, this cost cannot be recovered and must not, by
    itself, determine whether the project continues. Reconcile this
    figure with the actual-cost ledger before sponsor reporting; it is
    not the same measure as cumulative planned value.
-   **Opportunity cost of student effort:** **2,880 USD** (576 student
    hours × 5 USD/hour). Those hours could otherwise be used on another
    student project or product. This is an economic comparison, not an
    additional cash charge in the project budget.

## 2. Units, accuracy and assumptions

-   **Currency:** USD, rounded to whole dollars for reporting.
    Calculations retain full precision until the displayed result is
    rounded.
-   **Effort:** hours, to one decimal place at most.
-   **Schedule:** weeks numbered 1--14.
-   **Accuracy classes:** Rough Order of Magnitude (ROM), −50%/+100%;
    budgetary, −15%/+30%; definitive, −5%/+10%.
-   **Deliverable classes:** the Lab-01 charter figure is ROM. The Task
    2 bottom-up estimate is intended to be definitive under the lab
    convention; however, the current estimate summary says activity
    hours/weeks were assumed and some Lab-05 schedule detail was
    unavailable. Until those assumptions are reconciled against the
    source activity list and schedule, treat its practical confidence as
    budgetary (−15%/+30%) rather than claiming definitive accuracy
    without qualification. The parametric cross-check is budgetary.

### Estimating assumptions and exclusions

-   Student labour is valued at 5 USD/hour and lecturer/PM labour at 20
    USD/hour, using `rates.csv`.
-   The current `estimate.csv` records 576 student hours, 48 lecturer
    hours and 160 USD of non-labour costs, for a working estimate of
    **4,000 USD**.
-   The estimate summary states that activity hours and weeks were
    assumed where the Lab-05 source did not provide complete
    PERT/schedule data. These assumptions must be documented and
    corrected if the authoritative Lab-05 files differ.
-   Laptops are excluded because students use existing equipment and no
    project purchase is planned.
-   Lab room, campus Wi-Fi, electricity and the GitHub organisation are
    excluded as shared indirect costs because no incremental project
    charge is identified.
-   Contingency is held separately in the reserve; it is not hidden
    inside activity estimates.

## 3. Estimating approach

  ------------------------------------------------------------------------
  Method                   Application             Accuracy / use
  ------------------------ ----------------------- -----------------------
  Analogous estimate       Early charter-level     ROM
                           project budget          

  Three-point PERT,        Expected activity       Definitive when source
  `E = (O + 4M + P) / 6`   effort where            estimates and schedule
                           optimistic, most-likely are validated
                           and pessimistic         
                           estimates are available 

  Bottom-up                Activity hours ×        Task 2 working estimate
                           applicable resource     
                           rate, plus cash items;  
                           rolled up by WBS        

  Parametric               120 story points × 6    Budgetary cross-check
                           hours/point × 5         
                           USD/hour = 3,600 USD    
  ------------------------------------------------------------------------

The current bottom-up estimate is **4,000 USD**. The estimate summary
reports 3,840 USD of labour (2,880 USD student labour and 960 USD
lecturer labour) plus 160 USD non-labour. The 3,600 USD parametric
figure is a cross-check, not a replacement for the bottom-up estimate.
The 400 USD difference should be explained by the additional lecturer
effort and the project-specific activity assumptions.

## 4. Baseline and reserves

The current Task 3 baseline records the following amounts:

  ------------------------------------------------------------------------
  Item                               USD Owner            Release /
                                                          control
  ---------------- --------------------- ---------------- ----------------
  Cost estimate                    4,000 Project manager  Approved
  (Task 2)                                                activity
                                                          estimate

  Contingency                        250 Project manager  Known risks;
  reserve                                                 release through
                                                          the change log

  **Cost                       **4,250** Project manager  Performance
  baseline**                             / CCB            measurement
                                                          baseline for PV,
                                                          EV and AC

  Management                         425 Sponsor          Unknown risks;
  reserve (10% of                                         sponsor approval
  baseline)                                               on written
                                                          request

  **Project                    **4,675** Sponsor          Released in
  budget**                                                funding tranches
  ------------------------------------------------------------------------

Contingency is based on the expected monetary value (EMV) of the five
identified risks: R1 100 USD, R2 30 USD, R3 60 USD, R4 20 USD and R5 40
USD. Their total is 250 USD. The management reserve is outside the cost
baseline and is not included in earned-value PV.

### Funding tranches

  -----------------------------------------------------------------------
  Tranche     Release      Week available    Amount (USD)      Cumulative
              condition                                    released (USD)
  ----------- ----------- --------------- --------------- ---------------
  1           Project                   1           2,150           2,150
              kick-off /                                  
              plan                                        
              approved                                    

  2           Sprint 2                  7           1,150           3,300
              review                                      
              passed                                      

  3           MVP                      11           1,375           4,675
              milestone                                   
              reached                                     
  -----------------------------------------------------------------------

The tranche amounts total 4,675 USD. The funding check in `baseline.md`
compares cumulative PV with cumulative released funding; cumulative PV
must never exceed funding available at that week. Any change to the
tranches must be checked against the weekly cumulative-PV row before
approval.

**Reconciliation note:** `estimate-summary.md`, `tco-business-case.md`
and `lab06-tco.xlsx` currently contain some older reference figures
(including a 3,600 USD build estimate and a 3,850 USD cost baseline),
while the detailed `estimate.csv` and `baseline.md` supplied in this
folder show 4,000 USD and 4,250 USD. Use one approved set consistently
across the workbook, EVM, TCO and README before final submission. This
plan follows the detailed estimate and baseline files listed above.

## 5. Measurement and reporting

### Earned-value rules

  -----------------------------------------------------------------------
  WBS element                         EV measurement rule
  ----------------------------------- -----------------------------------
  1\. Project management              Level of effort (LOE): EV = PV for
                                      the element

  2\. Setup and CI                    0/100

  3\. Accounts and security           0/100

  4\. Quiz authoring                  50/50

  5\. Live session core               50/50

  6\. Scoring and leaderboard         Percent complete based on the share
                                      of test suites green

  7\. Analytics and export            Weighted milestones: results API,
                                      page, CSV and PDF, each 25%

  8, 9 and 10                         0/100

  11\. Non-labour                     Earned when the cost is paid
  -----------------------------------------------------------------------

EV is calculated from each WBS element's budget and its stated
measurement rule, not from hours spent. Actual cost (AC) is calculated
from actual labour hours at the rates in `rates.csv` plus paid cash
costs.

### Weekly reporting and thresholds

The project manager updates PV, EV and AC weekly and reports SV, CV,
SPI, CPI and EAC to the project team and sponsor. The Week 4 and Week 8
status reports are recorded in `evm-status.md`; the weekly series is
recorded in `evm.csv`.

  -----------------------------------------------------------------------
  Measure                 Meaning                 Status threshold
  ----------------------- ----------------------- -----------------------
  SPI                     Schedule performance    Green ≥ 0.95; amber
                          index = EV / PV         0.85 to \< 0.95; red \<
                                                  0.85

  CPI                     Cost performance index  Green ≥ 0.95; amber
                          = EV / AC               0.85 to \< 0.95; red \<
                                                  0.85

  SV                      Schedule variance = EV  On/above plan when ≥ 0
                          − PV                    

  CV                      Cost variance = EV − AC On/under budget when ≥
                                                  0
  -----------------------------------------------------------------------

A red SPI or CPI requires a written recovery action within one week.
Forecasts should show the three EAC methods where required, identify the
selected forecast and state the reason for selecting it.

## 6. Change control

-   The project manager may approve a change of up to **100 USD** from
    the contingency reserve, provided the change does not alter the
    approved scope or cost baseline.
-   A request above 100 USD, any proposed baseline change, or any change
    affecting the approved scope or schedule baseline must go to the
    Change Control Board (CCB), consisting of the sponsor and project
    manager.
-   Every change request must record its reason, affected WBS elements,
    cost estimate, schedule and scope impact, funding source, risks,
    decision owner, decision date and approval/rejection.
-   Approved changes are entered in the change log. The cost baseline
    and time-phased PV are updated only after the required approval; the
    prior baseline version is retained for traceability.
-   Contingency is released by the project manager through the change
    log. Management reserve is released only by the sponsor on written
    request.
