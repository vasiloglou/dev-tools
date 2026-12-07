# Findings ledger: phase-1-r1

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
| F1 | Project shutdown calls were unseen | yes | blocking | fixed | 757c5026222d1b20a543281e3f573f14d2c31b64 | test_console_traces_project_shutdown_callbacks |
| F2 | A preloaded non-target module could redirect the run | yes | blocking | fixed | 757c5026222d1b20a543281e3f573f14d2c31b64 | test_console_rejects_preloaded_non_target_module |
| F3 | The project could take priority over the standard library | yes | hardening | fixed | 757c5026222d1b20a543281e3f573f14d2c31b64 | test_console_uses_standard_library_before_project_paths |
| F4 | The NUL validation checked the wrong character | yes | hardening | fixed | 757c5026222d1b20a543281e3f573f14d2c31b64 | test_console_rejects_only_actual_nul |
| F5 | Binary stdout invalidated a completed run | yes | completeness | fixed | 757c5026222d1b20a543281e3f573f14d2c31b64 | test_console_keeps_binary_stdout_as_observation |
