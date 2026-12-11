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
| F1 | Provider SystemExit escapes | yes | blocking | fixed | 8f09497 | test_provider_exit for both numeric exits and a text diagnostic. KeyboardInterrupt still propagates. |
| F2 | Constant terms treated as bound inputs | yes | hardening | fixed | 8f09497 | test_unsupported_term with a string and integer. The pinned GND validator itself rejects a bare dollar sign. |
| F3 | Fixture names obscure unsupported shapes | yes | hardening | fixed | 8f09497 | test_operation_parameter and test_unsupported_effect reproduce the renamed inputs and check the outcome. |
| F4 | Provider output leaks onto selection stdout | yes | blocking | fixed | 8f09497 | test_provider_diagnostic exercises positive and negative answers from a provider that prints 99. |
| F5 | Output guards have no regression cases | yes | hardening | fixed | 8f09497 | test_output_guard. Four cases failed after removing the three guards in a disposable copy. The original behavior was correct. |
| F6 | Importable GND from a different source is selected | yes | hardening | fixed | 8f09497 | test_reject_unpinned_distribution supplies wrong-revision and wrong-repository metadata. |

One reviewer, six findings, two blocking. This was the initial phase diff review. The pre-repair regression run had 12 failures, including an expectation corrected for the real validator's handling of a bare dollar sign. After repair both interpreter layouts ran 31 cases with zero skips. A second round will read the repaired bytes.
