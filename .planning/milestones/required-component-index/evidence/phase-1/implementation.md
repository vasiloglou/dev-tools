# Phase 1 · First search

The owner chose the fast lane for the remaining repairs. Commit `495de0b0` fixes all five reproduced [findings](../../notes/reviews/phase-1-r2/FINDINGS.md). Pending milestone requests recheck the catalog before admission. Invalid paths and incomplete replies stop the request and preserve the diagnostic.

## Verification on beast-3

[Commands](../../notes/phase-1-spec.md#verification-ledger) · [Project scope and search](project-scope-inventory.md) · [Shared reviewer](reviewer-symlink.md)

The first-search test [exited 1](o1-red.txt) before the warning and [exited 0](o1-green.txt) after repair. The final regression selection reproduced eight failures in 15 cases before repair. All 15 exited 0 on the final build, as did 14 first-search, installed and synced delivery cases.

The broader Python 3.11 selections ran before the final move of reply decoding into roadmap_hold. The focused reruns above and the delivery checks below used that final code. Selections overlap.

| Gate | Result |
|---|---|
| O1, V02, V03, V04 | Each exited 0 with 1, 96, 799 and 196 cases respectively. V03 used three pytest-xdist workers. |
| V05 | Six workers ran 590 cases. The run exited 1 with 588 successes. Both test_paired_catalog cases found mode 0600 in the test copy where Git recorded 0644. The two cases exited 0 together in a fresh checkout of `495de0b0`. All 394 plugin files there matched their Git modes. |
| V06 | The branch bump selected 0.2.52. Reconcile with 0.2.63 at main snapshot `020fde87` before release. |
| V07, V08, V09 | Each exited 0 at `495de0b0`. Parity checked 8 solo, 12 dual, 197 paths and 56 executable pairs with zero skipped. |
| V10, V11, V12, V13, V14, V13, V15 | Each exited 0. All 31 positives ranked first and all negatives returned no components. Zero fixes, warnings or rereads remained. |
| V16 | Exited 0 for staged tree `417f7de8`, identical in both checkouts. Phase replay exited 0 with 26 cumulative and eight local obligations covered. |
| V17 | Previously exited 1 at `72a1ec61` on stale replay evidence. Exited 0 through `495de0b0` across 27 commits. |

## Evidence lane

The earlier controller used 14 reservations. Four qualifications and nine implementation turns exited 0 on the completed-run check. One configuration mismatch was refused before entry. The remaining repairs used the fast lane.

The original phase stays active. Gemini reviewed `7404bc85` and requested changes. No independent approval covers the repairs. The [Codex walkthroughs](walkthroughs.md) ran on that earlier build. The milestone needed a description correction before “welcome visitor” found the greeting. Claude Code’s weekly limit prevented both live walkthroughs, so T6 remains incomplete.
