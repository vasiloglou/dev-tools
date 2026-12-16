# Close review follow-up

2026-12-16. This supplements the reviewed packet at 1f2f0d3b. Its original text is preserved.

## F1 · Serial routing failures

The retained macOS 3.14 summaries on beast-3 identify the following failures in tests/test_workflow_routing_guard.py. Numbers refer to the one-based gate entries in [matrix.json](../evidence/close/matrix.json).

| Gate | Failure or observation |
|---|---|
| 4 | test_c2_pending_and_approved_same_write[phase-claude] received a denial requiring committed approval for this branch and plan. One of two failed. |
| 5 | test_pr135_roadmap_lifecycle received the same denial. test_approval_survives_metadata_but_never_rebinds_a_changed_plan[advance-codex] reported that the write guard could not verify its inputs. Two of twelve failed. |
| 11 | All twelve exited 0 on 5953f6ce with Command Line Tools Git first among Git executables on PATH. |

The first two logs predate 5953f6ce. They do not independently attest the checkout SHA or resolved Git executable. The routing guard and test are identical from a29cffd0 through 5953f6ce. A green serial rerun cannot prove the cause. The dev-tools owner should check routing again on the reconciled branch before merge, retaining HEAD, Git path and separate failure output with any reproduction. Do not weaken the guard or increase deadlines based on this run.

## F2 · Residuals from the plan

- The dev-tools owner retains native Desktop and interactive Claude Code hook qualification at the next live client check. Inspect submit, entry and measured stop independently. The supervised CLI route supplies no proof of native hook delivery.
- The dev-tools owner retains the effective tool inventory drift investigation at the next Codex adapter qualification, as recorded in [the earlier sweep](../../unattended-phase-progress/notes/close-question-sweep.md). Matching client versions alone cannot establish a stable inventory. The controller must still refuse drift and require fresh qualification. No timing workaround is established.
- The dev-tools owner can track accounting for coding agents launched during a phase in [#174](https://github.com/vasiloglou/dev-tools/issues/174). In particular, the present evidence omits Gemini review usage and helpers without a recorded capture. This is separate from native hook delivery and inventory drift.
