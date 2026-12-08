# Close evidence for review-panel

The owner approved retaining seven reviewers, replacing three API routes with native CLI models, and using native read-only controls for the sealed synthetic campaign. The original 28-call campaign qualified 7/7 in both profiles, verified Light 7/7 and Full 6/7. Gemini Flash returned an invalid final verdict on Full. The owner granted a single same-packet retry. It returned READY at high with no reported tools. The ledger records 29/29 authorized starts; two separately evidenced Codex startup errors did not reach inference.

The three Phase 3 blocking findings were repaired: required synced policy stays required through overlays, every PR-bound brief revalidates the exact current PR metadata, and the local gateway closes admission before joining request handlers. Focused regression exited 0 with 66 tests. The reviewer approved the repair delta. Candidate close treats production coordinator deployment and project-data live dispatch as a residual and asserts no live production activation. The saved campaign evidence is sufficient only for the owner-amended synthetic milestone scope.

Independently review whether the close claim follows from this evidence and whether any unresolved issue blocks marking the amended milestone closed. Use only the attached text. Use no tools. End with exactly VERDICT: READY or VERDICT: REVISE.
---
milestone: review-panel
station: phase-3
skill: dvtm:process-phase
scope: phase-3
date: 2026-12-08
gates:
  - command: "DVT_REQUIRE_PANEL_BOUNDARY=1 DVT_PYTHON=python3.13 pytest tests/test_review_tool.py tests/test_tools.py -q -k '(panel or synthetic or replacement_route or api_packet or synced_required_policy) and not live_synthetic'"
    exit: 0
  - command: "python3.13 devtools/build_plugins.py --check"
    exit: 0
  - command: "python3.13 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
evidence:
  - path: .planning/milestones/review-panel/004-native-verification.md
    sha256: b405c778ba560becb526cb4417e43aadf565c55bc59082878dfaa163e6e4f10f
  - path: .planning/milestones/review-panel/005-native-verification-retry.md
    sha256: a2af2ecc383e5cec03314eec5d97826f795e621d5cd3b12f24f8ac67414ef379
  - path: .planning/milestones/review-panel/notes/phase-3-native-owner-gate.md
    sha256: ce8c01314ea0e1845430cad48b4ed784d16b3e571b4fa08c5a4ebae36bc746c6
  - path: .planning/milestones/review-panel/notes/reviews/phase-3-native-r2/review.md
    sha256: 0622cacbf8c322717022fd6174c792dbf80dc5cda23f9f4bad228310c6eb6031
  - path: .planning/milestones/review-panel/notes/reviews/phase-3-native-r2/diff.patch
    sha256: 09a9dff4adf8d422e5f8ef332619346c9a3e7e6b062033abcb46c0f88bb7a2f5
---

# Phase 3 verification and review

## Claim

The focused caller, panel, transport and native-boundary gate exited 0. The seven-seat native synthetic campaign completed under the owner's amendment and same-packet retry grant. Independent diff round two returned APPROVE for the three repairs.

## Gate output

    66 passed, 374 deselected in 52.73s

Records 004 and 005 retain the original Full refusal and successful retry separately. The rerun added zero provider calls. The initial wider affected-file run exited 1 before the settings compatibility repair and without the pinned GND on PATH. The focused gate above reran affected behavior with the repaired source and pinned GND.

## Refactoring review

The loader reuses validated settings defaults for partial overlays. PR freshness uses the existing PR metadata query for all PR-bound packets. Gateway teardown uses the same one-use admission lock and joins handler threads. No duplicate gate was added.

## Boundary

The synthetic proof is for the standalone native CLI campaign on this Mac. Production coordinator activation and arbitrary project input dispatch were outside that amendment. The original full campaign process exit remains in record 004; record 005 covers the explicitly authorized retry.

## Open questions

The panel's production live bridge and coordinator activation remain a deployment residual. The milestone close needs its own independent ruling. Main integration remains pending.
---
milestone: review-panel
station: phase-3
skill: dvtm:process-phase
scope: native-verification-retry
date: 2026-12-08
gate:
  command: 'DVT_NATIVE_RETRY=1 python3.13 /private/tmp/dvt-native-panel-run.py verification full deepseek'
  exit: 0
evidence:
  - path: .planning/milestones/review-panel/notes/phase-3-native-retry.jsonl
    sha256: 5494015ea9f17892938c633f7d1cabe1d7f9ba9e65eb32750d56e8c6e37c4269
  - path: .planning/milestones/review-panel/notes/phase-3-native-retry-answer.txt
    sha256: c8e8fea8abab8a3d08130aa827288f7f0f2bae7056dd2a436c57f2e304f7758c
  - path: .planning/milestones/review-panel/notes/phase-3-native-retry-run.py
    sha256: 7fb8d8adb938101de3ceee5e5f588f0fd6d28fab0974e97026691d8259cc24a3
---

# Full verification retry

## Claim

The owner-authorized one-call Gemini Flash retry exited 0. It used the original Full packet, reported the pinned model, used the native high setting and reported zero tool calls. The answer ended in `VERDICT: READY`.

## Gate output

The retained retry journal includes the grant, request digest, result and answer digest. The two budgets combined authorized 29 calls and the runner used 29. Both profiles have seven valid verification results when the retry is included.

## Boundary

The claim covers the synthetic campaign under the native CLI amendment. The original Full run still exited 1 and remains in record 004. The authorized retry ran only the refused seat and used the same Full packet. This result carries no project-review evidence.

## Open questions

Complete the Phase 3 diff review, milestone close review and merge checks.

## Refactoring review

The retry reused the native campaign runner. Its sole additional slot is bound to the approved seat, purpose, profile, effort and packet digest.
