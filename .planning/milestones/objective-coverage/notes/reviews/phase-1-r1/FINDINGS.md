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
| F1 | Governed entry and retention exclude v3 | yes | blocking | fixed | 109c64abe8788b4b1fa4fde0981533a61fb4dcf5 | Unit.scope and retain compare only with v2. Exercise both with real hooks. test_governed_native_start_and_resume and both versions of test_r1_retain_ruling_and_phase_base protect entry and retention. |
| F2 | Tests use obsolete new starts | yes | blocking | fixed | 109c64abe8788b4b1fa4fde0981533a61fb4dcf5 | Record integrity and dependency checks refused before the old checkpoint. Preserve historical controls. test_progress_record_integrity, test_progress_dependency_evidence and historical merge and amendment controls use the prior writer. Current checks refuse unstarted historical successors. |
| F3 | Source text can imitate a digest | yes | blocking | fixed | 109c64abe8788b4b1fa4fde0981533a61fb4dcf5 | Both installed readers accepted invalid IDs and unescaped lines. test_source_identifiers and test_review_quotes_multiline_excerpt reject unstable keys and quote multiline clauses. |
| F4 | A migration can assign a new obligation to a completed phase | yes | blocking | fixed | 109c64abe8788b4b1fa4fde0981533a61fb4dcf5 | Both setups accepted comparisons assigned to the historical phase. test_migration_cannot_assign_completed_work accepts only the unstarted phase. |
| F5 | Optional roadmap plan review | yes | blocking | fixed | f8bd45b487dceb41e439719be5f630e053c80f3c | The original positive path approved without review. The owner required independent source comparison for delegation and allowed explicit manual confirmation. test_roadmap_missing_source_comparison, test_roadmap_source_comparison and test_roadmap_manual_source_confirmation exercise both installations. |
| F6 | Automatic attribution drops v3 | yes | blocking | fixed | 109c64abe8788b4b1fa4fde0981533a61fb4dcf5 | The mixed receipt test attributed two open phases to phase 1. test_automatic_scope_follows_open_approvals_and_freezes_on_submit retains both versions. |
| F7 | Decorated duplicates ignored | yes | hardening | fixed | 109c64abe8788b4b1fa4fde0981533a61fb4dcf5 | Ten installed cases accepted a second proof. test_decorated_duplicate rejects five decorations in both plugins. |
| F8 | Multi-command verify rejected | yes | hardening | fixed | 109c64abe8788b4b1fa4fde0981533a61fb4dcf5 | Six listed command cases refused. test_roadmap_listed_commands accepts three forms and refuses an unrelated command. |
| F9 | Directory path refused | yes | hardening | fixed | 109c64abe8788b4b1fa4fde0981533a61fb4dcf5 | The first valid child failed before the sibling check. test_receipt_directory_boundary admits the declared child and rejects a sibling. |
| F10 | Unpadded legacy active phase | yes | hardening | fixed | 109c64abe8788b4b1fa4fde0981533a61fb4dcf5 | Both installations asked for a binding for phase 1. test_unpadded_legacy_wave normalizes the active phase and still rejects a different one. |
| F11 | Minimum proof and migration decisions | yes | hardening | fixed | 109c64abe8788b4b1fa4fde0981533a61fb4dcf5 | Missing intervals failed in the parser before GND. Inspect receipt protocol separately. test_minimum_observation_judged_at_plan_gate now exercises objective_covered. Version checks select the receipt protocol and require a historical checkpoint to replay older syntax. |
| F12 | Receipt paths and size | yes | completeness | fixed | 639ed41bcb551e661aa1a99e31a178c82b4bbc37 | The canonical reviewer, parity runner, test helpers and derived evaluator files exceed the original path estimate. Amendment 639ed41b and checkpoint 138ca9b2 add the ten omitted paths. Retain estimate variance in the record. |
