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
| F1 | The proof exemption only helps edits that leave generated pages unchanged | yes, in a disposable project: one line added above a function changes `modules/_root.md` | blocking | fixed | this change | Owner ruled D3 again: admit the pages. The landing test now moves a definition in both tracks. A track's own check had the same fault and is repaired too. |
| F2 | The refusal gives the wrong recovery for most causes | yes, in the saved run log: `unsupported_source, refresh its proof` | hardening | fixed | this change | The message now quotes the index's own cause and recovery. Asserted in `test_wave_audit_refuses_any_other_combined_change`. |
| F3 | Three decisions change and the spec says "No new rule" | read, not run | completeness | rejected | | The owner approved spec section 4, which says the existing `workflow-check` stays the only judge. The change routes a verdict and adds none. |
| F4 | No automated evidence that earlier waves replay | yes: only a hand run existed | hardening | fixed | this change | `test_the_combined_proof_replaces_the_one_a_track_declared` pins the recomputed packet values. |
| F5 | A second reader for the index reply | yes | hardening | fixed | this change | Fixed with F2: the reply is parsed as JSON. |
