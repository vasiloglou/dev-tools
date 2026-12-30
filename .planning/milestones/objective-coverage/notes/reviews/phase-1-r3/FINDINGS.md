# Findings ledger: phase-1-r3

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
| F1 | Older roadmap fixtures and hidden plan diagnostics | yes | blocking | fixed | 27d91fedf4330f2dbc75be823ecf26668b08f358 | The original selection reproduced 14 failures. The current fixtures retain separate contract and objective errors, bind the real plans, and use verified catalog and migration evidence. The 15-case rerun and 35 related cases exited 0 on beast-3. |
| F2 | Earlier owner confirmation can survive changed gap plans | yes | hardening | fixed | 27d91fedf4330f2dbc75be823ecf26668b08f358 | Manual reapproval requires the digest of every plan file. Both plugins reject an old confirmation, stale plan bytes, uncommitted notes and a manual claim after delegation. Eight related gap and successor cases exited 0. |
| F3 | A refused declaration can anchor later plan rulings | yes | hardening | fixed | 27d91fedf4330f2dbc75be823ecf26668b08f358 | An unmapped clause and a missing minimum observation both permit a corrected reviewed ruling. A later edit to a valid declaration is refused. Both plugin families exercise these cases. |
| F4 | GND requirement is implicit for Legacy approvals | yes | hardening | fixed | 27d91fedf4330f2dbc75be823ecf26668b08f358 | The three skills and two pages describe the pinned requirement in Legacy too. Missing GND now names the command and exact installation revision. Both installed setup refusals exercise it. |
| F5 | Verify grammar rejects common punctuation and lists | yes | hardening | fixed | 27d91fedf4330f2dbc75be823ecf26668b08f358 | Verify accepts a final period after the quoted command, and-joined quoted commands and bullet lists. The two installed readers preserve relative paths and reject quoted output as a command. |
| F6 | Possible recurrence of phase-1-r2 F6 | no | hardening | rejected | — | The installed declaration reader includes the reference in section 2 under Checked and found true. The reviewer explicitly confirms the register repair and reports no recurrence. |
| F7 | Possible recurrence of phase-1-r2 F7 | no | completeness | rejected | — | Section 2 confirms that the ruling records the counts. The installed reader includes this reference too. There is no new estimate defect in that statement. |

F1 was reproduced with the review's focused command. F2 through F5 were checked by source inspection only. The review confirmed the seven preceding repairs and requested changes. The owner authorized one additional independent review and continuation if unblocked. Phase 1 remains open.

The owner subsequently requested all five repairs and one further independent Claude Code review. Continue under auto=true only if unblocked.
