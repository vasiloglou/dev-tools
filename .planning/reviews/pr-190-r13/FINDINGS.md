# Findings ledger: pr-190-r13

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
| F1 | Repeat turns bypass usage limits | no | blocking | rejected | | Replayed the installed controller’s _Progress.phase body on beast-3 with repair requested, both on ordinary and recovery entry. Each reached diff and repair once, then affected-gates and commit. The proposed second call is unreachable in that sequence. Same as round 6 F2. |
| F2 | A wait releases ownership before receipt acceptance | yes | blocking | fixed | 46030bfc | A PyRel phase-1 worker denied diff returned 0 with a dirty checkout. Denying complete returned 0 with an advanced topic and no receipt. Both left zero slots and owners. Partial work after a denied review is already anticipated by the fixtures. The unaccepted commit losing its writer reservation is the blocking case. No data loss observed. Regression coverage in `test_pr190_round13_unaccepted_effects`. |
| F3 | Stale writer pin survives verified replacement | yes | blocking | fixed | 46030bfc | Replayed test_pr190_successor_writer with a second checkout at the original revision after the contract successor changed its blob. Evidence included the old record in history and the successor as current. refresh accepted the stale checkout with the old pin unchanged. A later overwrite was not attempted. Regression coverage in `test_pr190_successor_writer`. |
| F4 | Resume reports ordinary wait for a changed manifest despite an outstanding slot | yes | blocking | fixed | 46030bfc | After resume_interrupted_reservation, committed a trailing newline to the manifest with the saved grant unchanged. Resume returned 0 and wait run authority with one slot active. No unauthorized launch occurred. The exit code obscures unresolved ownership. Regression coverage in `test_pr190_round13_manifest_change`. |
| F5 | Installed native phase completion stalls | yes | blocking | fixed | 46030bfc | The symptom reproduced in both providers. Reject the missing-file explanation. Both ship process-phase/scripts/milestone_state.py. All eight test_installed_native_completion cases failed. Exposing the captured subprocess error in a disposable dvtm copy showed that roadmap.py line 341 supplies a PLUGIN-only namespace. milestone_state.py line 795 calls its missing prerequisite_selection method. Check the other policy callbacks too. Regression coverage in `test_installed_native_completion`. |
| F6 | Fenced and real close lines abort unrelated work | yes | blocking | fixed | 46030bfc | Added Gemini’s two close lines to PyRel’s plan and selected DuckDB alongside it. fenced_order returned false, plan_order raised plan-order and the run exited 2 with no launches. This breaks isolation. Regression coverage in `test_pr190_round13_fenced_close`. |
| F7 | Resumed report can omit verified inputs | yes | hardening | open | | Observed pyrel-derivations completed verified=- after live attachment despite a ticket with contract input. A separate rule-backends launch with all decisions already available reported all four inputs through close. Later arrival during exchange was not established. |
