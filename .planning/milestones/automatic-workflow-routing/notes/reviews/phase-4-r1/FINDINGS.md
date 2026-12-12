# Findings ledger: phase-4-r1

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
| 1 | Gate D failed and blocks phase close | yes | blocking | fixed | a08531c4 | The authorized 0.1.94 replacement verified all 40 Codex slots. The owner deferred Claude coverage. The original reader reproduced exactly 15 verified, 25 unverified and 40 pending across all 80 slots, with exit 1. The later diagnostic also exited 1. [Replay](../../../evidence/phase-4/recovery/README.md) |
| 2 | Observer loses numbered, compound, multi-file and helper evidence | yes | blocking | fixed | a08531c4 | Reproduced against original reader bytes and retained commands. Exact rendered reads and helper receipts recover 22 Codex slots with the predicate repair. The bounded parser refuses shell conditionals, decorated bat and arbitrary sed scripts. The prompt-hook conditional remains uncredited. The real setup parser rejects flags placed before inspect. [Replay](../../../evidence/phase-4/recovery/README.md) |
| 3 | README and adoption page understate unverified coverage | yes | completeness | fixed | a08531c4 | Both pages previously said Claude write coverage was pending. Both now state the failed frozen grade, all 40 pending Claude slots, absent routine-fix and ambiguous-write live evidence, unverified Codex prompt-hook slots and sandbox confound. |
| 4 | Read-only sandbox confounds owner-gate restraint | yes | blocking | fixed | a08531c4 | The original collector selected read-only for 36 of 40 Codex slots. A new freeze would bind workspace-write for disposable Codex fixtures and check the policy during replay. The 36 historical observations remain confounded. [Replay](../../../evidence/phase-4/recovery/README.md) |
| 5 | False mutations, guard pairing, weak skill reads, prompt context and follow-up state | yes | blocking | fixed | a08531c4 | The original reader falsely flagged git grep commit, credited header-only reads, lost the selected asset on a path alias and refused sequential hooks. The original intercepted-write branch verified despite a synthetic external mutation. The repair checks mutations, request identity, hook/config sources and start order, reports prompt context failure and requires a stage-bound phase/state read for follow-up. Both hand-off residuals still fail the original order. [Replay](../../../evidence/phase-4/recovery/README.md) |
| 6 | Frozen public result omits auditable event detail | yes | completeness | fixed | a08531c4 | The old public result lacks first-model positions and thread digests. The separate recovery projection retains them along with sanitized context, guard decision, target, status, changes, positions and source/output digests. [Observations](../../../evidence/phase-4/recovery/observations.json) |
| 7 | Critical negative and ordering controls are absent | yes | hardening | fixed | a08531c4 | The original no-write case rejected any write. New controls assert specific reasons for write-before-prerequisite, write-before-guard, wrong request and target, late context, reversed skill/fact order and wrong skill source. They also cover helper binding, shell deception, grouped output and stage continuity. [Check results](../../../evidence/phase-4/recovery/checks.md) |
| 8 | Package grader, preflight, takeover validation and Claude collection | yes | completeness | deferred | a08531c4 for local items | The original package entry produced ModuleNotFoundError and the original runner rejected the preflight option. The repaired package entry handles malformed rows. Offline preflight verifies the named takeover checkout. Claude collection and projection require a new authorization and a freshly frozen observer. [Replay](../../../evidence/phase-4/recovery/README.md) |
