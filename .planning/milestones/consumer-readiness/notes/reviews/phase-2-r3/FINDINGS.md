# Phase 2 · Replacement review

Gemini identified the last changed test file in the complete source patch. It confirmed the attachment's counts and redaction. It could not verify private run provenance or execute the code. The full helper patch is preserved under phase-2-r1. The reviewed source projection at e4bb9dd0 excludes generated copies, index metadata and reach evidence. The later corrections have executable verification only.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | PR trigger and command matching | yes | blocking | fixed | c49ca267 | test_r3_f1_pr_range_wiring exposed four false absences and five false positives. Check the command in an eligible job. Never infer enforcement. |
| F2 | Child process coverage | yes | blocking | fixed | 74d95444 | test_r3_f2_worker_guard_positive_control observed exit 0 with only the parent guard and exit 97 with independent child instrumentation. |
| F3 | Graph decline overwritten | no | hardening | rejected | — | test_r3_f3_graph_and_index_scope exercised the frozen inspector. Disabling delivery makes all nine rows inapplicable. An active graph does not independently decline. |
| F4 | Root packages and interpreter links | yes | blocking | fixed | c49ca267 | test_r3_f4_root_package and symlinked_stdlib failed before repair. The installed hook controls already succeeded. Keep the client boundaries closed. |
| F5 | Recovery validation | yes | blocking | fixed | c49ca267 | test_r3_f5_malformed_recovery found nine accepted malformed inputs. Validate shapes before empty or withheld returns. Document the usage reader's reasoning subset invariant. |
| F6 | Public component names and worktree layouts | yes | blocking | fixed | c49ca267 | test_r3_f6_public_catalog_paths and linked_layouts found five catalog and two worktree failures. Test sensitive neighbors, linked files and tracked code independently. No auxiliary execution was demonstrated. |

Only round 3 delivered a substantive review. Round 1 ended before a response. Round 2 reported a truncated input. The owner authorized one replacement and retained the total ceiling.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Claude | unavailable | n/a | n/a | n/a | interrupted |
| 2 | Gemini | 1 transport | 0/1 | 1/1 | blocking | CHANGES_REQUESTED |
| 3 | Gemini | 6 | 0/6 | 5/6 | blocking | CHANGES_REQUESTED |

No product trend can be inferred from a transport failure. Budget exhausted. The replacement reviewed the original authored diff before any repair.
