# Findings ledger: phase-1-r2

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
| F1 | Additional unstarted legacy fixtures | yes | blocking | fixed | 0c07093851349f10e26c82624faa0f6c189e4720 | The historical writer seeds old starts. New plans use reviewed objective fixtures. The 48-case progress, compatibility, execution and triage selection exited 0. |
| F2 | Missing comparison masks roadmap controls | yes | hardening | fixed | 0c07093851349f10e26c82624faa0f6c189e4720 | Confirm first. Isolate each invalid declaration and reject comparison setup failures. The installed effect control now approves before and after reversing the rule and refuses with the reversed rule. |
| F3 | Structured delegation checks lack coverage and a documented writer | yes | hardening | fixed | 0c07093851349f10e26c82624faa0f6c189e4720 | Plan guidance and the discussion template specify a structured delegation entry. Both plugins exercise prior delegation, a delegated register entry and removed review history. |
| F4 | Roadmap brief omits outcomes | yes | hardening | fixed | 0c07093851349f10e26c82624faa0f6c189e4720 | Both canonical reviewers include every declared outcome as a single JSON line. Both workflow fixtures check the exact outcomes. |
| F5 | Template uses unsupported Verify suffix | yes | hardening | fixed | 0c07093851349f10e26c82624faa0f6c189e4720 | The installed template Verify line contains only the command. A focused case uses the actual template and refuses an unrelated command. |
| F6 | Superseding manual confirmation refused | yes | hardening | fixed | 0c07093851349f10e26c82624faa0f6c189e4720 | Validate all prior owner rows. Require a unique latest matching declaration. Tests cover supersession, stale latest, delegated drafts and duplicate digests. |
| F7 | Estimate overrun requires a record | yes | completeness | fixed | d50d693cab19a11296c770080edbea426ffe3d82 | The phase ruling records native counts for 8493b773 with original estimates and the component and reachability shares. Preserve final measurements in the completion record. |

The owner allowed one review of the corrected commit and required a stop on a remaining blocker. F1 was reproduced by execution. F2 through F6 were checked by source inspection. F7 uses the planning comparison. No phase completion or further round is authorized by this ledger.

The owner subsequently requested all seven repairs and one further independent Claude Code review. Continue under auto=true only if unblocked.
