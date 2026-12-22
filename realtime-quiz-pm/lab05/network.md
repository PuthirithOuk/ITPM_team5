# Lab-05 network diagram (precedence network)

```mermaid
flowchart LR
  S((Start))
  A01["A01 Write and sign the project charter<br/>4 d"]
  A02["A02 Build the WBS and the schedule baseline<br/>5 d"]
  A03["A03 Set up repository CI and Docker Compose<br/>3 d"]
  A04["A04 Design schema and Flyway migrations<br/>6 d"]
  A05["A05 Implement register login and JWT<br/>11 d"]
  A06["A06 Implement quiz REST API<br/>8 d"]
  A07["A07 Build quiz editor pages<br/>9 d"]
  A08["A08 Design session state machine<br/>3 d"]
  A09["A09 Implement SessionRegistry and join by code<br/>5 d"]
  A10["A10 Implement question open/close and timer<br/>7 d"]
  A11["A11 Implement WebSocket client library<br/>8 d"]
  A12["A12 Implement scoring and leaderboard<br/>6 d"]
  A13["A13 Build host console page<br/>10 d"]
  A14["A14 Build student play page<br/>8 d"]
  A15["A15 Implement results and CSV export<br/>4 d"]
  A16["A16 Write and run integration tests<br/>5 d"]
  A17["A17 Fix defects and harden the application<br/>3 d"]
  A18["A18 Write user guide and pilot script<br/>3 d"]
  A19["A19 Load test with 100 simulated students<br/>5 d"]
  A20["A20 Deploy on the VPS<br/>3 d"]
  A21["A21 Rehearse the pilot session<br/>3 d"]
  A22["A22 Run the pilot with 50 students<br/>3 d"]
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
  A10 == "SS+8" ==> A11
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
  A21 == "FS+5" ==> A22
  A22 ==> Z
  classDef critical fill:#ffd6d6,stroke:#c00000,stroke-width:3px,color:#000
  class A01,A02,A03,A04,A08,A09,A10,A11,A13,A19,A21,A22 critical
```

**Legend:** red box and thick arrow = critical path. Arrows without a label are finish-to-start (FS) with no lag.

**Critical path:** A01 → A02 → A03 → A04 → A08 → A09 → A10 → A11 → A13 → A19 → A21 → A22 = 63 working days of activities, plus the 5-day reserve (FS+5) before the pilot = 68 days.