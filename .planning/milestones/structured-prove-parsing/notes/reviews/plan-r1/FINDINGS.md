# Plan review round 1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Pin error priority and scope conflict | yes | blocking | fixed | 8c735e77 | Trace the unterminated key through T2 and T4. Specify first-error classification and two exits. |
| 2 | Unrelated inheritance names and misplaced fields | yes | blocking | fixed | 8c735e77 | expected and explanation both start with exp. Restrict the reserved suffix and test both roles. |
| 3 | Missing public entry and C2 gates | yes | blocking | fixed | 8c735e77 | No existing row measured call counts. Include registration, close, verification, facts and legacy tables. |
| 4 | Integration order and missing wave test | yes | completeness | fixed | 8c735e77 | Both proposed versions are 0.2.33. Integrate before C1 and require the actual wave regression. |
