# Final close review findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | The fresh-clone history guard lacks an isolated regression in the shipped suite | yes | hardening | deferred | — | The driver cloned an adopter without its private ref, removed the tracked anchor and reproduced exit 2 naming the existing history. The reviewer removed this guard in a scratch copy and the existing tests stayed green. Retain the case for the next hand-off change. |
| F2 | An abandoned phase path refuses reuse with a raw Git message | yes | hardening | deferred | — | A retry branch from main exited 2 with reference already exists. Use a distinct state path for independent phases. The owner may revisit recovery UX when an adopter needs to restart the same phase. |
| F3 | The installed example test omits the enabled-base worktree branch | yes | completeness | deferred | — | Ran the actual delivered shell block in a fresh project whose base enabled the policy. A substituted head runner would exit 77. The base worktree was created and missing growth evidence exited 1. Carry permanent coverage to the next workflow change. |

| Round | Seats | Findings | Blocking/total | Verdict |
|---|---|---:|---:|---|
| 1 | Claude | 2 | 2/2 | Changes requested |
| 2 | Claude | 3 | 0/3 | Approve |

Both round-one blockers have focused regression controls. The driver verified the round-two residuals on the reviewed implementation. The review stop rule applies.
