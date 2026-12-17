# Phase 2 diff review · Gemini · 2026-12-16

**Changes requested.** The [independent answer](review.md) covers eb16d4b4 against 9d718198. The [run](run.json) observed gemini-4-neon-high at requested high effort and exited 0. One reviewer is one reviewer. The driver reproduced three behaviors and rejected the proposed budget bypass. No fixes are included.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Repeated paid reviews and repairs bypass budgets within one unit | no | hardening | rejected | — | The controller calls each stage once. Repeated authorization checks for the same effect must share a debit. Revisit if the controller gains an inner review loop. |
| F2 | A producer advancing without changing a consumed output holds the consumer | yes | blocking | open | — | Non-final outputs are legal. Require fresh proof and ancestry checks before continuing on an unchanged input. Preserve holds for changed or ambiguous proofs. |
| F3 | A line beginning with an inline code span can hide a real phase heading | yes | hardening | open | — | Distinguish backticks within an opening fence info string from valid fences. Keep the existing genuine ambiguity control. |
| F4 | Text in output names and paths selects the wrong next action | yes | blocking | open | — | The approved story requires actionable waits. Derive the action from the reason type before rendering identifiers. |

## Reproduction on beast-3

The driver used Python 3.11 in a disposable clone at eb16d4b42d6020f93fe087f8f5237fc54481a2b8. These were targeted probes against the reviewed functions. No live workers or paid repairs ran.

- **F1.** Called usage_controller._Progress.phase with capture work and effects logged, review, refactoring and native attestation enabled and a diff requesting repair. The sequence was prepare, ready, implementation, gates, diff, repair, affected-gates, refactoring, attest, record, commit, complete. The unchanged controller at skills/coders/scripts/usage_controller.py lines 965–983 has no second diff or second repair. Calling debit twice in isolation does reuse the key. That does not demonstrate two paid actions in the supported walk.
- **F2.** In a new Git repository, producer p, consumer c and coordinator main initially shared a commit containing out. Used relevant_refs with an edge from p phase 1 to c phase 1. The original check_refs succeeded. Advanced only p with an empty phase 2 commit. The old revision remained an ancestor and both blob IDs matched. check_refs raised Held with “changed proof or topic”. This confirms an avoidable stop. Retention under a hold is intentional. No permanent slot leak was established. Phase 3 owns replacement handling, but this case has no replacement.
- **F3.** Passed the exact plan bytes from the review to fenced_order. It returned True. RunEvidence.set_plan clears the plan digest on that result. This case can block fallback order even though the apparent fence closes inline. No incorrect admission occurred.
- **F4.** Exercised coordinate with one pending phase and an admission stub raising each indicated Wait. The actual formatter returned refresh-checkout for both “need refresh-cache” and “path src/refresh.py”, and verify-inputs for “path src/need a.py”. Controls “need simple” and “path src/x.py” returned verify-inputs and wait-release respectively. All five exited 0. The defect affects the suggested action.

## Delivery and coverage

The released dvtm 0.2.45 helper prepared the phase brief. To fit the previously observed client limit, the driver supplied a zero-context Git patch over all 24 changed files under skills, devtools, tests, examples and docs. Expand each tab to four spaces to recover the original patch exactly. All 14 duplicate installed source and reference copies matched Git modes and object IDs at both endpoints. The packet omitted generated copies, rendered skill entries, plugin manifests, project records and metadata. Gemini did not read unchanged helpers or run tests. Its answer quotes the requested final six words of the approved answers.

The foreground run used a process-local print timeout of 22 minutes, as in phase-1-r4. The sandbox, disabled tools, identity, digest and terminal verdict checks stayed in place. No installation or settings changed. The answer is retained verbatim, SHA-256 7b7401037ff8722a59633059c2736418d3be8176f800fb54a67601328ef92d36.
