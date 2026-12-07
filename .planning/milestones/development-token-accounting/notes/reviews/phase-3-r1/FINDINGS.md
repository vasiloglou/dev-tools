# Findings ledger: phase-3-r1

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
| F1 | Unrelated child session can be credited to a parent | yes | blocking | fixed | follow-up packet | Validate Claude parent/session and agent file lineage and validate Codex child identity and root turn. |
| F2 | Captured runs disappear after worktree removal | yes | blocking | fixed | follow-up packet | Preserve a corroborated Git project digest across worktree removal and surface old unfenced data. |
| F3 | Unavailable measurements hide their cause | yes | hardening | fixed | follow-up packet | Retain safe status reasons and aggregate them in capture coverage. |
| F4 | Optional capture setup can stop the default review | yes | blocking | fixed | follow-up packet | Only setup failure falls back to the original mode. Record capture status and preserve the review. |
| F5 | Duplicate Claude start claims interruption | yes | hardening | fixed | follow-up packet | A new ambiguous start supersedes the open run without asserting interruption. |
