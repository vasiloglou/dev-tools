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
| F1 | Completion evidence is read after the proposed restoration point | yes | blocking | fixed | 7dedc51c23f92d9b0acd9adad2710433339c2376 | On beast-3 completion exited 0, then 1 after auto and 1 after re-arm. Native, governed and worker callers read the old activation. §9 requires repeated completion before restoration, attestations consumed first and live refusal afterward. | claude | add | restoration | §§4,9 | Protect the required evidence ordering. | none |
| F2 | The first selector also owns unrelated checks | yes | blocking | fixed | 7dedc51c23f92d9b0acd9adad2710433339c2376 | Three requirements covered eight obligations. verify_core checks the named command only. The routing example stands alone. Eight distinct close selectors match all eight obligation IDs, with branch owning concurrency. | claude | simplify | routing | §§4,9 | Isolate the first result and require the other proofs. | none |
| F3 | Root selection lacks a decision owner | yes | blocking | fixed | 7dedc51c23f92d9b0acd9adad2710433339c2376 | The seven IDs omit planning_dir policy. phase_tool.py reads different settings by installation. planning_root is the eighth decision. The planning gate covers both settings layouts and conflicts. | claude | add | planning | §0 | The first ruling binds the decision list. | none |
| F4 | Bound gate strings differ from the project form | yes | hardening | fixed | 7dedc51c23f92d9b0acd9adad2710433339c2376 | Compared AGENTS.md with dvt-mvp. milestone_state.verify_core requires identical strings. All eight use the project uv command. Routing is identical across MVP, prerequisites and close. | claude | simplify | routing | §§0,9 | Remove interpreter ambiguity before binding. | none |
| F5 | Missing upgrade cases for existing null bindings | yes | hardening | fixed | 7dedc51c23f92d9b0acd9adad2710433339c2376 | Head automatic arm writes role unknown and null milestone. PR F2 reproduced failed replay with the older pair. Checked the 3 × 2 × 2 matrix and isolated unmigrated rollback refusal in §§4 and 9. | claude | add | compatibility | §§4,9 | Freeze the supported transition cases. | none |
| F6 | Removing manual state can lose reviewer capture | yes | hardening | fixed | 7dedc51c23f92d9b0acd9adad2710433339c2376 | With no worktree binding, synthetic Claude and Codex reviews ran with setup_unavailable on beast-3. The compatibility gate now asserts visible setup_unavailable on optional fallback and refusal on required capture. | claude | add | compatibility | §§4,9 | Cover review capture as soon as storage changes. | none |
| F7 | Other workflows fall through to branch attribution | yes | blocking | fixed | 7dedc51c23f92d9b0acd9adad2710433339c2376 | start-milestone, review-pr and process-roadmap-phase each got reader/phase-1 on topic. §2 and planning require project-only results for the three negative controls and separate dispatch from attribution. | claude | add | routing | §§2,4 | Fix the command boundary before freezing the scope. | none |
| F8 | The short phase coverage field merges same-number phases | yes | hardening | fixed | 7dedc51c23f92d9b0acd9adad2710433339c2376 | usage_accounting.py groups coverage by phase label. The hook replay produced distinct reader and other phase-2 rollups. The branch gate now asserts distinct rollups.phases rows for identical phase numbers. | claude | add | branch | §9 | Use the right report field as the oracle. | none |

## Supplemental wording finding

The released 0.3.9 reader extracted F1 through F8. It reported an unexpected ID for the heading `F9 (style).` because the parenthesis follows a space. The answer is preserved verbatim. Retain the ninth classification and repair separately here and include it in the ruling.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F9 | Ambiguous example and scope wording | yes | completeness | fixed | 7dedc51c23f92d9b0acd9adad2710433339c2376 | The draft omits the second branch name, treatment of unreadable identities and a ruling on planning credit. §§2, 4 and 10 now specify the two branch names, unknown identity fallback, pre-spec ruling and live limit. | claude | simplify | planning | §§2,4,10 | Make the negative control and the delegated decision unambiguous before review evidence is bound. | none |
