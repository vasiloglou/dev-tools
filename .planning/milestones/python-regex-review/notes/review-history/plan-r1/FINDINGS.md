# Findings ledger for plan-r1

The owner selected agy after the Claude Code launch returned a usage limit without a review. Gemini 4 Neon High reviewed the [committed plan](../../python-regex-review-plan.md) at `4d48e3f54b8282ae3448ee362ee47f3f402405fd`, SHA-256 `f2f0795b40dc85618a6256ca4075c54688ffb25e654617c5e5351f90eef4c318`. The [verbatim answer](review.md) requested changes. The reviewer received only the plan. The driver compared the findings with the cited plan lines and existing source. These are findings about the proposed contract. There is no implementation to test yet.

The reviewer numbered the items 1 through 5. Those identifiers are preserved here. The released helper requires identifiers such as F1 and recognizes none of the five. The run exited 0, but review status exited 1. This round cannot establish native plan approval.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Driver and reviewer allegedly conflict | no | completeness | rejected | — | Released review_tool.py plan_grant reads the draft driver and selects Claude for a Codex draft. Lines 12 and 99 agree. The later owner instruction replaced the reviewer with agy. Cite that change when updating §8. | agy | reject | — | — | — | none |
| 2 | Staged selection without a trusted local binding | yes | blocking | open | — | Compare lines 44–52 with check.py lines 765–774. A fresh protected clone and a branch carrying only proposed policy can both show policy in HEAD and the index with no local target. The staged invocation supplies no BASE. Require a trusted selection rule and explicit outcomes for missing enrollment before claiming either state. | agy | add | O2 | — | Resolve the possible silent skip before the plan gate. | none |
| 3 | Policy comparison and drift outcome | yes | hardening | open | — | Lines 46 and 113–115 omit the unreconciled target case. A target-only decision after branching differs from a candidate-only decision. Specify merge-base versus target drift and test recovery separately from candidate edits. python_contracts.py lines 396–405 illustrate exit 2 on target drift. | agy | add | O2 | — | Distinguish the two policy edits at the public gate. | none |
| 4 | Unclear source of the stale-checker failure | yes | hardening | open | — | Lines 52, 89 and 119 describe different commands. install.py lines 185–199 can reject an outdated hook with exit 1. A legacy hook cannot be required to diagnose itself. Specify which trusted command reports an unavailable evaluator with exit 2 and test both paths independently. | agy | add | O3 | — | Keep observed hook status separate from checker evaluation. | none |
| 5 | Missing outcomes and assignment of negative controls | yes | hardening | open | — | §§2 and 6 require controls beyond the seven §9 rows. See the phase mapping below. Existing check.py lines 822–835 aggregate failures by maximum status. The proposed integration has no explicit combined-failure case. | agy | add | O2 | — | Bind each control to a phase and expected result. | none |

## Proposed disposition of item 5

- Phase 1, O1 and O2. Exercise policy removal with checker replacement, check ordering and competing exits, inventory-only edits and reversions, reverted calls, pending activation, changes across symbols or paths, alternate indexes and unstaged reversals, merges, nested projects, source deletion versus failed reads, and required inventory deletion. Line 46 already covers any inventory edit in history. Add a regression for a reverted edit alongside a retained new call.
- Phase 2, O3 and O4. Contrast a working checkout with a current release but missing local enforcement. Exercise unverified manual dispatch both with and without selection. Preserve the exact unselected baseline.

## Review measurements

Five reports from agy, one blocking, three hardening and one completeness. Four remain open. No prior repairs and no earlier completed round for a trend. The planning reader found the initial and reviewed plan and both phase sections identical to the [draft measurements](../../../README.md#draft-measurements), with six obligations, no transfers and no growth warnings. No spec or ruling exists.

## Additional validation issue

The 0.2.45 review helper's plan_obligations reader found zero eligible IDs in this draft, even though the planning reader counted six. It recognizes a milestone ID at the start of a line or first table cell. The draft places IDs in the second column and in JSON declarations. This explains the status errors on O2 and O3. The ledger cites the actual obligations. A future draft should put each ID in its own first cell. The original draft, answer and run metadata remain unchanged.
