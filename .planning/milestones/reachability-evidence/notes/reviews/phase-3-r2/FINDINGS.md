# Phase 3 second review

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | An edited start could be accepted after a branch rename | yes | blocking | fixed | phase 3 record | The missing original ref now refuses. The regression commits a changed anchor and renames the branch. Hand-off instructions identify the original ref for transfer. |
| F2 | A trailing slash on a sync destination broke automatic phase start | yes | blocking | fixed | phase 3 record | Normalize the destination before looking up coordinator bytes. The automatic-advance fixture installs at a custom destination ending in a slash. |
| F3 | Staged report's head could be garbage collected | yes | hardening | fixed | phase 3 record | Retain the latest phase report head under a Git ref and include its tree. A staged runtime-data fixture checks both against the index. |
| F4 | Generic remediation obscured anchor recovery | yes | completeness | fixed | phase 3 record | Refusals identify the original anchor or its required ref. The caller preserves that text. |

The reviewer exercised the gate in a disposable project. Local verification exercised the repaired bytes through the same public commands. The independent close review follows these repairs.

| Round | Seats | Findings | Blocking/total | Verdict |
|---|---|---:|---:|---|
| 1 | Claude | 7 | 1/7 | Changes requested |
| 2 | Claude | 4 | 2/4 | Changes requested |
