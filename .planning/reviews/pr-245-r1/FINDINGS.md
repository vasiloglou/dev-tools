# Findings ledger: pr-245-r1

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
| F1 | GitHub scope approval omits the PR inventory | yes | blocking | fixed | b2563f5e | At f0902fa6 a clean clone using the repository variable returned ambiguous_scope. The owner approved the original, restored and merged inventories. After appending all three digests, the same admission command with the GitHub list admitted the merged revision. The component checks also accepted the two earlier revisions. |
| F2 | Missing GND-first classification | no | completeness | rejected | | The driver declared Procedural in the fast-lane response before coding, as components/references/rules.md allows. The approval rule already binds the committed branch and plan set. The standalone reader now decodes both existing identities defined by phase_tool.plan_set_id. The two-plan 16.5 example must allow both formats. No new policy or Boolean binding was introduced. The repair commit repeats the classification. |
| F3 | The fixture hand-writes approval bytes | yes | completeness | fixed | 44209860 | The compact fixture differed from dedup_publish output. test_guard_plan_set_identity now uses update_frontmatter, dedup_publish and dedup_bytes from each installed plugin. Both prerequisite cases failed at 3215b1d2 for the reported reason. The 101-test guard file exited 0 on beast-3 after integration. |
| F4 | Guide leaves the digest check ambiguous | yes | completeness | fixed | 44209860 | The two-plan example allowed a bound manifest without CONTEXT.md. The guide now describes the recorded digest and makes clear that the guard does not reconstruct the selection. test_guard_plan_set_identity covers that case. |
| F5 | Unrelated JSON punctuation was escaped | yes | completeness | fixed | 44209860 | Restored the original UTF-8 apostrophe in the CI shell runner reason. Compared the line with the base and checked parsed JSON equality before regenerating the proof. The merged scope keeps that line and the new inventory from main. |
