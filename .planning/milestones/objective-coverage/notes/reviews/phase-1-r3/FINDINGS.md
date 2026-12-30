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
| F1 | Older roadmap fixtures and hidden plan diagnostics | yes | blocking | open | — | The focused selection in the review exited 1 on beast-3 at a86951ac. 14 failed, 1 passed, 987 deselected in 50.47s. The current objective check precedes dedup and shares its exception handler. Include the wave index and GSD tests in the next path amendment. |
| F2 | Earlier owner confirmation can survive changed gap plans | yes | hardening | open | — | Source inspection shows a phase and objective digest in the note but no plan digest or gap revision. A prior valid binding disables migration review. The driver must currently record delegation. Exercise a changed manual plan after gaps. |
| F3 | A refused declaration can anchor later plan rulings | yes | hardening | open | — | The current plan uses objective_source while the anchor uses objective_declaration. The older ruling can therefore fix the digest before successful coverage validation. Test correction after an unmapped clause. |
| F4 | GND requirement is implicit for Legacy approvals | yes | hardening | open | — | check_objectives calls judge_phase_facts on the Legacy path too. Document the prerequisite and installation guidance at entry. |
| F5 | Verify grammar rejects common punctuation and lists | yes | hardening | open | — | The documented parser accepts explicit command sequences. The examples in the review do not match its connectors. Add a diagnostic or define and test additional forms. |

F1 was reproduced with the review's focused command. F2 through F5 were checked by source inspection only. The review confirmed the seven preceding repairs and requested changes. The owner authorized one additional independent review and continuation if unblocked. Phase 1 remains open.
