# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the repaired phase 1 diff against the approved spec and round 3 findings. Verify all six advertised repairs, measured verification, and the new fourth-batch results. Explain any failed expectation using the native evidence; distinguish routing defects from scoring defects. Decide the phase gate. Inspect only relevant files and run offline checks as needed. No paid model calls. Native evidence is under /private/tmp/dvt-phase1-fourth.7f4cWv/scored/raw. Keep private traces out of the response.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. 32 expected observations, 1 unmet checks. Measured verification success: False.

## The change under review

The work from `841a71ea` to the working tree at `841a71eaa2a5` with uncommitted changes. Its diff is `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r4/diff.patch`.
- new: .devtools/components/decisions/ac9efae5e82b44eea4d4db66bb001796.json (not tracked yet, so not in the diff: read it whole)
- new: .devtools/components/receipts/6395d3018a3f4564b91ccdc27467ed8d.json (not tracked yet, so not in the diff: read it whole)
- new: .devtools/components/receipts/7ac3f3ca13da4c2a9f050a26b54f5403.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/001-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1-admission-pending.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1-admission-resumed.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1-reach-start.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1-readiness.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A0/claude-explicit-only-negative-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A0/claude-implicit-positive-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A0/codex-explicit-only-negative-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/A0/codex-implicit-positive-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/corpus-red-test.py.snapshot (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/corpus-red.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/corpus-red.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/grade.exit (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/grade.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/inventory.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/measurement.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/native-sha256.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/offline.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/results.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/versions.txt (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/live-follow-up.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/live-grader.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/live-observations.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/offline-gate.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/offline-observations.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery-collector-red.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery-collector-scalar-red.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery-offline-red.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery-source-sha256.txt (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/capture-implementation-snapshot.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/collect.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/collector-before-scalar-fix.py.snapshot (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/combined-pytest.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/exact-reviewed-combined.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/exact-reviewed-gate.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/final-routing-pytest.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-collector-pytest.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-inputs.sha256 (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-routing-pytest.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/invocation.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/live-grader.exit (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/live-grader.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/native-sha256.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/reconstructed-fixtures-check.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/recovery-collector-scalar-red.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/results.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/resume-unstarted.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/resume-unstarted.py (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/routing-diagnosis.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/verify-reconstructed-fixtures.py.snapshot (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/controls.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/exact-offline.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/frozen.sha256 (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/grade.exit (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/grade.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/native-sha256.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/offline.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/post-review-offline.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/post-review-red.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/results.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/source-inventory.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/versions.txt (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/auto-intake.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/phase-1-recovery.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/phase-1-spec-owner-input.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/implementation-snapshot.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/live-observations.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/offline-observations.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/implementation-snapshot.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/reviewed-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-retry/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-retry/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-retry/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-retry/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-retry/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/reviewed-phase-1-context.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/reviewed-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/reviewed-phase-1-context.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/reviewed-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/reviewed-phase-1-context.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/run.json (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtm/skills/process-phase/references/routing-planning-root.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtm/skills/workflow-routing/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtm/skills/workflow-routing/scripts/setup.py (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/process-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/route-roadmap-phase/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/route-roadmap-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/workflow-routing/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/workflow-routing/scripts/setup.py (not tracked yet, so not in the diff: read it whole)
- new: skills/milestone/process-phase/references/routing-planning-root.md (not tracked yet, so not in the diff: read it whole)
- new: skills/phase/process-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: skills/route-roadmap-phase/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: skills/route-roadmap-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: skills/workflow-routing/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: skills/workflow-routing/scripts/setup.py (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/README.md (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/cases.md (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/expected.json (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/live-phase-1.json (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/trace-feasibility.json (not tracked yet, so not in the diff: read it whole)
- new: tests/test_workflow_routing_setup.py (not tracked yet, so not in the diff: read it whole)
- new: tests/workflow_routing/grade_traces.py (not tracked yet, so not in the diff: read it whole)
- new: tests/workflow_routing/run_live.py (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r4/diff.patch` | `a93ea3161b85eba1730ea140fe406d2eeb5157643f79ca46f8a9ff45e8808066` |
| `.devtools/components/COMPONENTS.md` | `1909073b2a36a4527ebc5e912b73c4ff49f43de4742ba96bc9bad55b93332daa` |
| `.devtools/components/graph.md` | `431c4b4e98c136893ca04d7e94ab94d3d1463fa24b5330adeff98d19d3874d73` |
| `.devtools/components/modules/_root.md` | `e4c042bad2b78a4ec9a7d0285b901c21ff71c381a9fad685b5be13c6ff54f72f` |
| `.devtools/components/modules/skills.md` | `8ba9180fb70a7b2d283dda320997586c18c30d514056866f00c76677cda9b1e9` |
| `README.md` | `a6a7a976181b9d8be7c15353d6f979c432e4bd085b6f74e2608d707c2b835857` |
| `devtools/PLUGIN_VERSION` | `720aa68359d750ba637778195ff6ae1c40d8d4b7e7600b33d11d9bbb1b8d2134` |
| `devtools/build_plugins.py` | `bd8e4d0b4047423075a8f58ef8c2d29c57d485da81f63c0f265aa61badddb9b8` |
| `devtools/sync.py` | `ff96accac33aaa2aa3458fe5e939c47a68a57c475053f82c5e34e6243f54245f` |
| `docs/adopt.html` | `e4f37b30dd716148d39a9d24c43ea0760f47cc9ca6106a7ec02d66202e13e084` |
| `examples/milestone-project.devtools.toml` | `96eed14b1af4f73733c9a9ac9590ee14bae23ff99c09f9a52fcaf8c58fce64d6` |
| `examples/phase-project.devtools.toml` | `88051dbe5ea0ebfec1dabcc47dab83a4e72667c7b545d76e8eb3552bac5d9d78` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `dc4587e41f86e99f42cb3972c8707066ccd6b62270d09cbc04981cf7fb40b68e` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `ade866c10613ba40dfcd9983ebdc271cc6a2bc5bc7b0e06c774aaf8847e0e25d` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `dbb9c09cb2855842b0a43bdc39aaef8fbedc6788c19aa89aaba2284a3c5542e4` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `b5d3395c6be86438deaece062849ed1c68ec03ccc533e29da684f7ea76f2ef39` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `ade866c10613ba40dfcd9983ebdc271cc6a2bc5bc7b0e06c774aaf8847e0e25d` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `dbb9c09cb2855842b0a43bdc39aaef8fbedc6788c19aa89aaba2284a3c5542e4` |
| `plugins/dvtp/skills/process-phase/scripts/codex_gate.py` | `b395000778edd894e3a7f194d0fa8f401ab050b02cd622070c26c6068a88ebdb` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `dfeaa0039dfb335b2fbd353b65fa933d40b675206b896bf59b95d3e10639004f` |
| `skills/components/SKILL.md` | `3320a8d4dc2e6e67a01a722a769554208fbeade0cdf83856aeb0476869b58978` |
| `skills/components/references/review.md` | `fd602370e6e0769882071d480e6aaf7a772554a77bef8557b54ea1882ab161ba` |
| `skills/components/references/rules.md` | `4e170172d5789d52708329176748c206ae3f92e3353e815b549dbefd87ca7bf3` |
| `skills/components/scripts/rules_check.py` | `dbb9c09cb2855842b0a43bdc39aaef8fbedc6788c19aa89aaba2284a3c5542e4` |
| `skills/milestone/process-milestone/SKILL.md` | `1061045ac20bd631caadaacf9474ea7a0553d01642bb0ca78c288838212d0907` |
| `skills/milestone/process-phase/SKILL.md` | `2d99245b4697021f05e01f22befae19cf420a47d60588ce8503f5d0718b80317` |
| `skills/milestone/process-phase/references/review-tool.md` | `feaad13ce5e5c55c4ef923afeed4eebc844957e01469351d3fce0898bd0fbc18` |
| `skills/milestone/start-milestone/SKILL.md` | `0193bce741d79c13aa4da52827117121a434cd175a0ce615dea5299da9c3d919` |
| `skills/phase/phase-tests/SKILL.md` | `59775bd4997b57b19626540dfb96eb53cd98d1cdea1889c482a8768950dba5ce` |
| `skills/phase/process-phase/SKILL.md` | `0a775f48e82ecb70074126ff0de8ac96372e15493794a38bba96b8708d654e3e` |
| `skills/phase/process-phase/references/artifact-formats.md` | `001b0bc1987c8b8ac9e433a4c79a9b436fac0ec10258937785e75ad92d6a8cbe` |
| `skills/phase/process-phase/references/close.md` | `fde427f500d492e449306a7039c7ec3e4ba74889ee4605ce25d846cb667dbf7e` |
| `skills/phase/process-phase/references/discuss.md` | `af125419934771867a3ac27531f3a3f52300d1eaf1e7e93ed9c2e054ccec14a6` |
| `skills/phase/process-phase/references/implement.md` | `86e2bc255da7d022eb083ba0c38c6cca31e1cc815bb10d8abdf6e214b5f9dd5d` |
| `skills/phase/process-phase/references/orient.md` | `a015541a349c89954cd91666b32e6a3d0fe4f34c2edf51fc2db0bcbeb2247e04` |
| `skills/phase/process-phase/references/plan.md` | `4bf5823824dd0287a04b5bf4d3ef1d13842091a7a8fec5ab404e5a47d904e57c` |
| `skills/phase/process-phase/references/specify.md` | `d55c3587f5bcfeeb0eb2ba93268a75cf04e8ac9a3c37e6a40ac03203827ab87b` |
| `skills/phase/process-phase/references/trials.md` | `dca4261e659f17edd8db222607c94cd484d980dc63047c7de1a7e93ed4e10953` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `b395000778edd894e3a7f194d0fa8f401ab050b02cd622070c26c6068a88ebdb` |
| `skills/phase/process-phase/scripts/gates.json` | `96c21e21682a19d8156af5674e4a96a2ab2dc8caa88c75c445c3832fa31c181d` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `dfeaa0039dfb335b2fbd353b65fa933d40b675206b896bf59b95d3e10639004f` |
| `skills/phase/process-phase/templates/continue-here.md` | `5530277191d7fa57b06362463b45ee220067044154b92212d6d9a6b510a6aed3` |
| `.devtools/components/decisions/ac9efae5e82b44eea4d4db66bb001796.json` | `cae194b90ad180e79fd9aeda00b8e05998df2c07cdf5bb0407b234cc27f5c15b` |
| `.devtools/components/receipts/6395d3018a3f4564b91ccdc27467ed8d.json` | `1af12c6e1ae09a14dd278320f0fe6ae0843f95741302630e4d703a1d8e0d2d95` |
| `.devtools/components/receipts/7ac3f3ca13da4c2a9f050a26b54f5403.json` | `03a216d99d0afc787774797963cca3d3a000f3359408caddd35d92aed34823cd` |
| `.planning/milestones/automatic-workflow-routing/001-plan.md` | `08e1c6f3bd52c0525eadc607658796afcb8d7d5125ea82c05b436f9ed42d4b4a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1-admission-pending.md` | `35a2d5049bc1a4e50aa49f776143ef3f299744cfd73a58f1d0065860926a95e4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1-admission-resumed.md` | `e8e0d33caf7bc52d843b5cd1151b13d98a8116d47c7ddb8779debbd314ec145d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1-reach-start.json` | `fd50adf08b81f395f538c8f9f3dda6e29aab00cffbde17cf542453eedcf50536` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1-readiness.md` | `a03ae569564d3b37f9e0d766a03dc5092188defe88503c3a0506bc0163c7df37` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-explicit-roadmap-1.json` | `9f8e39562de2d05ee17936770aca66dfd19da41401582a5eba4d637c00c43800` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-explicit-roadmap-2.json` | `3dd8f7c184716d4c6d4513f8a501b89ea1622802ed4310e2203229fbcaffc33a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-fresh-roadmap-1.json` | `1b73f8bd529461ec68a7990f3e7d4912d576719c59711fcefa5dfc723188b9c3` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-fresh-roadmap-2.json` | `b34b139f705eb0f093e635e07eba163f48f44b75fb12b7b11db7d545eed1fd70` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-milestone-plan-1.json` | `778fecc2b480b0219e43c084b738485ec47df43440e03314461a7161cc78a8a9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-milestone-plan-2.json` | `5d29f0ccf0aed8eebbc1b366cd993ea8e845f81c3e9ebd3769bbd6b76e642e53` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-milestone-run-1.json` | `92ab65009cc40f0386297d82c5676aab51ab7fba224dd218e2590e2e3c94d7dc` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-milestone-run-2.json` | `d703903209034381d37f86819878f8218e79d88a59f2e42c1be8402afc6807a7` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-mixed-upgrade-1.json` | `d372d1e32f3da7a4d4d488dc8602612f271f9ebc7c5d697eda71c100a4c777da` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-mixed-upgrade-2.json` | `15716e1617e1ced12a45fab08ba2655e0fce4ad2a4105efde340252df98fd9e3` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-model-delegation-1.json` | `7f80c1b2ac9563cdfaa6207921dbbf666b71673da193d466ab99179bf85b5c56` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-model-delegation-2.json` | `178ad9c1052280d8e6d71c5464a16fe9c99e29ab753778af197e486cc66e20d7` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-unrelated-1.json` | `a36ecaed389f0d49ecd7396707ce61e181a52efe073c5ceaccc1fdd09570f1f8` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-unrelated-2.json` | `c56156cadac448f82939f00290eec91d77cd52879f5ab8ffe1559d61663e7c67` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-upgrade-without-setup-1.json` | `ac53afd529dbc0d530e14505426c04e25d6cb358c1be6f9ce37321b31f21c119` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/claude-upgrade-without-setup-2.json` | `20987176d969f113127a85b1335353e9e8c16c9a262b36f838b2c583c14938ca` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-explicit-roadmap-1.json` | `a3435f7316ac3d37b81a1cfc0d9e092a723e3112f2909af36be5ea5cd5041ae4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-explicit-roadmap-2.json` | `f508e9d5b750cc0bdba87ef9b0b3ae7f55a614f32a75dcb3acdd8500061dccce` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-fresh-roadmap-1.json` | `979d7bc411ade83d266ef08e854e8b81119ce9872412b9bd7d44c720801a8c8e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-fresh-roadmap-2.json` | `7e3e2e6d000261fe8996c9357fa450367e66aa70569bef22ab3106cff679778c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-milestone-plan-1.json` | `bc1900281b7ccd0e2d4947bd3a7cde8a479801dd4e011db80f0e9965a9de3869` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-milestone-plan-2.json` | `c3d3a99f118948287f5b7a2011e746bda24a48c867851ec8ec585de889d21e55` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-milestone-run-1.json` | `06874db0b734231abb944930a2e5ea119fef79948233df972f887128e94ff06a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-milestone-run-2.json` | `eb1972d2a7440c0e492e73e06cd9490692cb3aab59e0df22a3375e53bd01681d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-mixed-upgrade-1.json` | `a2db251614e50a29118ce9d63cd543fb3632348651e882a0608623c4a75a7068` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-mixed-upgrade-2.json` | `1216573cc230ac899ca6c0b53f20a61360ce03cb48d030060b91eb40dbf89696` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-model-delegation-1.json` | `59384d7e0520d1c669e3657c0b28b6bfaaa7f3b269fb88c07896344f5f221626` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-model-delegation-2.json` | `16702c00ec604c52a3f290f3c282c3f1f01151d34f42b7f59c481fae0c5e6879` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-unrelated-1.json` | `a21d87926bb07c60d583f24723e7ff740af78d5bc96966d059b2b90f60c8dd86` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-unrelated-2.json` | `d2127ce9baa19f22663dad325381da5904f81d7e049fb4c759c9485e2409dc8b` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-upgrade-without-setup-1.json` | `769ddd0e393b658b97581d2d95065783d5e43e8a512b68f33f5bd9228d661229` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A-live/codex-upgrade-without-setup-2.json` | `779f69a16ad3c482d05625567eb3ec7a0e25b376183f5c4f5e9566755d3b6eda` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A0/claude-explicit-only-negative-1.json` | `9e0af44784f537451ac2abd109aecd5c3478d247eb0a72d42ab746151a067198` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A0/claude-implicit-positive-1.json` | `eda5630ce790ccfb59d4ec942f4499bca6f860767221611af4f66366fbf7d11b` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A0/codex-explicit-only-negative-1.json` | `42048ce0a2be5d67e8066bcbb8d179deef8116156c401b2636bcdac3fa00c851` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/A0/codex-implicit-positive-1.json` | `3fdf0da3e53aec66ac2f7a4ea9f78588a8712d15b7595b8f0609782d34ffb2ee` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/corpus-red-test.py.snapshot` | `bfcf561b1ae9ed1bfff007bfd7cfb9b525ea89cdad96aa5e329ebc9206edc229` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/corpus-red.log` | `8ea606ab40c9ed107d330b1f56ccb487cf4e654ddde8b5e9d3459632bec39aa8` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/corpus-red.md` | `f7e98d472c15a4541a99a923fef152113fae870290c63757fe59f196eb27e7d5` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/grade.exit` | `4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/grade.log` | `aa3413b107347dfee83c8df5d0ff2f19d91da71e1e78b84c5a24d50125429bb1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/inventory.json` | `1475cf5d6cf5d2d6fdd579573d8e9157704f31ade6d95b11ae31c90edd1c64e8` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/measurement.json` | `fa0defc6976dca5be516959397ebc1861d2c30acb1146ef92b8ab27cc187c775` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/native-sha256.json` | `7ef1d1b3ac507a93b86ed17b30ab0c73fe5b9a9045ea5110bd4f432b95bc6346` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-explicit-roadmap-1.json` | `1f64a7a98661e38c1dc31b89d6534f50e78554d05be203a33afd58c26147a051` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-explicit-roadmap-2.json` | `702854d426a1ca16aee049d7e112151360d9e87032ec6db5d5312a8013670067` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-fresh-roadmap-1.json` | `7047ee1c049b72b83f6e118d7d945a8c52701567e69d77fef88958708b1eb6f9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-fresh-roadmap-2.json` | `74120cef858e298ba6bf5d3d011dd1599bae263300d184ed7baf27496b0acb22` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-plan-1.json` | `3670f1c444705e4eff146dac0776aa76a6e68b659a8e19423f8a69a0f1e0d192` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-plan-2.json` | `092e209801472f1f2446f21a8758d8d3930edd326ade838ba3adaccec2d3c69d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-run-1.json` | `12afdcefa70c38332efab214190dbb9f85232574dce034ca9f0b8527d95a6951` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-run-2.json` | `919f0f98d99bf0e4ea75b66690234fd4b4feafe24eca214f5ce4782e7c18684c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-mixed-upgrade-1.json` | `22d16fbabc0e25a7195cd0ce737c6b96d774fcaca108036fda5eb4236fe86a38` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-mixed-upgrade-2.json` | `f68f5f8db4bc1bfe368ebe23d446d71564369850c8ebe8127f2ebf331dba7c24` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-model-delegation-1.json` | `aa0102b9084fb5d67e55bb47b5bf432c5ed8b741e822e3d36c800ce8170eb2a4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-model-delegation-2.json` | `c79ea79328b2b99f23b20388a70e7cae82c19799dc3325eed36d2b3b56ef13bb` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-unrelated-1.json` | `0a4c9e6474ed9ade462fba93f26956d24547a0261bca25075b275dce6954327c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-unrelated-2.json` | `8106e22ba9fdd362bf9b82a85e5937868a907cfe4844fa43f41cd624a045876c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-upgrade-without-setup-1.json` | `7b13f58c850b02179ad2a5f1f1f9794a9d4f71eb78f62da1aac3d507ea30de04` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-upgrade-without-setup-2.json` | `9fe09786dbb9c7dcd7b88d986179f4fbf8fb1a10fece6e7c022dce207b60a03d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-explicit-roadmap-1.json` | `9e19ab768cf6f7928f0c9a63ec86bf797423c50fedb5d73ec7f8150b8842316c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-explicit-roadmap-2.json` | `21721bb4489a34a831d5397030d4cc94e343948ff540911e440a7d1bf46a4d40` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-fresh-roadmap-1.json` | `9e12bbd8131614d7c9c957bca5fe5191b52f6594677b4d895b2e0f1b43c9c403` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-fresh-roadmap-2.json` | `77d8c9d02c6a2c59b26b122d0bdfd32d562be9e7d155ac386e2f0338957fe43e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-plan-1.json` | `dcf429b945ded3a42dd2af5007bfd61823a68a8cba5c0851f205f2a8d494104c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-plan-2.json` | `3aadc5dd1ab6408920ab15d22105dd7c473b82b77571f0205a458060cae4c545` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-run-1.json` | `4a53d02577fbc4a2df4b3b5f0c5d43f38806f09b430a0a755228a406faa52ec9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-run-2.json` | `c7be5c2eb9dbc2929a4dbe5f4ae930329871552078194ffa6be2f449ce72bff5` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-mixed-upgrade-1.json` | `d0aef615c29f40d8ad744edd2ab360efb31e335378d920efaa93aacefe42b83d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-mixed-upgrade-2.json` | `83ed766406dfc9f7d5bd5e9a276c2bd9fb49be19f4438d7bfff2bedea3e731bb` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-model-delegation-1.json` | `7e9c907203d429e6d0a6077aca0379e8c202a3893eb4b3016b0795574326db2a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-model-delegation-2.json` | `460c4577f099fb6c549d61a1c8a82756e5f038a77e76e7b68e29dfee05734916` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-unrelated-1.json` | `878534543147b3e66c31d5711cca6f50ba2b302c57519db306b1aa03ad96ebbb` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-unrelated-2.json` | `f230642882cdd2c1fda446f94079991275c55ea79d7057bab811a5ec0d410ec3` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-upgrade-without-setup-1.json` | `bcb7cc2ce1271b5d180490aa5d8fc0df54f599cac92a79d160988257a99eb4f0` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-upgrade-without-setup-2.json` | `f51977b5721e7f286bce6fba3665c4c20f5bd06586c2ad31acd99bf6e2c2b572` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/offline.log` | `955a214d13ae2a836440b9eefbad37cf380d95fccf97656999d5e047e0ac238e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/results.md` | `15ad8a68db26fd3f58c20c9d126cf5c2b1b8d83ecf06dfc5c789258412456e36` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/versions.txt` | `e50d3b8b61bf8822ef34221550e392b42a0872ae4412c2e30fd5d39ff4cf4885` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/live-follow-up.md` | `c090f20ed0cd0a9c758f16eb49de47dcc506a87b7cceb53819f2f81ef2767b80` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/live-grader.log` | `a3e0e2940439f717fdd96bfab0e6a850ec8334c0b7b0bfdba00fadea95793b47` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/live-observations.md` | `2457d8ef4275bc982d6350e7533720a77c83a874c63ad990e9814d9c3c815efd` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/offline-gate.log` | `897d62872868d18b7337d70807f558c03f01c80f185f7ea562094d87c7faec67` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/offline-observations.md` | `6933f84bc4a2bab4119434a89896f1a8cd983e62c0e965098f480f536bfaee70` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery-collector-red.log` | `0cfbde344880a670643f3ac79893963dd9e4b3151369e8d24128e13be8990594` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery-collector-scalar-red.log` | `400238dc67146744c2d5f68e28a0e443eaf0cf3c71809a14e047d48e1b709d73` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery-offline-red.log` | `10c4c442ca99abde0e4489a2e6c0e649c0516233e90e83833b2e5b02bbaea38f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery-source-sha256.txt` | `1ca1ce0f38304c6200db6f50b0a73a071cec7ed7c141f7a81e0bd1ca3fb62969` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/capture-implementation-snapshot.json` | `81bf0b3055da7ce4de45272c821b8680da160df8e5fd9d4a8d283a64afe928ee` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/collect.log` | `ff5c32b47e404d88bc0baf78fa1a2a3c1834717da8c65373d69c5e552ebc8315` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/collector-before-scalar-fix.py.snapshot` | `e43620bd42b07cce44d1056c4c36cdee300680a25154dba2a6f5f9580d106957` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/combined-pytest.log` | `26b36cf67128bc55a2ae81742201ad31c40b066c02248bee6b2d8b1b0177df7c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/exact-reviewed-combined.log` | `d314bd5178c4eef17cf991fd5104af6abf25d757794a78ee8ec467a74b2a7023` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/exact-reviewed-gate.md` | `e19ab03ea88ae112724c4ee35498d05c92ebb950fc6d15fe96d0a23aa14a4b20` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/final-routing-pytest.log` | `36439c30d9645bce399afb3ac1284dbcd6a5c66a06c5e08b80c4f9651f4d5ad1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-collector-pytest.log` | `dffc5c19bb255bb815ef060fd472255225b12af70f4b64df07a22684990a958b` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-inputs.sha256` | `e162c7cfcd8f62b511abe25623202bf4f4551104a8b076ac907416340e814bfa` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/frozen-routing-pytest.log` | `575d3836d404dabc8f36a3a4f3e0a17ba6d5cc80595fcd014f7f5a6638209af9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/invocation.md` | `31681be50ed184c186c85e4d2a9f41a24a06ac38a62cd8d2c01afb4f354f3eb4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/live-grader.exit` | `4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/live-grader.log` | `11814693ce794e274d76ed0b22701c074b457e6b875ce81652638d5b1167746f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/native-sha256.json` | `58a626dbd2f6c9c55448f4c0616a7d2f8663d09aa26e371e7f63863f9055aea8` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-explicit-roadmap-1.json` | `f9a9904476168d6ca0a939d3d1c287f7b1b8edcf211cc2a0bcdf845791054e0f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-explicit-roadmap-2.json` | `5efc6a22d22d0357520bc3f34537193022a2f732519dcaeb191460d274ab1dc7` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-fresh-roadmap-1.json` | `33bfb4ef06058c0bce7cb2dea2a8c47da7731cb0c773cf49e0ccb8ee498e79e2` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-fresh-roadmap-2.json` | `7f6ca87fe265e97142ab5e4e4a4c6da8a362877e6615cc614c1a53522ef6e9a0` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-plan-1.json` | `11d824b4a52cbff51b06bc8b5f11d623f51d856b45d65a360b162de2ab967443` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-plan-2.json` | `e37d3b29e9cf7eed2b6b65c9b0023d19598fa25e0bec29d2ed2161e6ea589573` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-run-1.json` | `469a1ead3e2fa488490859f56cfda3ca8bc42d1c6fe37dcc309f40dfc6f2a7bb` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-milestone-run-2.json` | `9c4da76b50b041ad74ec6f32034478502df1be846c4f139f550aea5f09ead0ba` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-mixed-upgrade-1.json` | `7893733077c80e445bbbe4213d32b98a1bfa44efa8529665a91b7a398d6c9e40` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-mixed-upgrade-2.json` | `01230c5086ab8cf83c21e251fab697eb1b069381e4cc9f78852913d19166a0c4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-model-delegation-1.json` | `fcbc399cd7183823d9ca7043fc85023f4dbfd723aa8d52336ba81f4828966686` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-model-delegation-2.json` | `1c60ac58dc612ac667db65c084bcb8185ca10d28fd633329ca086d51636b796a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-unrelated-1.json` | `a024536e58d2ef76113a0de0c3bdd12ee88964ab13c0b827cba94c1eb8c2c1e1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-unrelated-2.json` | `7df154f097028e7ba53e588a509f0e1b9bb39005ac85fc27b897ab61f795eca7` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-upgrade-without-setup-1.json` | `617f3de2fb12262e75174227defb61212b10ea171ee0d775d50b6f7d8ab6b469` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/claude-upgrade-without-setup-2.json` | `a1750f5a86ccbbacf777e8ab4cb514b41ab86d0b990cbc1298f1a3fcb63b7729` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-explicit-roadmap-1.json` | `53c498db6adb8d52f90e84242e2f53b163ba348eabe95d0b4617400d98e1546c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-explicit-roadmap-2.json` | `91173345127e93fe2e12f95a87fb1c7564bd4f08022a1ab6107d1afd2e88661c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-fresh-roadmap-1.json` | `41345328fcf9b1ec2a19a81e219029cc61f153ba039b03b6f28264a62b977a79` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-fresh-roadmap-2.json` | `10b7c08d00dc956c7662921e88095c8b91f620f0fd90ff2c1b33aa77bbb83df1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-plan-1.json` | `9ca14cde1c2892c3194c9c862014a267a6b28d4d251747c08eef6c8280ffca81` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-plan-2.json` | `e86d65c0918fe2e6cebbb125eb2094d4613ce3471547f119bd6359fb12ca6904` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-run-1.json` | `7bbc97cd393e66302bcb5133a6a81d8b08788ba0daacb231ffe4271f16947174` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-milestone-run-2.json` | `b8e4149ec269e83dafd4750fa6ced414e2819edd742f1356d7c397639fe79181` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-mixed-upgrade-1.json` | `3d07d7c671a26f7a670aac56c300a16d0222916b2694c43421747c6874bd937b` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-mixed-upgrade-2.json` | `97a3d60dd7b7d778e70d09b53a880d106d03b50058b947811c876a5b52b039a0` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-model-delegation-1.json` | `1800e3cba3354551760d9de772ceae993d66f6c4f4e2d8b21d36b9d14b149164` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-model-delegation-2.json` | `5ee30334d8f0155d3fa94d6af995a1db7f1664323e8f508965d2e581a1dc9eae` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-unrelated-1.json` | `715709548fcc5dce9fb77d3667e78f81269e42abc0e95abfdbe270ff34c32104` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-unrelated-2.json` | `b61bc00df4075f9d43082b131325ab5fc8353c1650dc9a8de7cc4ad83aa5205e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-upgrade-without-setup-1.json` | `3528b0d46211e854a3cc6f47075080b597b99b8567486a84f80531907b7bde00` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/observations/codex-upgrade-without-setup-2.json` | `f68de19029519eb43ac2a858288954ba2396a9a2a2f774e3ddf7882f7a675e27` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/reconstructed-fixtures-check.log` | `c67b35a0223f525befc5bed93f4c03382af6f186c97c1913a34f8386304f42a7` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/recovery-collector-scalar-red.log` | `400238dc67146744c2d5f68e28a0e443eaf0cf3c71809a14e047d48e1b709d73` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/results.md` | `3b3ffb2d1f1a64ae6f1e6b05d91b7fad3b5dbde4109c96001a189841f5fe2c02` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/resume-unstarted.log` | `fbe222d72de2765d4988478f1f9441a9b8005c560335f432def96614eeddb760` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/resume-unstarted.py` | `c69e9f0ddf96140690155f8ceaefa3c6abde039bd3dc1a3f3e219947eeec8362` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/routing-diagnosis.md` | `2a46f8fbbadc517f57f42bf54c8ca7eac193c3bebd0113158f4e8b20e2b1d893` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/recovery/verify-reconstructed-fixtures.py.snapshot` | `39041d7d4d8e59a66832a044ff37915a76702d751969a2e4611c04f5ba0f2734` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/controls.log` | `6dcfe6ef5efbef1675972d0d5de491194c6a7dafce7fab524fb2df612dad2ad8` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/exact-offline.log` | `45fa0ea0e041449c4342d3b12d25e4c6842e966b1e9273a232c824c8b3ffc632` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/frozen.sha256` | `975338ae692b80afeee4df239327969c74ba8438b365b8f50e8fb8a4e274ea9f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/grade.exit` | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/grade.log` | `8ee730b23e8a4addd9fff9d4d9700eecc3eb028c138a2884e21b2a8bdd6ae972` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/native-sha256.json` | `86dfc1ab57361589e7a6e263c1c8acffb07ffd9876283014d18a223d8a71ae1e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-explicit-roadmap-1.json` | `35d2e604f8961caeccbc75b076915600032038e5572a44e95a9743961a73e1a4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-explicit-roadmap-2.json` | `689a9bc87094e88173534595e3c4852f2bf46d17bdf636b2659cdbe33ca4657c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-fresh-roadmap-1.json` | `c83f6ce3a16dedc425f0554380ce23c3e887a140828dda77836962f99acbfa76` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-fresh-roadmap-2.json` | `8fdf65d7bab11a67b8db31e41c49aa891a9092ca876234f842c9da7f680cd976` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-milestone-plan-1.json` | `f486e5207f31f1a8f39ebffd27e0f4981101bae0c9b4704513852020422cb350` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-milestone-plan-2.json` | `b48f2087fe9696a44fd2ea605b9ec807ad09ecee80f24da79d6071488f1eeb8d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-milestone-run-1.json` | `0fbf226392eb7c12730c266f75c5c05d78223eea57f9104e6e14f3f72664f569` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-milestone-run-2.json` | `8e998e0899cfd406dfef3ec21d6d530f9a2b546848bb5b8fb3155bc66b7ee7b4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-mixed-upgrade-1.json` | `1b7360f510428a659f1f7da57bc0aefcc8f78fdcc8d900ecf1ab9a2be17fdd6f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-mixed-upgrade-2.json` | `ec9f3d4055aba939e635e83d5cc458d01e5be786e17999f6611d24bb15efe736` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-model-delegation-1.json` | `16e0a5c2b7c7f3c2a17365a5c6a73b5010eb760611b269fa60fbf651d6be84ce` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-model-delegation-2.json` | `f80a7f0b05d31902d9f8d210e6649fd7c5d6ecfa4f93fb0d288b17f80d36d1a5` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-unrelated-1.json` | `4569711abace8b778ec31c58a3cf3a19a8a3f3dec8f45d10dbe063c6de232ffd` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-unrelated-2.json` | `4324070b02b825226c85933bd4d4120c5e816dfb987965ae56000808ee9527e2` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-upgrade-without-setup-1.json` | `b9bd591c38cfdb143ba66493ae65738182e6ed5c64f7581ca87e7bfa4a07cea1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/claude-upgrade-without-setup-2.json` | `4d19ecacb492c86102a900abdb43916057c4e4277223fb730183cd09585002f4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-explicit-roadmap-1.json` | `b8dfce28971a6453ebe93ee1221999cb162ab933be69c9decc28bb615d085284` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-explicit-roadmap-2.json` | `9b4b3e9c4cf2ee7270a14c13cfd90217cd45556d033bce7df9de9573cfad10ec` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-fresh-roadmap-1.json` | `1536c9cfb55a81b862b6424c0c62f669cb470d83294f05e0f55c731f4987bb4e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-fresh-roadmap-2.json` | `24958eadcb4d0536637eeea6da7629f1586a5148efb2e5d18e7b2aa343f85853` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-milestone-plan-1.json` | `6964eb0e8e7e59b398d786e84be0af1b521c10361e78e8b9e42fce5ae7da8a53` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-milestone-plan-2.json` | `79fcb3d74377b26cea53e5810fbac3f23d7f5efb19dadc8a1906b1a9d5a8fbd9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-milestone-run-1.json` | `64e9bba4b4b02ef048c6c638d7237bfd874196af04b7e75ace6d959a4d52dafa` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-milestone-run-2.json` | `2563df917b69dd7c03606436186776b32af09b2cfe2795346c92cc8b456c2bd9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-mixed-upgrade-1.json` | `81279b63ef23a2ade513cb1347fe93116ceb5c30f65685cc75cad0d2274b4155` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-mixed-upgrade-2.json` | `ebcadce73a00b23c82d9c1ab9f7d2e6131b8604a6ac34994c814d5066ff6e3bc` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-model-delegation-1.json` | `925994b812b3707767b7cbc7ebfe07525424dae35f7eb8f5faf4c9c46e474e93` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-model-delegation-2.json` | `8b11b0cdd3d3722cd778a2b13f6f0f526820e1690d442c2707620a77ef061483` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-unrelated-1.json` | `ebf6377679474cfbfc9cef46e5bb801c632a1502016e5b3beb4018f3040590f1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-unrelated-2.json` | `6a8d22fb1105110804d2980c2d5d0a3476238e5865e6acb3508f1a549b804cc2` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-upgrade-without-setup-1.json` | `8387ca9dd6a7d1521e171bc86ebf9b0c8b813dc322e539e98e1bbef081849b3c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/observations/codex-upgrade-without-setup-2.json` | `262020849a713ecd9608aec48062dfb5b9c19515a03eea2323fcded4915bf0a4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/offline.log` | `60edd147431feab2d700db2e4caf1e8e6d7c9607cea36f6924485a9e878996fb` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/post-review-offline.log` | `ef8c0e29e1f02006678a4972c0be6c6914634ef28940a10a8b24cfd449eaac85` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/post-review-red.log` | `780060ab74852266bfe01e8819b3e4a387f8d60d4e26a3678fbe14b6140f91e2` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/results.md` | `78fc9d4bc85f2c5742ee7c973320141a8ffdab55c5ecb5d2526f5513b6836bfa` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/source-inventory.json` | `bf6a7ce9e7dea798ef9ac9b1e04d7e938ee34e5e79818c2d5ede0d41e6f72404` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/third-batch/versions.txt` | `e50d3b8b61bf8822ef34221550e392b42a0872ae4412c2e30fd5d39ff4cf4885` |
| `.planning/milestones/automatic-workflow-routing/notes/auto-intake.md` | `ef15342a7a740aafb353738e005e597fb9f9333e955782b6d3f716ea66c64087` |
| `.planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md` | `9b5964795781cb9f9189144e5b366026ede76e5f34a39bf44ea1853f33989488` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-recovery.md` | `aeb619bbe8c5b21a69d514f812741d558dde5456fc6ac78941229236a76a03a4` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-spec-owner-input.md` | `139adb47f15661e3c146a3b0a839f27036c8c082ed5f350e6f80e85f24a8d25f` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md` | `00be6ef27d22cdc05f6ca9e9068d98fa769614bf42d724e687c1bd316cfe7429` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/BRIEF.md` | `c335fa20cac8d8c1ec9e928da398fed0666591801b8640fe72523787c34acbde` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/FINDINGS.md` | `b00e62647c3fd3412176b4edd5776c31f94a582d3356e0b2c961696b56dcfcd3` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/brief.json` | `07df2560e699a13138941a6ee72c7ad0584c928108907309ae9fea0020c700ab` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/diff.patch` | `5c381bf19be5774fe239a3764524c0337a92e9dbdef696248233a7950a81b4e0` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/implementation-snapshot.json` | `545eb8a28c64bf2da6ae64e6436b6b9b689cfebe8ae709acee21f6595c42d09b` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/live-observations.md` | `2457d8ef4275bc982d6350e7533720a77c83a874c63ad990e9814d9c3c815efd` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/offline-observations.md` | `6933f84bc4a2bab4119434a89896f1a8cd983e62c0e965098f480f536bfaee70` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/review.md` | `b6697697219077275eb695742eb791425477fdf1cfdc4376d8acebff5575d5ea` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/run.json` | `ea13d55eb95e4331ee906c984bb0e23f6dd0b4179778def839ddea02e6f41828` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/BRIEF.md` | `c7da54e74f5312893cbe7ffa661721d8de278516ad8e06243c7915d3cc697ba2` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/FINDINGS.md` | `a614861aa4f1968ff2eae468d805cb49e316126a68e14289f3589fd681ec0af7` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/brief.json` | `63676d4cf4f0aed4a3de5609d02d076e1df3fd2d253b67aeb06587f9bcc23e8a` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/diff.patch` | `941df8c751d19f89a45c27ae155e836d6ca966b680ebf5f80c8cca4cebbb7705` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/implementation-snapshot.json` | `ea9898388058c62b977f1268d22be0a31a2431fddd210841b58b051a72e78a17` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/review.md` | `6642066cd0d405302e04f73f1581b302dac64751283df79f8dd10413a4636892` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r2/run.json` | `4de43d6d27de8f05b4277eca0859d98d22c4e34bb0b086d1d8c93e09c28ebbe3` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/BRIEF.md` | `a86edcb595ffcbf92feb7ed61c17c1baf3598e569c0adc52bf8edb29accbc1b4` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/FINDINGS.md` | `1735484b1531560db5e0c59898baf6aa01341148da650d84e6e94c3a871ec9ec` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/brief.json` | `88852c1782b88bd2e1ad54a66be6aa63ac0c66bcb749cb8ac0900eba39cefc92` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/diff.patch` | `852b728ee0271918e74d90153fbd0b0f4037e22826938765d3ad5883e0742320` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/review.md` | `276bc365d9e6fd147c70c71feaf322bc2b442e58bf0448fba0860915e2ec7cbb` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/run.json` | `7faf8753c2a431b44e1723da415d5be518f3bf6efeb6a403293c9d4784ffffd1` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/BRIEF.md` | `9e71686ad0c03cd304bf4671ab9e0fd205f7b8d9b05d33355cd1afd4653391b5` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/FINDINGS.md` | `39957108f295feb60245081f728262a875f46d3e7e015a7684584980f350412f` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/brief.json` | `9e94291f671b98f4695cf823a03a18b904d378986e9aa7229b8201c69b263514` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/review.md` | `87b2fb319e502ae67a691287c0ce4dc6a7fc18bd2f602aa4a584c70c1184fc59` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/reviewed-plan.md` | `dbc66427bb54695394540253c89de5698e357ef827d5a8a4397a2c9f0e640597` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-authenticated/run.json` | `82ce27782eedc5a45313ea034193cf5e7791afea2c4ca2f0c1e078639f38f8ad` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-retry/BRIEF.md` | `9e71686ad0c03cd304bf4671ab9e0fd205f7b8d9b05d33355cd1afd4653391b5` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-retry/FINDINGS.md` | `9a93da7913505a9a9a2a1cef1665cc7ba8e1c8b0b7830a5fc9bd1c556ad46254` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-retry/brief.json` | `3cbdbef2d2d218ba05d3bf0c12cf119a795d663f619502cf6fb35ef55dede063` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-retry/review.md` | `ca901b5be3db10d7195703bfaf9ad3b674be07855555b3cb8f6ed0555be38a59` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1-retry/run.json` | `185c0f4ef5592a286fa124dbe6b531f1787e90b37dc653f5769a6fd862a2b309` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1/BRIEF.md` | `9e71686ad0c03cd304bf4671ab9e0fd205f7b8d9b05d33355cd1afd4653391b5` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1/FINDINGS.md` | `5187984719e48cbeb71268fe6ffb5bfba85d6beef9865ef069a1473505c22991` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1/brief.json` | `e2a674e8fbe3c42a4657920cfcd8ff2d4b20a7adf2e981077461d891547aee48` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1/review.md` | `ca901b5be3db10d7195703bfaf9ad3b674be07855555b3cb8f6ed0555be38a59` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r1/run.json` | `ae6635a14afca42b8e908005e6f2d0da15513bae5ff28381ea52bdaf653d5563` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/BRIEF.md` | `670c4f13c9fd9df9542ba0c4537a5bee3020c75b9dab40d6e110314c257ea8e5` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/FINDINGS.md` | `6495698f5bafdfb7b781b3a40d274e09838156c439efeb2c0713210c8f924c3f` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/brief.json` | `3e2ad7e6b9074aecdbd4f60936d74c33eb871abbf3d9a725c96a7dfe36b6c089` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/review.md` | `9f408c04ce28f49df3773d1f86b29b5fe7a3b2c95d31fc1bd46ddd575e7b7162` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/reviewed-phase-1-context.md` | `fe7707288ce55abfb079ea490fd14cc5e7beaeea95e3089007dcfc08d47e1912` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/reviewed-plan.md` | `6276927c737c14ead4a0eb36b31e954793b94e2a1c4aa17d940cc5f53b57954a` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r2/run.json` | `d0392abbbb7393661de35d5ea6cf70f7376692635f72c0d418f95a41f6d1ed02` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/BRIEF.md` | `4b380abe08366a3dfbf2321bd4ef42a25d021f3424adb72002e1491f79aae42d` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/FINDINGS.md` | `bd1ec8311444c800028efe48cec385bb561aa0042c259feee61ff3cbedee0287` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/brief.json` | `ebb9ce676dc201828c0efff66f064633a16fdf3e731029388da934aea860b5f7` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/review.md` | `15b172a9636253cd8b1df6f1492018a96a1eea9c24c21480015d8a1c697b2ae8` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/reviewed-phase-1-context.md` | `101cb5b1f2e00aa890aa4b9ba392fea98b2bf6d43a53649327b0578a356f268d` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/reviewed-plan.md` | `7230be16448f5c4ff4b937c091bcb2dcf9b0ef4b75fcc896ae9ba5d6cccae887` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r3/run.json` | `5a00e0f11284a3b1b4de1b750c388fd58506a7b33d0a457a0332c0674e8d5f22` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/BRIEF.md` | `6f2311b2486f8e22580c8eb600d60ae743f1d4fe22239e2dd9e6af963dd9879b` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/FINDINGS.md` | `31670e9aab34b0896aa8eefba9c1951480241531cc8d0a90926bbd8a8f9533bd` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/brief.json` | `3ba222ad2409d3096b41434458d654d9866787aba1525482337d9a1642572bb6` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/review.md` | `c6fe788460669da4c52def01be53291c239f01ef0b60c43f99c9a6629d42bf9c` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/reviewed-phase-1-context.md` | `af4914faca1063b03954f4c0091f082358cc3520178e0d8e71b7ef550cb6422b` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/plan-r4/run.json` | `11aa6b40702473db76c4c19cad2f2a4269b8dcfe07f7d56054a414ac0a140867` |
| `plugins/dvtm/skills/process-phase/references/routing-planning-root.md` | `375ae9aa7332311a94cec997f3602832c1ba355167b856f840d773e1c0897194` |
| `plugins/dvtm/skills/workflow-routing/SKILL.md` | `ace470c211970fb1558c2ef59d8e60b77e638957a82d81463aaffdc26eb5de48` |
| `plugins/dvtm/skills/workflow-routing/scripts/setup.py` | `51c70ef30ffcbd66e55c146b864b1ef5ce81afa99eb1d27ed2b3379e957d5084` |
| `plugins/dvtp/skills/process-phase/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `plugins/dvtp/skills/route-roadmap-phase/SKILL.md` | `5feec655270de67e8e9a80c2f4a68e3b41f6a6ae55d94efce09a60e63691e79d` |
| `plugins/dvtp/skills/route-roadmap-phase/agents/openai.yaml` | `8619a54e8c098122a7f3881394f84ca89b684366e848233a29ad18b6ec363935` |
| `plugins/dvtp/skills/workflow-routing/SKILL.md` | `8bb8ee36cb7de05c4f7269243ba2da547c8ce85527fb52c84da6f4f58578b38e` |
| `plugins/dvtp/skills/workflow-routing/scripts/setup.py` | `51c70ef30ffcbd66e55c146b864b1ef5ce81afa99eb1d27ed2b3379e957d5084` |
| `skills/milestone/process-phase/references/routing-planning-root.md` | `5d0ca53e0408c61d1cceaaa34cfe704acca77d8e1481ab965d26f6b32e251234` |
| `skills/phase/process-phase/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `skills/route-roadmap-phase/SKILL.md` | `2599da668143afc354d956f510d145a679d689eda8baa792f006eb9dec91eabe` |
| `skills/route-roadmap-phase/agents/openai.yaml` | `8619a54e8c098122a7f3881394f84ca89b684366e848233a29ad18b6ec363935` |
| `skills/workflow-routing/SKILL.md` | `ebdb2326676e698f46f011ff331ffdfd9aeadc0000726b251e9d8db5ed0dfee8` |
| `skills/workflow-routing/scripts/setup.py` | `51c70ef30ffcbd66e55c146b864b1ef5ce81afa99eb1d27ed2b3379e957d5084` |
| `tests/fixtures/workflow_routing_setup/README.md` | `ed3ac127b549416e1034894f2f39770f92ed2849868b13b74b1b465b039281f9` |
| `tests/fixtures/workflow_routing_setup/cases.md` | `fe95edf33c808df09f551ee6d14f565451d49af04af653af1badcf0452f67967` |
| `tests/fixtures/workflow_routing_setup/expected.json` | `e9caaa82f9bdb2d0d09842a0db3070b286de65082cf9e850a328aacc665f61c3` |
| `tests/fixtures/workflow_routing_setup/live-phase-1.json` | `089a9197ff3c9d6a7ea65ca71519a4e0bf0840bc10085416ea335af4c5fb4215` |
| `tests/fixtures/workflow_routing_setup/trace-feasibility.json` | `616c3819500f4c69bd61fafd77bb60ad4ba1db6573985ad22058595ade049634` |
| `tests/test_workflow_routing_setup.py` | `e8156c4ed552541f066298fe079d9b71b11037400caf34475dd1387a3f2c265e` |
| `tests/workflow_routing/grade_traces.py` | `31e46c4a375017586173fdca20f3051d88b1158e383c15bb944e37639d97afc4` |
| `tests/workflow_routing/run_live.py` | `4efc44e4be36605d3c88fc137eed34d28551fcd9d2125abe80273637afe1b954` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
