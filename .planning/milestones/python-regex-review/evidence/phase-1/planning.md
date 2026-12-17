# Phase 1 entry evidence

The [plan ruling](../../001-plan.md) is committed at `ccca402149c8d1d412f93537e7965ec17656285a`. At entry the [presented spec](presented-spec.txt) was a proposal. No implementation, independent spec review, phase approval or measured implementation turn is claimed.

## Local setup

Released dvtm 0.2.45, Codex, branch `codex/python-regex-review`. Commands used the release’s `bin/dvt-python` and scripts under its `skills/` except where noted.

| Check | Observation |
|---|---|
| `workflow-routing/scripts/setup.py resolve --project . --harness codex --requested milestone` | Exited 0, milestone |
| `process-phase/scripts/phase_tool.py milestone setup --name python-regex-review --phase phase-1 --harness codex --format json` | Exited 0, `plan_approved`. The plan and its review history remain frozen. |
| `components/scripts/ontology_admission.py --root . start --kind phase --target python-regex-review/phase-01` | Exited 0, admitted under project grace. No ownership snapshot. Start ID `1f2f83ae68fc7ca46158dc302efcf4a68d29ca4ddd308efdcade8d17b2f09652`. |
| `commit-checks/scripts/install.py --phase-readiness --root . --target origin/main` | First [exited 1](readiness-initial.json) for the missing hook. The owner chose “Install the project hook in this clone”. Home paths in the initial remedy are replaced by `<home>`. |
| `uv run --no-project --python 3.11 python skills/commit-checks/scripts/install.py` | Project installer exited 0. The clone’s local `core.hooksPath` is `skills/commit-checks/hooks`. This binding is shared by linked worktrees. |
| Same release readiness command | [Exited 0](readiness-installed.json), managed hook active, index selected, project rules unselected, reachability enabled. No exception. This inspects setup only. |
| `skills/commit-checks/scripts/reach_gate.py begin --target origin/main --state .planning/milestones/python-regex-review/notes/phase-1-reach-start.json` | Project companion exited 0. Preserve the [start](planning-reach-start.json) and matching local Git ref through phase completion. |

Installer warning, verbatim.

    GND: gnd 0.7.1; revision mismatch (tested a3d23770ee9cff395b18614345e26040d0ffb7bf, observed 391db8dea8f0fd488d1e07fce7fae34d3579bb52, installed distribution direct_url.json)

The local GND installation was unchanged. Use beast-3 with the pinned revision for the selected verification. No CI or product tests ran during planning.

## Planning measurements

`process-phase/scripts/phase_tool.py status --planning --milestone python-regex-review --phase phase-1 --format json` exited 0. Both worktree measurements were new against Git. Neither had an initial or previous committed spec.

| Draft | Words | Gates | SHA-256 |
|---|---|---|---|
| Initial working draft | 4217 | 16 | `c996bd76b64caf98a0826f2b967acdb22a66b774ba9fb5428530710d360a99ad` |
| Clarified schema controls and independent runner selection | 4328 | 16 | `7f58ce1494f30c65cfd686c31d2b4cb280ed82611d7016ef40d1cac7d340dc8e` |

The unchanged approved plan retains its initial growth warning, 2611 words and 7 gates at 4d48e3f5, 3523 and 12 at 1f0e6706, now 3800 and 21. Both phases remain in scope. No added, removed, deferred, early or transferred obligations were reported. The phase owner gate was pending at measurement.

## Feasibility

A1 measures inventory and checker exits separately. A refused commit cannot create the range fixture, so the stories build the same tree in a separate disposable history. H3 gives G and G2 different tip-base counts while holding policy constant. E2 uses a readable snapshot even when trusted policy is malformed, allowing the later command to run. S1 supplies the checker identity independently of the candidate. These are design checks. Actual observations belong to execution.

## Owner decision

The [ruling](../../notes/phase-1-ruling.md) on 2026-12-16 adopts the corpus and D1–D6. After the dated marks and planning evidence link update, the planning reader exited 0 with 4,366 words and 16 gates at SHA-256 `25c49515d245e6ff5ad41c6a6676781ad1d8e0146c83c7ee9573d1497b016b36`. No scope or transfer changes.
