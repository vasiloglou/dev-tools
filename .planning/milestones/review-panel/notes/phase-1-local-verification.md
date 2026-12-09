# Phase 1 local verification

Owner authorized implementation on 2026-12-07 against `plugins-v0.1.74`, commit `d87dd092315d492f29704c3336759f6ce2e60a76`. The approved input is preserved as [phase-1-owner-approved.md](phase-1-owner-approved.md). The branch is `codex/review-panel-phase-1`.

## Verification

| Gate | Result |
|---|---|
| `DVT_REQUIRE_PANEL_BOUNDARY=1 DVT_PYTHON=python3.13 /private/tmp/pr99venv/bin/python -m pytest tests/test_review_tool.py -q -k test_panel_` | Exited 0 with 11 passed, including four local macOS denials with no skip |
| `DVT_REQUIRE_PANEL_BOUNDARY=1 DVT_PYTHON=python3.13 /private/tmp/pr99venv/bin/python -m pytest tests/test_review_tool.py tests/test_plugins.py tests/test_release_plugins.py tests/test_own_index.py -q` | Exited 0 with 122 passed and 2 skipped |
| `python3.13 devtools/build_plugins.py --check` | Exited 0 |
| `python3.13 plugins/dvtm/skills/components/scripts/components_index.py --check --strict` | Exited 0 |
| `python3.13 skills/commit-checks/scripts/reach_gate.py phase --target plugins-v0.1.74 --state .planning/milestones/review-panel/notes/reach-start.json --summary` | Exited 0, zero cumulative obligations and zero missing. [Report](phase-1-reach-report.json). |
| `python3.13 skills/commit-checks/scripts/check.py --staged` | Exited 0, including component index and search |
| `git diff --cached --check` | Exited 0 |

The two generated plugins are at `0.1.75` in the implementation worktree. The canonical source and test diff relative to the pinned baseline has SHA-256 `7059bb70607be75fe71b37ca6b781739667e1de3d756c7e54b4c808982eeec64`, as produced by `git diff --binary HEAD -- skills/milestone/process-phase/scripts/review_tool.py tests/test_review_tool.py`.

## Boundary

- The offline fixture dispatch observed identical payload bytes for all seven seats in both profiles and no request above high. Packet mutation, synthetic/project grant confusion, stale safety generations and controls that differ from the pin are refused.
- The macOS probes exercise real file read/write, executable and local egress denial with a deterministic non-model executable for each CLI seat. They do not prove that a live proprietary CLI preserves the final model-visible context, emits trustworthy effective effort evidence, or supports restricted serving egress. The checked launcher denies network access. No live CLI or panel reviewer was launched.
- Installed artifacts observed without launching review were Codex CLI `0.174.0`, Claude Code `2.1.337`, Kimi `2.9.1` and Gemini CLI `0.72.1`. Qualification against live artifacts, provider backends and the approved egress implementation remains due at Phase 3 activation.
- The final independent diff review is pending a scoped grant for the canonical source and test diff. This is a local verification note and carries no phase-close or release ruling.

## Refactoring review

The legacy review entry points retain their existing dispatch and output behavior. The panel extends the same shipped helper and reuses its brief validation and redirect refusal, while keeping the coordinator and activation checks outside the legacy command entry points. The duplicate plugin changes are generated from the canonical source.

## Independent review repairs and focused recheck

Claude's [round-one review](reviews/phase-1-r1/review.md) requested changes. The local reproduce-before-fix test group failed on the detached contract, detached root and missing interrupted-witness recovery. The [findings ledger](reviews/phase-1-r1/FINDINGS.md) also records the verified synthetic-admission gap and the previously present future import.

- Repaired panel and mandatory boundary group exited 0 with 15 passed.
- Review-tool, plugins, release and own-index suite exited 0 with 126 passed and two skipped.
- Build, strict index, and [repaired reachability](phase-1-reach-repair-report.json) checks exited 0. The reachability comparison had zero cumulative obligations and zero missing.
- Python 3.11.15 imported the canonical helper and the new forward-annotated types without a NameError.
- Follow-up diff sent at high with tools disabled. Scope was the same two files and SHA-256 824ec642451a52a9b84b339f9264aa7ca4aceac88b096b007b1a0abcb5db711d. No live panel provider calls were made.

## Final bounded repair checks

Round two prompted the exact persisted grant check, distinct panel quorum and explicit exception evidence, answer instructions bound to the packet, and separation of an ordinary network failure from a control mismatch.

- Final panel and isolation group exited 0 with 17 passed.
- Final focus and affected-consumer regression exited 0 with 128 passed and two skipped.
- Build, strict index, and [final phase reachability](phase-1-reach-final-report.json) exited 0; cumulative reachability found zero obligations and zero missing.
- The final scoped diff has SHA-256 3b97f3e0eed044e42d09db5932311866ac4eda267eb8df34f486b4dc4ca2f198. One bounded final diff review is pending.
- Live panel calls used: 0 of 28. The native offline launcher denies egress. Actual client transport, identity and effort proof remain required before a live CLI route can launch.

## Phase 1 close candidate

After the bounded review, the exact provider-control digest is required before dispatch, contract-attested effort is identified separately from observed effort, and diff staleness uses a real ref. Current fixtures exited 0 with 18 passing panel tests and four real isolation probes. The final affected-consumer run used the local pinned release repository for fixture fetches and exited 0 with 129 passed and two skipped. No live reviewer requests were dispatched through the panel.
