# Findings ledger: pr-106-r1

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
| F1 | Exact writer-version allowlist blocks installed clients | yes | blocking | fixed | 4b05f43 | Accepted installed Codex 0.174.0 and Claude 2.1.337 after checking real trace fields. test_current_cli_writer_versions_retain_usage_and_replay exercises both. |
| F2 | A phase started and completed in one prompt cannot satisfy entry | yes | blocking | fixed | 4b05f43 | The process-milestone contract now requires a fresh driver turn after arming and a completed turn before advancing. auto=true delegates approval and a stream controller may run those turns; a native driver resumes at the prompt boundary. |
| F3 | Hook and check can resolve different worktrees | yes | hardening | open | — | Reviewer reproduced the main-checkout event with a linked-worktree check. Add a precise worktree diagnostic. |
| F4 | A second Claude submit supersedes the earlier run | yes | hardening | open | — | Reviewer reproduced lost usage in a synthetic trace. Reconcile superseded turns before allowing completion. |
| F5 | Shared journal rewrites grow with all projects | yes | hardening | open | — | Reviewer timed a 187 MB journal. Bound storage or use incremental writes. |
| F6 | Skill instructions alone enforce the gate | yes | completeness | open | — | Source search found no automatic call from a phase script. Define the intended enforcement guarantee. |
| F7 | HOME-less invocation can raise before argument handling | no | hardening | open | — | Reviewer did not reproduce the HOME-less case. Needs a fixture before treating it as a defect. |
