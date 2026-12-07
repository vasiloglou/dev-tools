# Findings ledger: pr-94-r1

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
| F1 | Default upgrade rejects the published 0.1.54 manifests in both variants | yes | blocking | fixed | da0dd7b0c767105fd7726a8c88640565f51a42ca | test_upgrade_from_supported_releases verifies both published 0.1.54 plugin variants upgrade with the default command and preserves both 0.1.53 controls. The two 0.1.54 cases refused the unlisted release manifests before repair. |
| F2 | A run that starts before the import window loses observations inside the window | yes | blocking | fixed | da0dd7b0c767105fd7726a8c88640565f51a42ca | test_capture_import_keeps_in_window_observations_from_earlier_runs retains 80 fresh tokens over two phases. The unchanged test retained only 50 tokens before repair. |
| F3 | The opt-in review watcher crashes and leaves stale state on Python 3.9 | yes | hardening | fixed | da0dd7b0c767105fd7726a8c88640565f51a42ca | test_review_usage_on_older_python_preserves_the_plain_review checks review text, terminal state and setup_unavailable. Confirmed directly on system Python 3.9.6 with a synthetic reviewer. |
