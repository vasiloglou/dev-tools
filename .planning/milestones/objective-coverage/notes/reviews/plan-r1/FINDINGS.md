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
| F1 | Missing proof comparison | yes | blocking | open | — | §2 has no minimum observations. milestone_state.py coverage checks names and commands only. | claude | add | coverage | §2 | Specify the comparison before delegation | none |
| F2 | Legacy selection ambiguous | yes | blocking | open | — | §6 names no marker. approval_at replays exact receipt keys and start already distinguishes v2. | claude | add | coverage | §2 | Prevent omission selecting legacy | none |
| F3 | Roadmap path ambiguous | yes | blocking | open | — | §3 says check. phase_tool.py roadmap approval and complete bypass Milestone.coverage. | claude | add | continuity | §3 | Bind both modes explicitly | none |
| F4 | Intake has no assigned test | yes | blocking | open | — | The brief includes only the plan. The original wording is absent and §4 starts after enumeration. | claude | add | coverage | §4 | Preserve outcomes omitted before spec | none |
| F5 | No original anchor or scope ruling contract | yes | blocking | open | — | close_check reads the current plan. binding accepts delegated amendments. §3 names no decision row. | claude | add | continuity | §2 | Preserve first scope across amendments | none |
| F6 | Method cannot be replayed as unary rule | yes | blocking | open | — | check.py uses module lookup and one argument. coverage is an instance method. phase_tool.py supplies judge_phase_facts for shipped decisions. | claude | add | coverage | §0 | Choose the working model route | none |
| F7 | Installed behavior absent from close selection | yes | hardening | open | — | §9 selects a build comparison and three proposed tests without requiring installed entry points in each. | claude | add | continuity | §9 | Lock parity to the focused selectors | none |
