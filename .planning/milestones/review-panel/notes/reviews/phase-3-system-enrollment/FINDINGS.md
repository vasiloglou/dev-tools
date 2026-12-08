# System enrollment review findings

Claude Code reviewed the scoped source and test diff at high effort with tools
disabled and returned CHANGES_REQUESTED.

| ID | Disposition | Evidence |
|---|---|---|
| B1 | Open deployment dependency | The workflow is deliberately read-only. The trusted writer is the separately run coordinator, whose existing transaction API initializes and writes state. A deployed writer under that account is still required. No elevated worker or cross-account integration was available on this Mac. |
| B2 and B3 | Repaired locally | Registry enrollment uses canonical checkout paths and enrolled ancestors. It no longer depends on a Git version, Git configuration or a common-directory path reported by a mutable gitfile. A fixture disconnects the linked worktree's Git metadata and still refuses legacy launch. |
| B4 | Repaired locally | A provisional local pin without system enrollment requires migration and cannot select a coordinator. |
| B5 | Rejected after checking generated assets | Both plugin copies were rebuilt and package checks cover exact generated contents. The approved review packet was limited to source and test diffs. |
| H1 | Repaired locally | A mutation in a read-only coordinator transaction refuses rather than silently discarding the change. |
| H2 | Confirmed | PanelRefusal extends Stop. Public CLI and structured audit checks exercise refusal paths. |

Live activation and the deployment writer remain pending. Later local
repairs have fixture evidence. This review did not inspect those later bytes.
