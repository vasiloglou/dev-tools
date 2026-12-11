# Findings ledger: plan-r2

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| N1 | Mixed delivery lacks distinct discovery and script paths | yes | blocking | open | — | The current examples deliver primary copies to .claude/skills and the milestone example shows a second .agents/skills destination. Synced skill commands still refer to .claude/skills. Make each harness's destinations and script resolution explicit and test migration of managed copies. Whether any two visible copies collide at runtime remains to be tested. |
| N2 | Codex metadata and its negative control are unspecified | yes | hardening | open | — | The builder excludes agents/ and Codex documents a separate allow_implicit_invocation policy in agents/openai.yaml. Design a Codex-specific control and probe the existing behavior. Actual treatment of the Claude-only flag in Codex remains unverified. |
| N3 | An upgrade can expose implicit entry without setup | yes | blocking | open | — | The opt-in file is proposed, but neither plan nor spec binds it to a mechanical mutation-entry check. Verify the check with a globally installed plugin in an unrelated repo and in an existing repo that upgraded without setup. |
| N4 | The offline setup command includes a live harness case | yes | blocking | open | — | The draft puts A9 in the setup pytest suite, while normal CI does not launch authenticated agents. Keep deterministic artifact checks in pytest. Specify a separate live command that grades retained traces with a fixed case count. |
| N5 | Implicit skill loading changes the permission and delegation surface | yes | blocking | open | — | Current Claude frontmatter pre-approves write and Git mutation tools when invoked, and auto=true is a skill argument. Narrow the implicit entry and verify model-supplied arguments cannot supply owner delegation. Existing harness deny and ask rules still apply. No live unauthorized mutation was demonstrated. |
| N6 | Final rehearsal scope and failure recovery are unbounded | yes | hardening | open | — | The full cross-product could require 864 scored runs under the current reading. Freeze a risk-based case-to-cell matrix and total budget, and define the owner ruling or new frozen run that follows a failed gate. Keep failed runs in evidence. |
| N7 | Existing adoption entry point has no relationship to routing setup | yes | completeness | open | — | adopt-devtools already surveys an existing project and prepares its sync config. State adoption and sync first, routing setup after artifacts resolve, including when an upgrade triggers each. |
