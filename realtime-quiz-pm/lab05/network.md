# Lab-05 network diagram (Task 3)

```mermaid
flowchart LR
  S((Start))
  A01["A01 Charter<br/>4 d"]
  A02["A02 WBS and plan<br/>5 d"]
  A03["A03 Repo and CI<br/>3 d"]
  A04["A04 Schema<br/>6 d"]
  A05["A05 Auth API<br/>11 d"]
  A06["A06 Quiz API<br/>8 d"]
  A07["A07 Editor pages<br/>9 d"]
  A08["A08 Session design<br/>3 d"]
  A09["A09 SessionRegistry<br/>5 d"]
  A10["A10 Open/close, timer<br/>7 d"]
  A11["A11 WS client<br/>8 d"]
  A12["A12 Scoring<br/>6 d"]
  A13["A13 Host console<br/>10 d"]
  A14["A14 Play page<br/>8 d"]
  A15["A15 Results export<br/>4 d"]
  A16["A16 Integration tests<br/>5 d"]
  A17["A17 Hardening<br/>3 d"]
  A18["A18 User guide<br/>3 d"]
  A19["A19 Load test<br/>5 d"]
  A20["A20 Deploy VPS<br/>3 d"]
  A21["A21 Pilot rehearsal<br/>3 d"]
  A22["A22 Pilot<br/>3 d"]
  Z((End))
  S ==> A01
  A01 ==> A02
  A02 ==> A03
  A03 ==> A04
  A04 --> A05
  A04 --> A06
  A06 -- "SS+3" --> A07
  A04 ==> A08
  A08 ==> A09
  A09 ==> A10
  A10 -- "SS+8" --> A11
  A10 --> A12
  A05 --> A13
  A11 ==> A13
  A05 --> A14
  A11 --> A14
  A12 --> A15
  A06 --> A16
  A07 --> A16
  A15 --> A16
  A14 --> A17
  A16 --> A17
  A17 -- "FF" --> A18
  A13 ==> A19
  A14 --> A19
  A17 --> A20
  A18 --> A21
  A19 ==> A21
  A20 --> A21
  A21 -- "FS+5" --> A22
  A22 ==> Z
  classDef critical fill:#ffd6d6,stroke:#c00000,stroke-width:3px,color:#000
  class A01,A02,A03,A04,A08,A09,A10,A11,A13,A19,A21,A22 critical
```

**Critical path:** A01 → A02 → A03 → A04 → A08 → A09 → A10 → A11 → A13 → A19 → A21 → A22.

**Duration:** 68 working days, including the 5-day FS+5 reserve before A22. The path has 62 days of rounded activity durations, plus 1 day from the A10→A11 SS+8 relationship (A10 lasts 7 days, while A11 starts 8 days after A10 starts), plus the 5-day reserve.

**External dependency:** A20 requires IT to provide the VPS. The activity list records this in A20's note; it is not a separate timed activity in the current CPM.