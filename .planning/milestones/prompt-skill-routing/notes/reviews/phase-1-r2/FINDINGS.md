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
| F1 | Claude prompts still get receipts with the observer removed from settings; docs promise "no journal" | yes: test_r2_f1_missing_observer_leaves_turns_unsettled exits 0 at the reviewed bytes and shows unsettled, open; SKILL.md:50 and docs/adopt.html:887 say no journal | hardening | fixed | edced280 | Owner approved as proposed. Corrected SKILL.md and adopt.html to the observed behaviour (turns stay open or unsettled, doctor names the observer); the test pins it |
| F2 | opt_in(observe=True) sits outside the try in context and the guard denial; the alarm there changes the hook's answer | yes: test_r2_f2_slow_journal_binding_keeps_the_hook_answer[guard] exits 1 with "write guard could not verify its inputs", [prompt] prints nothing | blocking | fixed | edced280 | Owner approved as proposed. Moved both calls inside the existing try (agy) |
| F3 | declare's CLAUDE_CODE_SESSION_ID dependence is not a recorded premise and not documented | yes: spec dvt-premises lists skill-payload and isolated-path only; SKILL.md and adopt.html do not name the variable | completeness | fixed | d98ef395, edced280 | Owner approved as proposed. Added a session-env assumption to dvt-premises, name the variable in both documents, phase 3 observes it live |
| S1 | Decision 36a64799 still says "install route.py" | yes | completeness | rejected | -- | Owner approved as proposed: a committed decision record is not edited, and spec section 12 F1 records the change |
| S2 | phase-1-approval.json lists route.py in paths | yes | completeness | rejected | -- | Owner approved as proposed: approval paths are retained across amendments and the path is unused |
| S3 | verification.json holds the six requirement gates only | yes | completeness | rejected | -- | Owner approved as proposed: the native verifier reads exactly the approved requirement commands; the other runs go in the phase record |

Ledger updated 2026-12-20 at close (close-r1 F11); the dispositions are the owner's ruling of round 2, "Approve as proposed".
