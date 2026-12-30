# Findings ledger: pr-322-r1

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
| F1 | dvtp invocations silently use branch attribution (usage_capture.py lines 177–182) | yes | blocking | open | — | On beast-3 both packaged hooks saw reader/phase-1 on topic. With a valid other/phase-2 spec, /dvtp:process-milestone-phase 2 other credited reader/phase-1. Its dvtm counterpart credited other/phase-2. /dvtp:process-milestone reader also got spurious phase credit. Support both prefixes in the parser and malformed-command guard. |
| F2 | Mixed versions create unreplayable usage (usage_capture.py lines 212–229) | yes | blocking | open | — | Head arm --auto followed by base 245bee81 submit and stop wrote scope milestone with a null milestone. Head import exited 0, report --rollups with that digest exited 1, and read_snapshot reported inconsistent scope binding. Keep auto state invisible to legacy hooks or prevent incompatible writes. Test upgrade and fallback. |
| F3 | A manual driver assignment persists after completion | yes | hardening | open | — | Entry and completion exited 0. After 002-phase-1.md, an ordinary turn retained reader/phase-1 implementation. Explicit arm --auto restored project scope. The PR explicitly requires manual restoration, so I disagree with blocking for C5. Carry restoration into the workflow that arms the driver. |
| F4 | Phase prompts before a spec exists or with added prose get no milestone | yes | completeness | open | — | With reader open, process-phase 3 reader without a spec and a valid phase invocation with trailing instructions both produced project-only rows. Consistent with the exact command and spec requirements. Clarify the policy for planning turns. |
| F5 | Site instructions omit automatic mode | yes | completeness | open | — | docs/coders.html line 130 and docs/token-accounting.html line 192 are unchanged and omit arm --auto. Update both in this PR under the project site rule. |
| F6 | Review capture reports a nonexistent explicit binding | yes | hardening | open | — | Replayed synthetic Codex and Claude review launches with automatic mode and a matching branch. Both produced project / explicit_binding / review with null milestone. Require a separate manual review binding or describe the actual basis. |
| F7 | Custom planning folders are ignored | yes | completeness | open | — | Moved the fixture to .elsewhere and configured planning_dir there. process-milestone reader returned project only. The current docs describe .planning. Align lookup with the configured folder or state this limitation. |
| F8 | GND and model controls cover uniqueness only | yes | completeness | open | — | The model covers candidate counts. Invocation precedence, spec existence and ready approvals are selected in Python. The model mutation test calls unique_scope. I verified through the hook that two milestones yield project-only and an explicit command selects one. Add public-path controls for the selection rules. |
| D1 | Driver finding. A tag can redirect attribution to another branch (usage_capture.py line 190) | yes | blocking | open | — | With branches topic and heads/topic assigned to reader and unrelated, submit/stop credited reader, then unrelated after git tag topic, then reader after deleting the tag. The branch never changed. Also reproduced lost attribution with #173 at 9cca4758. Use git branch --show-current as milestone_state does and exclude detached HEAD. |
| D2 | Driver finding. Unrelated progress errors erase a valid assignment (usage_capture.py lines 151–164) | yes | hardening | open | — | An approval for heads/topic with malformed progress JSON changed the topic branch result from reader/phase-1 to project. Removing that progress file restored reader/phase-1. Filter approvals by branch before reading progress and keep failures conservative for relevant candidates. |
