# Findings ledger for phase-6-r1

Reviewed aed65b3c. This ledger records the coordinator’s dispositions. The reviewer has given no separate opinion on subsequent changes.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Python audit rows contradicted the reviewer instructions | yes | blocking | fixed | 8cb3e787 | A faithful Python reply failed BAD_AUDIT. Align inventory and question while requiring non-Python coverage. See audit_rows and non_python_coverage. |
| F2 | Changing installed wording invalidated accepted waves | yes | blocking | fixed | 8cb3e787 | A wording edit broke replay and a changed brief could be accepted. Bind the historical brief and question. See historical_brief and reject_rewritten_audit. |
| F3 | A fresh clone lacked candidate evidence | yes | blocking | fixed | 8cb3e787 | Completion returned HISTORY. Verify every candidate parent and single-branch clone in portable_history and retained_parents. |
| F4 | A track could modify its own rehearsal inputs | yes | blocking | fixed | 8cb3e787 | A paid request could be admitted but never accepted. Deny collisions before dispatch with rehearsal_overlap. |
| F5 | Amendment reopened unauthorized product movement | yes | blocking | fixed | 8cb3e787 | An amendment laundered earlier changes. Keep the first boundary through merges with movement_before_amendment. |
| F6 | Clarification forced an extra wave | yes | completeness | fixed | 8cb3e787 | Unchanged execution became impossible to complete. Validate the clarification link, protect material changes and require fresh green. See clarification, clarified_lock, material_amendment and gap_completion. |
| F7 | A deleted branch blocked unrelated work | yes | blocking | fixed | 8cb3e787 | Pruning a completed branch left stale reservation dependencies. Retain verified local acceptance for scheduling only. See deleted_branch. |
| F8 | Legal JSON separators broke declarations | yes | hardening | fixed | 8cb3e787 | Raw Unicode separators were interpreted as new lines. Verify the two native declarations using json_separators. |

The regression names use test_execution_r1_ in tests/test_tools.py. S1–S3 share the decision and coverage readers and use explicit audit wording. The recovery protocol retains the reviewed candidates in the landing ancestry. It requires permission to retain all candidates and excludes private content. This evidence does not authorize live trials or actual payments.
