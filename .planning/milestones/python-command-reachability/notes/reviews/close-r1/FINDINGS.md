# Findings ledger: close-r1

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
| F1 | Phase 3 allowed a different decorator or forwarding line and omitted the guard span | yes | blocking | fixed | 7da0a40e00e6e01141f0a5ce2a6fdae4ee98a66f | The corpus key names the exact owned spans. test_forwarded_handler_from_shared_console_fixture requires their presence. |
| F2 | The corpus lacked a guarded scenario and static answer key | yes | blocking | fixed | 7da0a40e00e6e01141f0a5ce2a6fdae4ee98a66f | Added both outcomes of a conditional wrapper and exercised runtime and static answers. |
| F3 | The close budget fixtures could not be reconstructed from repository files | yes | blocking | fixed | 7da0a40e00e6e01141f0a5ce2a6fdae4ee98a66f | replay-command-close.py reconstructs the Git fixture, transient reports and both limit controls. |
| F4 | Invalid invocation flags and scenario input produced an infrastructure code | yes | hardening | fixed | 7da0a40e00e6e01141f0a5ce2a6fdae4ee98a66f | Five red cases now require invalid_input. The missing-engine integration retains infrastructure. |
| F5 | Phase 4 omitted convergence counts and dispositions for S1 | yes | completeness | fixed | 62a759f926700c261a69420e569bf34684a72a76 | The close packet includes the append-only Phase 4 review supplement. |
| F6 | The close verification grouped successful and expected-refusal replay commands under one exit | yes | completeness | fixed | 62a759f926700c261a69420e569bf34684a72a76 | The new replay receipt includes all expected and measured exits and the close verification shows them together. |
