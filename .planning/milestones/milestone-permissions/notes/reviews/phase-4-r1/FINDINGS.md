# Findings ledger for phase-4-r1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Configured hook directory ignored | no | blocking | rejected | n/a | Git 2.54 resolved the configured path. Both installed positive controls ran a real local hook. |
| F2 | Zero-cost resume refused | yes | blocking | fixed | 029ebe9c47227a331191a079f1e949f5e73cc962 | Action tests cover exact balance, overrun, exhausted calls and unverified runtime. |
| F3 | Watcher writes without a pending start | yes | blocking | fixed | 029ebe9c47227a331191a079f1e949f5e73cc962 | Watcher tests cover completed state, file drift and ordinary starts. Both log fixtures use real pending starts. |
| F4 | Legal configurations outside the supported subset | yes | completeness | rejected | n/a | The local commit contract deliberately refuses unknown or duplicate settings. The documented subset excludes these examples. |
| F5 | CRLF rejected | yes | hardening | fixed | 029ebe9c47227a331191a079f1e949f5e73cc962 | Both probes require verbatim CRLF. Reject the separate proposal to accept multiple marker strings because the contract requires exactly one. |
| F6 | Supported executables unclear | yes | completeness | fixed | 029ebe9c47227a331191a079f1e949f5e73cc962 | The site lists constraints. The claim that dvt-python is repository-specific is contradicted by the shared installer. |

See the [ruling](../../phase-4-review-ruling.md) for the scope and convergence decision.
