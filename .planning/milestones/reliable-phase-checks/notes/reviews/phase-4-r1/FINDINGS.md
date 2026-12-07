# Findings ledger: phase-4-r1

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
| F1 | Existing unassigned modules may write the reserved attribute without a fact | yes | hardening | fixed | e90e793ace9c69d7b894560540c68de3d4080ed5 | The GND corpus now exercises the designated, second and unassigned writers. The rule rejects both writers outside the owner component. |
| F2 | Ordinary prose can outrank the relevant prior definition or create an unrelated lead | yes | blocking | fixed | e90e793ace9c69d7b894560540c68de3d4080ed5 | The staged and range fixture includes the long-document competing definition and unrelated negative control. Boilerplate terms are excluded before the three-term threshold and name matches break the ranking first. |
| S1 | Capability lookup duplicated the identifier-splitting and regular Git blob parsing logic | yes | completeness | fixed | e90e793ace9c69d7b894560540c68de3d4080ed5 | Both callers share existing search normalization and the NUL-delimited tree reader. |
