# Dependency update routing · 2026-12-11

The execution baseline is `fa7dc5308443bc88264c4c340465f0d3b8dc01c7`. The [plan](dependency-update-routing-plan.md) and [first spec](phase-1-spec.md) were copied from the planning worktree at the digests in [the second brief](reviews/plan-r2/BRIEF.md). No existing phase records, question register, amendments or branch hand-off accompanied them. The planning worktree also holds the separate context plan. Its C3 needs the R3 decision, including the choice of native steering. It supplies no prerequisite here.

| Phase | Requires | Spec and criteria | Evidence still needed |
|---|---|---|---|
| R1 | Reviewed plan and plan gate | Draft. Replay notice delivery, stale use, stale edits and missing observations | Admission, spec ruling, measured implementation, focused gates, independent diff review, refactoring review and record |
| R2 | R1 record | No spec yet. Pilot recipient selection, ordering, recovery and cross-harness resumption | R1 verdicts, then all phase gates |
| R3 | R2 record and authorized budget | No spec yet. Score all 18 assigned slots and preserve the baseline decision | Measured trial, cost and time comparisons, failure accounting and all phase gates |
| R4 | R3 record | No spec yet. Integrate or retire the pilot and exercise the chosen workflow in fresh projects | Both harness observations, compatibility and all phase gates |

## Verification sweep

- The proposed scorer takes events and bytes but cannot identify a missing worker without an independent assignment. For example, drop every event from a second assigned consumer. The remaining trace is byte-identical to a complete one-consumer run. Supply a separate assignment and expected observation inventory, held outside worker output. Score by contract and consumer, with explicit references for each use and edit. A verified old input followed by publication and an edit on that input is the critical case. A later repair must not erase the first stale edit.
- Pin the old and new JSON fields, expected diagnostics, digest checks, duplicate semantics and path boundary in the spec. Keep evidence of missing sends distinct from a worker's own verified read through the canonical artifact. Confirm one missing observation at a time and include a fully absent assignment in the tests.
- The [source issue](https://github.com/vasiloglou/dev-tools/issues/112) requires the native Codex arm. In R3, pair that arm and the routed arm by fixture and repeat. The single implementer supplies context only. Keep the roles, prompts, artifacts and publication checkpoint fixed. Log the actual client and available steering and wake behavior before running. Record the first cause of rework and the first verified use separately. A synthetic trace cannot establish a live outcome.
- At R3 entry freeze positive denominator rules, treatment order, clock source, failure policy and review packet boundaries. No replacement runs. A missing measurement prevents adoption. A valid negative result can support retirement. Leave a prospective direct peer trial outside this milestone.
- R4 must exercise the selected outcome even on the retirement path. It owes compatibility for default workflows and review packets. No shared skill change is due from R1.

## Local preparation

The released commit-checks inspector with `--phase-readiness --root . --target origin/main` exited 0 on this baseline. The managed hook is active and the index is installed. Reachability is enabled for devtools and skills. There is no Python safety configuration at this revision. Check again at phase entry.

The component index found 30/30 assigned modules and no external catalog. See [the reuse decision](../../../../.devtools/components/decisions/61150bc1d42f46589cc60186eabf03fb.json) for six recorded searches at this baseline. The caller/callee direction is defined in `skills/components/scripts/components_index.py` and checked in `tests/test_tools.py`. Raw file hashing is checked by `review_packet` and `tests/test_review_tool.py`. Neither tracks a worker's input at edit time. A repository search for `score_trace|stale.edit|dependency.routing|recipient.delivery` under devtools, skills and tests found no existing scorer. Recheck if the baseline, fixture scope or target module changes.

## Review convergence and boundary checks

The plan allows three completed rounds, subject to the released convergence rules. Count failed attempts separately.

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdict |
|---|---|---|---|---|---|---|
| plan-r1 | Claude Code | No response | — | — | — | Weekly limit, exit 1 |
| plan-r2 | GLM | 2 | 0/2 | 2/2 | Blocking | CHANGES_REQUESTED |

No prior repair introduced the disputed §9 units or D1. This is the first completed round, so there is no same-seat trend. See [the ledger](reviews/plan-r2/FINDINGS.md). The amended plan and spec need a fresh review.

The §9 arithmetic now separates three dependent and three independent pairs from six single-implementer runs. For dependent counts native [2,1,0] and routed [1,0,0], two pairs improve. Changing the second routed count to 1 leaves one win and blocks adoption. For independent totals of [100,100,100] and [100,110,130], median overhead is 10%. Changing 110 to 111 gives 11% and blocks adoption. Check time and tokens separately. A relay share of exactly 25% does not trigger the peer proposal. Two shares above that mark do. These are arithmetic controls, not trial results.

The baseline generated-plugin check and strict index check both exited 0 on 2026-12-11. The first staged check exited 2 because GND was missing from PATH. Rerunning the commit hook inside the pinned Python 3.11 uv environment exited 0. Keep that environment for subsequent gates.
