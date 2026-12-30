# Findings ledger: plan-r2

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
| F1 | No named acceptance path for new outcomes | yes | blocking | fixed | 009fca7df3d3dc0eff39c9e8047ff710e669c954 | The close selection had no explicit linkage to either new case. | claude | add | auto-close | §4 and §9 | Bind the phase 3 verification before approval | none |
| F2 | Job and release constraints missing | yes | blocking | fixed | 009fca7df3d3dc0eff39c9e8047ff710e669c954 | The five-minute PR job and isolated release inputs do not include the new exercise. | claude | add | standing-check | §4 and §9 | Bind the phase 3 verification before approval | none |
| F3 | Standing result undefined | yes | blocking | fixed | 009fca7df3d3dc0eff39c9e8047ff710e669c954 | The draft requires a live effect but does not specify the local entry points that must run. | claude | add | standing-check | §4 and §9 | Bind the phase 3 verification before approval | none |
| F4 | Prompt observation boundary | yes | blocking | fixed | 009fca7df3d3dc0eff39c9e8047ff710e669c954 | The installed permission interface makes decisions while model behavior is described in prose. | claude | add | auto-close | §4 and §9 | Bind the phase 3 verification before approval | none |
| F5 | Missing upstream intake work | yes | blocking | fixed | 009fca7df3d3dc0eff39c9e8047ff710e669c954 | The clone begins before PR 333. Its version is still 0.3.20. | claude | add | auto-close | §4 and §9 | Bind the phase 3 verification before approval | none |
| F6 | Missing authorization provenance | yes | blocking | fixed | 009fca7df3d3dc0eff39c9e8047ff710e669c954 | The retained intake note predates the two owner additions and selected second round. | claude | add | standing-check | §4 and §9 | Bind the phase 3 verification before approval | none |
| F7 | Plan review limit and scenario review conflated | yes | blocking | fixed | 009fca7df3d3dc0eff39c9e8047ff710e669c954 | The review requirement fails to distinguish scenario revisions from plan corrections. | claude | add | auto-close | §4 and §9 | Bind the phase 3 verification before approval | none |
| F8 | Evidence replay and full proof | yes | hardening | fixed | 009fca7df3d3dc0eff39c9e8047ff710e669c954 | The obligation summaries omit specific observations in the original clauses. | claude | add | evidence-replay | §4 and §9 | Bind the phase 3 verification before approval | none |
| F9 | Outdated review count and phase references | yes | hardening | fixed | 009fca7df3d3dc0eff39c9e8047ff710e669c954 | Sections 1, 4 and 8 still describe the earlier selection. | claude | add | continuity | §4 and §9 | Bind the phase 3 verification before approval | none |
