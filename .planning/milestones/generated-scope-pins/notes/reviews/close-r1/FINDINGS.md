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

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Key | Criterion | Reproducer | Owner | Target | Artifact | Evidence | Impact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | The old plan digest suffix is b6b, not b6a | yes: the plan blob at 9fef2998 ends 1b6a | hardening | fixed | 756b27c4 | evidence prose; no test applies | close-plan-digest | plugins | shasum of the pre-repair plan blob | owner | - | .planning/milestones/generated-scope-pins/evidence/close/verification.md@23ec322eac31d157b68d74d7f9568f0d6a5df0861784ba6d656e742d5a6eb1e0 | .planning/milestones/generated-scope-pins/evidence/close/verification.md@23ec322eac31d157b68d74d7f9568f0d6a5df0861784ba6d656e742d5a6eb1e0 | none |
| F2 | Row 10 says fixed without a passing hosted run | yes: the only recorded dispatch failed commit checks | hardening | fixed | 756b27c4 | row restated as pending; the merge is gated on the re-dispatch | close-ci-claim | approval | read the hosted checks section beside row 10 | owner | - | .planning/milestones/generated-scope-pins/evidence/close/verification.md@23ec322eac31d157b68d74d7f9568f0d6a5df0861784ba6d656e742d5a6eb1e0 | .planning/milestones/generated-scope-pins/evidence/close/verification.md@23ec322eac31d157b68d74d7f9568f0d6a5df0861784ba6d656e742d5a6eb1e0 | none |
| F3 | The CI failure sentence blurs which digest was present during the run | yes: the sentence put both additions after the run | hardening | fixed | 756b27c4 | sentence reordered: 773ab97e before the run, 73c2577d after | close-ci-wording | approval | read the hosted checks sentence in order | owner | - | .planning/milestones/generated-scope-pins/evidence/close/verification.md@23ec322eac31d157b68d74d7f9568f0d6a5df0861784ba6d656e742d5a6eb1e0 | .planning/milestones/generated-scope-pins/evidence/close/verification.md@23ec322eac31d157b68d74d7f9568f0d6a5df0861784ba6d656e742d5a6eb1e0 | none |
