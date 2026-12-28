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
| F1 | Completion evidence is read after the proposed restoration point | yes | blocking | open | — | On beast-3 completion exited 0, then 1 after auto and 1 after re-arm. Native, governed and worker callers read the old activation. | claude | add | restoration | §§4,9 | Protect the required evidence ordering. | none |
| F2 | The first selector also owns unrelated checks | yes | blocking | open | — | Three requirements covered eight obligations. verify_core checks the named command only. | claude | simplify | routing | §§4,9 | Isolate the first result and require the other proofs. | none |
| F3 | Root selection lacks a decision owner | yes | blocking | open | — | The seven IDs omit planning_dir policy. phase_tool.py reads different settings by installation. | claude | add | planning | §0 | The first ruling binds the decision list. | none |
| F4 | Bound gate strings differ from the project form | yes | hardening | open | — | Compared AGENTS.md with dvt-mvp. milestone_state.verify_core requires identical strings. | claude | simplify | routing | §§0,9 | Remove interpreter ambiguity before binding. | none |
| F5 | Missing upgrade cases for existing null bindings | yes | hardening | open | — | Head automatic arm writes role unknown and null milestone. PR F2 reproduced failed replay with the older pair. | claude | add | compatibility | §§4,9 | Freeze the supported transition cases. | none |
| F6 | Removing manual state can lose reviewer capture | yes | hardening | open | — | With no worktree binding, synthetic Claude and Codex reviews ran with setup_unavailable on beast-3. | claude | add | compatibility | §§4,9 | Cover review capture as soon as storage changes. | none |
| F7 | Other workflows fall through to branch attribution | yes | blocking | open | — | start-milestone, review-pr and process-roadmap-phase each got reader/phase-1 on topic. | claude | add | routing | §§2,4 | Fix the command boundary before freezing the scope. | none |
| F8 | The short phase coverage field merges same-number phases | yes | hardening | open | — | usage_accounting.py groups coverage by phase label. The hook replay produced distinct reader and other phase-2 rollups. | claude | add | branch | §9 | Use the right report field as the oracle. | none |

## Supplemental wording finding

The released 0.3.9 reader extracted F1 through F8. It reported an unexpected ID for the heading `F9 (style).` because the parenthesis follows a space. The answer is preserved verbatim. Retain the ninth classification and repair separately here and include it in the ruling.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F9 | Ambiguous example and scope wording | yes | completeness | open | — | The draft omits the second branch name, treatment of unreadable identities and a ruling on planning credit. | claude | simplify | planning | §§2,4,10 | Make the negative control and the delegated decision unambiguous before review evidence is bound. | none |
