# Findings ledger: plan-r1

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

Keep every Seat and Id. Classify before repair. Use add, simplify, cut, defer or reject.
For add cite an Obligation. Name the Target for defer. Explain Why now for immediate completeness.
Prior repair is none or the previous fixed row, e.g. plan-r1/claude/F1.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | scope-refresh does not require reader-equivalent validation, so it can launder a tampered ruling; `--root` on a matching row, the census source, output formatting, the approval line and multi-file atomicity are unspecified or untested. | yes | blocking | open |  | Reproduced from plan lines 48, 75, 90: §2 lists three refusals, phase 2 tests two, and nothing makes refresh check `ruling_sha256` or row/ruling agreement before it rewrites them. | agy | add | O4 |  | The refresh design is the phase-2 spec's input; a command that re-signs a tampered ruling must be ruled out before it is specified. | none |
| F2 | Recommending Q2 (b) moves the hand-authored `devtools/ci_local.sh` to a paths pin although §5/§6 restrict paths pins to folders whose bytes another committed check proves. | yes | blocking | open |  | Reproduced: no committed check proves `ci_local.sh`'s bytes; the recommendation contradicts §6's own control. | agy | simplify | O6 |  | The plan must not recommend weakening a refusal it says it keeps. | none |
| F3 | `dvt-mvp` omits the ruling-only `pin` refusal §6 claims, and key presence (e.g. `"pin": null`) is unspecified. | yes | hardening | open |  | Reproduced: §6 line 88 claims a ruling-only pin is in the dvt-mvp line; line 9 does not list it. | agy | add | O1 |  | The dvt-mvp line is the phase-1 acceptance contract. | none |
| F4 | Nothing verifies that a version bump leaves scope.json unchanged; dvt-close omits parity, the real-consumer check, an index-proof stability test and a six-key fresh-clone case. | yes | completeness | open |  | Reproduced: no dvt-close command or §9 step runs `release_plugins.py bump`, and §2's proof-stability observation has no test. The real-consumer check is manual by design; it becomes committed evidence instead of a command. | agy | add | O3 |  | dvt-close question 1 cannot be answered by the listed commands. | none |
| F5 | dvt-obligation lines contradict the text: O6 is declared unconditionally, O5 has no phase-2 producer, O1 does not list phase 2 as a consumer. | yes | completeness | open |  | (a) and (b) reproduced. (c) rejected: an obligation line names its producer and first consumer, which for O1 is phase 1. | agy | add | O5 |  | Obligation lines are read by the phase tool at every gate. | none |
| F6 | §6's two-PR fallback for Q4 is not reconciled with phase 1's scope, the approval count, installed plugins or the slow fresh-clone check. | yes | blocking | open |  | Reproduced and resolved by reading the code: `check.py` `snapshot` runs the reader from each judged commit's own checkout, so CI accepts a commit that carries the reader and six-key rows together. The real hazard is (c): milestone admission and search in dev-tools run the installed dvtm 0.2.103 reader, which refuses six-key rows until the release is installed. | agy | add | O3 |  | Phase 1's boundary depends on it; the spec cannot be written until it is settled. | none |
