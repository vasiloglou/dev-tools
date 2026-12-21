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
| F1 | The evidence Reading gives the digest suffix as 2142 instead of 8b7e | yes: scope-digest.md said 773ab97e…2142; shasum of scope.json ends 8b7e (2142 is the end of the earlier 73c2577d digest) | hardening | fixed | 7bfbb824 | Transcription; no test applies (evidence prose). The five captured outputs were correct. |
| F2 | CONTRIBUTING omits the proof regeneration a skill edit needs | yes: the evidence run 1 point 2 shows workflow-check exit 3 stale_proof after a skill edit, and the section was silent on it | hardening | fixed | 7bfbb824 | The section now says a skill or agent edit still needs workflow-check --verify-stdin --scope-from-index; a bump does not. Documentation; no test applies. |
| F3 | CONTRIBUTING puts commit before approval and names only ci_local.sh as content-pinned | yes: the hook refuses an unapproved scope (auto-intake.md line 34; this phase's own commit needed the approval first); scope.json has 19 rows without pin | hardening | fixed | 7bfbb824 | Order is now refresh, approve, regenerate the proof, commit; all other exclusions are named as content-pinned. Members are counted files only (58 of 207 under plugins/dvtm are Python), so the text says "code file the index counts". |
