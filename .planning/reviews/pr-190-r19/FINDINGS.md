# Findings ledger: pr-190-r19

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
| F1 | A held milestone appears eligible once capacity frees up | yes | blocking | fixed | 77534fe2 | On beast-3 the dvtm journey first sampled zero free slots and showed a capacity wait. Waiting for rule-backends to release its slot before the same status call gave free=1 and PyRel phases=eligible,wait with next=check-authority while the failed attempt still held its slot. The fixture reports only Soufflé as active and omits PyRel’s scope. The observer contract lacks an explicit held state. This is a blocker for accurate status, with no unauthorized launch demonstrated. Regression coverage in `test_pr190_round19_status` and `test_resume_journey`. |
| F2 | Preview and journey fixtures read a historical manifest | yes | hardening | open | Both early previews and the dvtm resume journey exited 0 with the source example replaced by an empty object in a disposable clone. RAW reads the planning corpus. Other packaging checks are outside this claim. Same as round 16 F2. |
| F3 | Empty-book grant mismatch tests accept a successful wait | yes | hardening | open | Changed-limit and changed-selection returned 1 and held saved run authority. Substituting 0 and wait immediately after invoke in an isolated test still satisfied the assertions. Test gap only. Same as round 16 F4. |
| F4 | Starting base prose suggests a bare string | yes | completeness | open | On beast-3 decode accepted the printed object and rejected a bare refs/heads/main with invalid-manifest. Clarify preview.md lines 28–29. Same as round 16 F3. |
