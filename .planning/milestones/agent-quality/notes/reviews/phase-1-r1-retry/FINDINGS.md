# Findings ledger: phase-1-r1-retry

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
| F1 | Signed commit presentation polluted machine records | yes | blocking | fixed | 380043d | test_signature_display_does_not_change_machine_records uses an ephemeral fixture signing key. |
| F2 | Configured ignore-revisions file changed blame or prevented it from running | yes | blocking | fixed | 380043d | test_blame_ignores_local_revision_preferences. An empty argument still opened the missing file on Git 2.53.0. The negated option clears the list before Git opens it. |
| F3 | Staged root could not be checked | yes | blocking | fixed | 380043d | test_pending_first_commit exercises both exits on an unborn branch. |
| F4 | Counted WIP commits lacked a writer at three sites | yes | blocking | fixed | 380043d | test_pause_commit_sites_require_attribution covers Implement, Orient and hand-off. |
| F5 | A pathspec from a subdirectory silently selected zero files | yes | hardening | fixed | 380043d | test_pathspec_from_subdirectory covers caller-relative and top-level magic. |
| F6 | Two source-tree links dangled | yes | completeness | fixed | 380043d | test_coders_references_resolve_in_source checks the skill name and both workflow entry points. |
| F7 | The prepared message merge had no executable fixture | yes | completeness | fixed | 380043d | The review found the command already worked. test_close_merge_preserves_prepared_trailer exercises an actual conflict, --no-edit, the stored trailer and the gate. |

One reviewer is one reviewer. Initial independent opinion, seven findings, four blocking. The six pre-repair controls for F1–F6 failed. F7 measured the missing test and already-working behaviour. The repairs use direct regression gates.
