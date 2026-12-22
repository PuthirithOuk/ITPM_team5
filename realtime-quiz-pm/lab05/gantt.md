```mermaid
gantt
  title Realtime Quiz · baseline v1.0
  dateFormat YYYY-MM-DD
  axisFormat %d %b
  excludes weekends
  section 1 Plan
  A01 Charter                 :crit, a01, 2026-09-28, 4d
  A02 WBS and plan            :crit, a02, after a01, 5d
  M1 Plan approved            :milestone, m1, after a02, 0d
  section 2 Build
  A03 Repo and CI             :crit, a03, after a02, 3d
  A04 Schema and migrations   :crit, a04, after a03, 6d
  A05 Auth and JWT (S3)       :a05, after a04, 14d
  A06 Quiz REST API           :a06, after a04, 8d
  A07 Quiz editor pages       :a07, 2026-10-27, 9d
  A08 Session state machine   :crit, a08, after a04, 3d
  A09 SessionRegistry         :crit, a09, after a08, 5d
  A10 Open/close and timer    :crit, a10, after a09, 7d
  A11 WebSocket client        :crit, a11, 2026-11-13, 8d
  A12 Scoring and leaderboard :a12, after a10, 6d
  A13 Host console page       :crit, a13, 2026-11-25, 10d
  A14 Student play page       :a14, 2026-11-25, 8d
  A15 Results and CSV export  :a15, after a12, 4d
  A16 Integration tests       :a16, after a15, 5d
  A17 Fix defects and harden  :a17, after a14, 3d
  A18 User guide and script   :a18, 2026-12-07, 3d
  M2 MVP session end to end   :milestone, m2, after a13, 0d
  section 3 Verify and pilot
  A19 Load test (100 users)   :crit, a19, after a13, 5d
  A20 Deploy on VPS           :a20, after a17, 3d
  M3 Ready for pilot          :milestone, m3, after a19, 0d
  A21 Rehearse pilot          :crit, a21, after a19, 3d
  Reserve 5 d (FS+5)          :done, res, after a21, 5d
  A22 Run pilot (50 students) :crit, a22, after res, 3d
  M4 Pilot done               :milestone, m4, after a22, 0d
```