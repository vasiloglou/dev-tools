# Findings

| ID | Reproduced | Class | Disposition | Repaired at | Notes |
| --- | --- | --- | --- | --- | --- |
| F1 | yes | blocking | fixed | 46c2ec4 | The spec maps named cases to expected exits and records the decision table. |
| F2 | yes | completeness | fixed | 46c2ec4 | The plan distinguishes owner scope from review of exact bytes and records the PR, merge and release authority. |
| F3 | yes | hardening | fixed | 46c2ec4 | Document the committed Git view as the trust boundary and exercise expired and same-harness reviewer refusals. |
| F4 | yes | blocking | fixed | 46c2ec4 | Verify and Complete require the committed receipt. The 13.5 regression deletes it and checks refusal. |
| F5 | yes | hardening | fixed | 46c2ec4 | The 13.5 regression rejects the same marker after the reviewed head changes. |
| F6 | yes | completeness | fixed | 46c2ec4 | Test ignored signing fields and the exact zero-source list. Document migration for existing empty policies. |
| F7 | yes | completeness | fixed | 46c2ec4 | The fixture verifies missing admission and missing acceptance separately. No live consumer verification is claimed. |
| F8 | yes | completeness | fixed | 46c2ec4 | Remove the stale runtime error and review terminology. |
