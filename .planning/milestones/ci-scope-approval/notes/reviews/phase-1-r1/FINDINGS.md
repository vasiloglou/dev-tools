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
| F1 | check.py snapshot passes an approval starting with a dash to git config, which would abort | no | hardening | rejected | -- | git 2.54 (local and beast-3) stores -1 and --bad as values, exit 0; tests/test_commit_checks.py test_scope_approval_range_refusals[dash] refuses --local as ambiguous_scope |
| F2 | examples/components-check.yml keeps a stale check.py pin while adding the approval variable | yes | blocking | fixed | 7cd375e6 | the pin matched no copy (pre-existing, IF-5); test_scope_approval_examples_template_pins_the_delivered_checker fails before the fix |
| F3 | --scope-from-index is accepted with --range, and the index view outlives an in-process main call | yes | hardening | fixed | 7cd375e6 | changed --range BASE..HEAD --scope-from-index exited 0 before; the leak needs an in-process caller, which only tests are; test_scope_approval_index_flag_is_refused_for_a_range_and_does_not_leak fails before the fix |
