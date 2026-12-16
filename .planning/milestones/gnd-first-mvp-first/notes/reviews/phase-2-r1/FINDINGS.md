# Findings ledger: phase-2-r1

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
| F1 | A future mode blocked a phase approved before plan sets. | yes | blocking | fixed | e84e08fe | Check committed approval and numbered plans for this phase. Exercise pre-catalog entry and a different phase with no qualifying approval. |
| F2 | An earlier committer timestamp or a directory without a slug changes the binding. | no | hardening | rejected | — | The path-limited traversal returned the original first. The phase reader and creator both require a suffix. See the history reproduction. |
| F3 | Missing controls for absent, changed and older selections. | yes | completeness | fixed | e84e08fe | The review selection adds 16 cases. Twelve established existing behavior and four exposed gaps. |
| F4 | Looping settings escape the scoped refusal. | yes | hardening | fixed | e84e08fe | Observed INTERNAL on the public check. Reject the symlink before resolving. Both installed checks now return BAD_PREREQUISITE. |

[Reproductions](../../phase-2/reproduction.md) and [final selection](../../phase-2/repaired.ids). The complete review covered 742566d4. The repair was verified on beast-3 and received no further independent review.
