# Findings ledger · Phase 1 round 2

Regression commit 926620bf exercises 43ccc302. After isolating a fixture path substitution and accounting for Git resolving a redirected directory, V1 produced 31 failures and 22 successful controls across 53 cases. V3 produced seven failures and four successful controls. The review heading counts six mutations. Its list and the reproductions have seven. The legacy parser style comment supplies no feature request, so it falls outside the fixed feature diagnostic.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Claude disableAllHooks | yes | blocking | fixed | 175b8a44 | test_r2_disable_all_hooks covers both settings locations, invalid types and permission. The [client reference](https://code.claude.com/docs/en/hooks) describes setting precedence. Scope is visible project declarations. |
| F2 | Default trial pool | yes | blocking | fixed | 175b8a44 | test_r2_pool_defaults compares the shipped pool on three accepted inputs. |
| F3 | Safe skill links | yes | blocking | fixed | 175b8a44 | test_r2_skill_links checks three internal cases plus escapes and private targets. |
| F4 | Unsupported private arguments | yes | blocking | fixed | 175b8a44 | test_r2_private_expressions found six false partial diagnoses. |
| F5 | Generated page scope | yes | blocking | fixed | 175b8a44 | test_r2_module_groups and test_r2_module_references cover empty, unreadable and private groups, inline examples, encoded references and traversal. Never inspect a private source tree to establish a positive. |
| F6 | Mirrored faults | yes | blocking | fixed | 175b8a44 | test_feature_mutations exercises text setup, action and routing, two consent checks, implicit hooks and missing pages. Both consent faults triggered private-read traps. |
| F7 | Manual hook advice | yes | hardening | fixed | 175b8a44 | test_r2_implicit_hook_guidance requires a resolution path. Reject the implicit positive because system and global Git configuration are outside scope. |
| F8 | Git metadata hooks | yes | blocking | fixed | 175b8a44 | test_r2_git_metadata_hooks contrasts explicit custom wiring with an external target and unrelated metadata. |

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| 1 | Claude Code | 8 | 0/8 | 8/8 | blocking | CHANGES_REQUESTED |
| 2 | Claude Code | 8 | 1/8 | 7/8 | blocking | CHANGES_REQUESTED |

F7 is new. F5 includes a new private-directory variant of an existing matcher defect. Counting that mixed finding too gives 2/8. Neither count exceeds half. Counts are flat for one interval and severity stays blocking. The two-call budget ends review. Use executable regressions to assess the repairs. No independent reviewer saw the final edits.

