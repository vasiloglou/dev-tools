# Phase 3 ruling

2026-12-30. Approve the five cases at SHA-256 6fe20db4aea1cf7ed9ab072586eec61bf25e22577dfd5d84aeb6e2817581f436 and matching spec under auto=true. Prerequisites and the commit checkout readiness inspector exited 0. The separate test mirror has no commit hook and is used for focused verification only. Require measured implementation and independent review.

2026-12-30. Retain PR 336 and the released PR 337 replay fixes in the current candidate without changing the original approval evidence or merging a further branch. Cover the upstream files and their focused controls under the owner-requested integration. Use installed 0.3.24, retain the approved version floor and bump the local packages above it. No scope reduction.

- docs/adopt.html
- skills/commit-checks/scripts/reach_changes.py
- skills/commit-checks/scripts/reach_gate.py
- tests/test_reach_changes.py
- tests/test_reach_gate.py
- skills/milestone/process-phase/references/review-tool.md
- skills/milestone/process-phase/references/verification-selection.md

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"objective-coverage","phase":"phase-3","scope":"spec","plan_sha256":"db03e42218d19483678a241389ed620484bb9f5db268bff327d43d788e3d7666","spec_sha256":"96d44ee55c6a4e1dccde8c177cd9ccbd0a6b009b307008f1bf4a3bb160913020","decision":"delegated (auto=true) approved","delegation_sha256":"c9ea1a5d93615896974d8be172c1c1cf96ad8402465f89e4452037ff976b4dc3","hook_exception":null}

2026-12-30. Approve the amended spec under auto=true and the owner's instruction to close the live evidence gap first. Prefer a tool-run witness bound to a named function to stricter labels because a label is supplied by the agent being checked. Prefer the closed delegation rule to another wording filter because two filters already failed. The five approved cases and the plan declaration stay unchanged. Obtain one independent Claude Code review of the full phase diff after the repairs.

- skills/phase/process-phase/scripts/objective_witness.py
- tests/test_objective_witness.py

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"objective-coverage","phase":"phase-3","scope":"spec","plan_sha256":"db03e42218d19483678a241389ed620484bb9f5db268bff327d43d788e3d7666","spec_sha256":"697f4a6ccd83d3ec156085012a696edf8d2498803249e9b85451b497f7ef6652","decision":"delegated (auto=true) approved","hook_exception":null,"delegation_sha256":"ec6b72d891796adb8fde3674af242dc25849859181b06b2afd35ce191350230e"}

2026-12-30. Approve the delivery consumer repairs under auto=true. Prefer one entry in the existing script list to a new discovery rule because the list deliberately refuses unknown scripts. The five approved cases, the plan declaration and all requirements stay unchanged.

- skills/components/scripts/components_index.py
- tests/test_own_index.py
- tests/test_toolchain.py
- tests/test_sync.py

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"objective-coverage","phase":"phase-3","scope":"spec","plan_sha256":"db03e42218d19483678a241389ed620484bb9f5db268bff327d43d788e3d7666","spec_sha256":"eb8a127a8596366ac23c4ed5a7a93afe30c8d4b19802a571ac17f3ac34e8b052","decision":"delegated (auto=true) approved","hook_exception":null,"delegation_sha256":"a508a1ce14d6ffb3decd54f751058fe9bc4322adb38315c2ac6af05e0f5ee023"}

2026-12-30. Approve the same repair for the native safety cases under auto=true. The five approved cases, the plan declaration and all requirements stay unchanged.

- tests/test_python_safety_workflow.py

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"objective-coverage","phase":"phase-3","scope":"spec","plan_sha256":"db03e42218d19483678a241389ed620484bb9f5db268bff327d43d788e3d7666","spec_sha256":"d4467006cbe4a00e1099a09a6627e8b69cc894b6264df3cd554339060615173e","decision":"delegated (auto=true) approved","hook_exception":null,"delegation_sha256":"a768c0709a49eaad6c70c102a2be5aa885f4d69fa95c06ef8e4259d5285dc08e"}
