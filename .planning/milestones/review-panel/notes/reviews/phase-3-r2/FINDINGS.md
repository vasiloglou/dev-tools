# Phase 3 review round 2 findings

Claude Code reviewed the repaired source diff at high effort with tools
disabled. Verdict CHANGES_REQUESTED. Phase 3 remains open.

| ID | Finding | Disposition | Evidence |
|---|---|---|---|
| B1 | A workflow writer with unrestricted Git metadata can unset or redirect the operator pin | Open for production | The local policy works when the Git common directory and the externally pinned settings and coordinator paths are protected. The managed local workspace provides a read-only Git metadata policy, but shipped workflows have no verified cross-host write boundary yet. Activation requires an operator-owned enrollment source or equivalent enforced protection. |
| B2 | The CLI can produce gate evidence in a legacy project | Locally repaired | The CLI requires operator-pinned enrollment before resolving a gate. The negative fixture proves refusal in a legacy project. |
| B3 | A nested project path can bypass local enrollment lookup | Locally repaired | Settings resolve through the containing Git checkout. A nested-directory invocation and a linked worktree both refuse legacy dispatch. |
| H1 | A revision expression could be accepted as a moving ref | Locally repaired | Verify the exact ref with Git before resolving its commit. Rechecks retain the current base/head validation. |
| H2 | The independent seat might be accepted without quorum | Rejected | The unchanged coordinator gate requires at least three completed seats for project-panel evidence. The separate, owner-approved single-reviewer exception remains explicitly labeled. |
| C1 | Capability, production dispatch and publishing are unverified | Open | The qualified production coordinator, runtime and two-profile live evidence are pending. The evidence retained here is local test and independent source-review evidence. |

The findings tied to the previous operator-pin repair triggered convergence.
No claim of independent review is made over the later local corrections.
