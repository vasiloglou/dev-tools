# Findings ledger: plan-r3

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
| F1 | Mixed delivery can read different workflow settings and planning roots | yes | blocking | open | — | The pinned phase tool uses distinct settings paths for plugin and sync, and the milestone plugin defaults renderer planning_dir to .planning. Compare effective transition and admission settings and resolved planning directory as well as project policy. Prove agreement and mismatched rejection in offline setup cases. |
| F2 | Phase 1 live replay has no explicitly scoped failure recovery | yes | hardening | open | — | A-live fails on missing or wrong observations and retains them. A0 covers an evidence gap, while the detailed rebatch rule is scoped only to Gate D. Apply an explicit recovery path to A-live. |
| F3 | The proposed grader command points at an adopter launcher | yes | hardening | open | — | The repository tracks devtools/dvt-python; the specified .devtools/bin path is absent. Use the supported interpreter or repo launcher from the correct implementation checkout. |
| F4 | Script-level path assumptions and renderer defaults need explicit ownership | yes | hardening | open | — | The spec calls for auditing paths, but the pinned Python tools contain .claude/skills defaults and sync raises on unset tokens. Allocate the resolver, legacy default and builder compatibility changes explicitly and re-estimate from that inventory. |
| F5 | The plan overstates the intake authority boundary | yes | hardening | open | — | The inspect command has no write operation. Skill grants alone do not remove general-purpose tool access, as the spec already says. Scope the plan claim to entry interfaces and observed behavior. |
| F6 | Phase 1 has no milestone live route or delegation case | yes | hardening | open | — | All six phase 1 live scenarios are framed as roadmap cases. Include milestone selection and a negative authorization case before delivering routing guidance for that workflow. |
| F7 | Final live matrix omits hook and several promised skill routes | yes | completeness | open | — | B and C have their own demonstrations, but D can currently exit without explicit installed hook evidence or several advertised routes. Reallocate the fixed case matrix or give the additional observations a named, budgeted gate. |
