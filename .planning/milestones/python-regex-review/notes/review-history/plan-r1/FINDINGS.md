# Findings ledger for plan-r1

The owner selected agy after the Claude Code launch returned a usage limit without a review. Gemini 4 Neon High reviewed the [committed plan](../../python-regex-review-plan.md) at `4d48e3f54b8282ae3448ee362ee47f3f402405fd`, SHA-256 `f2f0795b40dc85618a6256ca4075c54688ffb25e654617c5e5351f90eef4c318`. The [verbatim answer](review.md) requested changes. The reviewer received only the plan. The driver compared the findings with the cited plan lines and existing source. These are findings about the proposed contract. There is no implementation to test yet.

The reviewer numbered the items 1 through 5. Those identifiers are preserved here. The released helper requires identifiers such as F1 and recognizes none of the five. The run exited 0, but review status exited 1. This round cannot establish native plan approval.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Driver and reviewer allegedly conflict | no | completeness | rejected | — | Released review_tool.py plan_grant reads the draft driver and selects Claude for a Codex draft. Lines 12 and 99 agree. The later owner instruction replaced the reviewer with agy. Cite that change when updating §8. | agy | reject | — | — | — | none |
| 2 | Staged selection without a trusted local binding | yes | blocking | fixed | a8aedd0a | §2 tests unbound and broken targets with each policy view. §9 requires preflight refusal even with no local signs. | agy | add | O2 | — | Resolve the possible silent skip before the plan gate. | none |
| 3 | Policy comparison and drift outcome | yes | hardening | fixed | a8aedd0a | §2 compares merge base and trusted target. §9 tests exit 2 on drift, 0 after reconciliation and 1 for a candidate-only approval with an uncovered call. | agy | add | O2 | — | Distinguish the two policy edits at the public gate. | none |
| 4 | Unclear source of the stale-checker failure | yes | hardening | fixed | a8aedd0a | §§2 and 9 separate checker errors (2), unusable dispatch (readiness 1) and failed inspection (readiness 2). | agy | add | O3 | — | Keep observed hook status separate from checker evaluation. | none |
| 5 | Missing outcomes and assignment of negative controls | yes | hardening | fixed | a8aedd0a | §9 assigns both phase matrices, including policy removal with checker substitution, reversions, ordering, mixed exits and manual dispatch. See the controls below. | agy | add | O2 | — | Bind each control to a phase and expected result. | none |

## Controls assigned for item 5

- Phase 1, O1 and O2. Exercise policy removal with checker replacement, check ordering and competing exits, inventory-only edits and reversions, reverted calls, pending activation, changes across symbols or paths, alternate indexes and unstaged reversals, merges, nested projects, source deletion versus failed reads, and required inventory deletion. Line 46 already covers any inventory edit in history. Add a regression for a reverted edit alongside a retained new call.
- Phase 2, O3 and O4. Contrast a working checkout with a current release but missing local enforcement. Exercise unverified manual dispatch both with and without selection. Preserve the exact unselected baseline.

## Review measurements

Five reports from agy, one blocking, three hardening and one completeness. Four were open at classification in 5e82c8d1. The plan repair in a8aedd0a addresses all four. Runtime controls remain for the phase gates. No prior repairs and no earlier completed round for a trend. The planning reader found the initial and reviewed plan and both phase sections identical to the [draft measurements](../../../README.md#draft-measurements), with six obligations, no transfers and no growth warnings. No spec or ruling exists.

## Additional validation issue

The 0.2.45 review helper's plan_obligations reader found zero eligible IDs in this draft, even though the planning reader counted six. It recognizes a milestone ID at the start of a line or first table cell. The draft places IDs in the second column and in JSON declarations. This explains the status errors on O2 and O3. The ledger cites the actual obligations. The revised plan puts each ID in its own first cell. Both readers now recognize all six. The original draft, answer and run metadata remain unchanged.
