# Findings ledger: pr-190-r6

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
| F1 | A directory replaced by a file can invalidate the reservation book | yes | blocking | fixed | 81cde852 | In a disposable Git fixture on beast-3, work_paths returned src/foo and src/foo/bar. Database.entry for the deleted descendant gave mode 100644 with a null object. Publishing those entries using the receipt writer representation caused the next locked read to raise Held with invalid reservations. This tested the write set and book boundary, not a complete paid turn. Regression coverage in `test_pr190_fresh_replaced_directory_writer`. |
| F2 | Repeated same-unit reviews or repairs could skip charges | no | blocking | rejected | | Replayed usage_controller._Progress.phase with review requesting repair for ordinary and recovery entry. Both traces had exactly one diff and one repair, followed by affected-gates, record, commit and complete. There is no second such call in this attempt. The proposed sequence is unsupported, as in round 5 F3. |
| F3 | Settled interruptions around creation of a new topic keep the slot occupied | yes | blocking | fixed | 81cde852 | Interrupted before setup and separately just after setup created the checkout. Marked each operation stopped and settled. Two resume calls per case returned 1 and held uncertain worker effects with one slot retained. No new launch was permitted in the probe. Regression coverage in `test_pr190_fresh_stopped_without_effects`. |
| F4 | Changed producer or gate strands an uncommitted settled attempt | yes | blocking | fixed | 81cde852 | Interrupted before launch on a clean existing topic. Installed a verified contract successor or withdrew the spec ruling in separate fixtures. Both consecutive resumes returned 1 and retained capacity in both cases. Fresh work still needs current authority. Regression coverage in `test_pr190_fresh_stopped_without_effects`. |
| F5 | Recovery can overwrite a concurrent disposition without a generation change | yes | blocking | fixed | 81cde852 | Injected the yielding state written by finish after snapshot and before recover_owner, keeping the same attempt and generation. coordinate returned 1 and rewrote yielding to held. This was a controlled interleaving, not a timing stress test. Regression coverage in `test_pr190_fresh_live_finish_race`. |
| F6 | A preinstalled matching artifact clears admission checks but fails input preparation | yes | blocking | fixed | 81cde852 | Committed the exact verified decision at its declared phase-3 destination. candidate returned a ticket. write_inputs raised Wait with inputs. Reproduced at these two boundaries without launching a paid worker. Regression coverage in `test_pr190_fresh_preinstalled_artifact`. |
