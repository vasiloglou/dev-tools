# Evidence added at close

On 2026-11-29 the owner ruled, “You should run it only a the end of a milestone”. Commit `0e9d669` changed C7, the workflow and the project gates after record 009. The workflow SHA-256 at merge is `cbab7fcb0eae2bd1d0af07c7699e358ead0e055af5c60b59c57884334f64deda`. The close record triggers the operating-system matrix on main. C7 remains pending until all three jobs succeed. Release publication waits for that result.

[PR 65](https://github.com/vasiloglou/dev-tools/pull/65) reports local CI at `1c882f2` on all three platforms, with 724 tests passing on macOS and 723 on each Linux job. [PR 66](https://github.com/vasiloglou/dev-tools/pull/66) reports another full local matrix after integration, at `1ec5dfc`, with 861 passing on macOS and 860 on each Linux job. Both PRs also have three successful GitHub jobs. [PR 67](https://github.com/vasiloglou/dev-tools/pull/67) documents the cadence change, the stopped local matrix and the 902-test macOS result. Its [phase job](https://github.com/vasiloglou/dev-tools/actions/runs/46332931799) succeeded.

The close driver ran `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py review` at `8d5cad5`. It exited 0 and printed “Flow steps that no earlier step imports or runs (wrong order, or reached another way?) (0)”. The wording of individual leads still says “imports”. The review of an adopter's component index remains an adopter decision.

The phase 3 launch check covers the first send and resume through the documented implement commands. A coder launched another way can bypass the brief check. A human reading a diff is advisory. An adopting project controls its own policy files and can remove rules in a proposed commit. Using the base policy for replay is deferred to a future owner decision. Branch observations use local reachability. Squashes and cherry-picks can change attribution.

The independent phase reviewers did not review the later repairs in `dc057f7`, `f6bf52c`, `df281ba`, `2f2cbe7`, `c61ae5f`, `658a483`, records 007–008 or `6dc71ba`. The cadence change at `0e9d669` has driver verification. The independent close review covers the milestone evidence. Deferred phase 1 refactorings remain in record 002. The remaining issue-sweep items J7, J4 and K6 and sync-reports Q1–Q4 remain with their originating milestones.

## Release note for 0.1.21

Before the first `components_index.py write` after upgrading, move hand-authored text under `runs` or `run_by` to another key. The writer regenerates both values and overwrites existing text. Include this note in the published release.
