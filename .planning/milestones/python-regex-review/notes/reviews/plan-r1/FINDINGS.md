# Independent review of the repaired plan

Gemini 4 Neon High via agy requested changes on the [plan](../../python-regex-review-plan.md) at `0fd7b8aa`, SHA-256 `ff8f0761964363cf3b17bebaf6ffd4246dd0bc3afdca0b6809bc35294b41a1b4`. The [answer](review.md) is verbatim. The review covered plan text only. The driver checked the claims against Git, the existing installer and checker, and the proposed contract.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | Target-only inventory changes look like branch edits | yes | blocking | fixed | 1f0e6706 | §2 separates net changes, ordinary commits and merge attribution. §9 tests both clean parent orders, retained older inventory and pending merges against the fixture below. | agy | add | O2 | — | Ensure the inventory disclosure identifies the correct source. | none |
| F2 | Two distinct target refs can initially resolve to the same commit | yes | blocking | fixed | 1f0e6706 | §2 pins independent ref identity. §9 tests readiness 1 for a candidate ref at the same commit and staged 2 for self-binding, including after the ref moves. | agy | add | O2 | — | Bind the correct authority before activation. | none |
| F3 | Readiness can overlook local setup errors on an unselected target | yes | hardening | fixed | 1f0e6706 | §9 tests readiness 1 and staged 2 on both unbound proposals and broken bindings, then recovery. Preserve compatibility only for healthy unselected setups. | agy | add | O3 | — | Distinguish intact unselected installations from broken local setup. | none |
| F4 | No target supplied to readiness | no | completeness | rejected | — | The existing CLI requires the target. Running install.py --phase-readiness exited 2 with the requirement for --target REF before checkout inspection. See install.py lines 999–1000. The plan selects the explicit command. | agy | reject | — | — | — | none |
| F5 | Missing combined-exit controls for later command failures | yes | hardening | fixed | 1f0e6706 | §2 preserves normalization. §9 tests the 3 × 4 combination of regex results and later exits 1, 2, 5 and 127 with separate diagnostics. | agy | add | O2 | — | Identify what failed even when the aggregate is 2. | none |

## Reproduction and stop

A disposable Git repository started with inventory V0. The feature changed only source and the target changed inventory to V1. Comparing each merge against parent one, parent two and the target yielded changed-path counts of 1/0/0 for a clean merge into the feature, 0/1/0 for the synthetic reverse order and 0/1/1 for a merge keeping the feature tree. Separate comparisons confirmed matching object IDs for distinct refs at creation and differing policies after advancing just one. The existing run_check returned 0, 1, 2, 2 and 2 for subprocess exits 0, 1, 2, 5 and 127. These observations check premises. No proposed regex checker ran.

This is the second and final authorized agy answer. It is the first native round, so the native prior-repair fields are none. Across both answers, F1 concerns the repair to item 5, F2 and F3 concern item 2, and F5 concerns item 5 in the [earlier ledger](../../review-history/plan-r1/FINDINGS.md). Four of five relate to the repair. Two are blocking, two hardening and one completeness. Both the repair ratio and the owner’s budget stop further review.

The initial classifications are in 19053ead. The four plan repairs in 1f0e6706 await the owner’s decision on the change from the reviewed draft. There was no additional independent review.
