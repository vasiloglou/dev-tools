# Auto intake

## December 7, 2026

- Scope is the `python-command-reachability` milestone, phases 1–4 and close.
- Authorization source is the owner’s current chat instruction, `@dvtm:process-milestone python-command-reachability auto=true`. This delegates plan, spec, and close rulings within the named milestone.
- The independent review instrument is pending separate authorization. The proposed budget is one initial review and one repair round per required artifact, subject to convergence. Optional external reviews, maintenance, downstream runs and publication are outside the current intake.

## Readiness

The milestone branch was clean at `20e2451`. GitHub reported [predecessor PR #97](https://github.com/vasiloglou/dev-tools/pull/97) open at `6eb881efc77c4dc9ab91c48d9bfaa782fa67c332`, with no merge commit. Local `origin/main` at `4d75086` lacks the predecessor’s Phase 5 dispatch context suggestions. The evidence verifier and probe already expose their reusable snapshot and execution entry points. Compare the worker, probe, packaging and policy interfaces again at the merged revision.

| Phase | Dependencies | Spec and gate | Criteria and review record | Next action |
|---|---|---|---|---|
| 1 | Merged predecessor and plan gate | Draft spec, ruling pending | P1 pending | Independent plan review can proceed during the predecessor merge. Recheck integration before Phase 1. |
| 2 | Phase 1 and its scenario corpus | Pending | P2 pending | Use the accepted Phase 1 fixture and identities. |
| 3 | Phase 2 | Pending | P3 pending | Extend the accepted static model and fixture. |
| 4 | Phases 1–3 | Pending | P4 pending | Verify limit diagnostics and both evidence lanes before close. |

The plan gate needs the review opinion on the current plan bytes and a delegated ruling. The Phase 1 implementation gate also needs the recorded predecessor integration check and the approved Phase 1 spec and corpus.

## December 7, 2026 · Resume after the main merge

- The owner asked to merge main into this milestone branch and resume in auto mode. After fetching, the branch fast-forwarded from `20e2451` to `2259ecb99216901a1c59ac84271693e300780ce7`, the fetched `origin/main`. The predecessor merged in `462bc23`.
- The owner selected “Authorize Claude Opus reviews (Recommended)” for the plan, each phase diff and close through the project review helper. The limit is one initial and one repair round per required artifact, subject to convergence. Optional spec reviews and public posting remain outside the selected scope.
- The merged worker retains console resolution, dispatch suggestions and the declaration path. The probe and plugin build files match the planning baseline. The snapshot keeps its API and decodes Git symlink targets using the platform filesystem rules. The gate preserves the policy boundary and normalizes sync paths. Sync validates prior receipts. Static reachability also has a separate advisory safety mode. Carry these interfaces into the phase specs.
- The pre-merge packet was prepared locally and never launched. Its project-rules digest became stale at merge. It is retained in [pre-merge-plan-packet](pre-merge-plan-packet/BRIEF.md). The replacement packet is the initial plan review at the merged baseline.

## Merged-baseline controls

- `uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_plugins.py -q` exited 0 with 25 passed and 2 skipped.
- With GND revision `391db8dea8f0fd488d1e07fce7fae34d3579bb52` on PATH, `uv run --offline --no-project --python 3.11 --with pytest python -m pytest -p no:cacheprovider tests/test_reach_evidence.py tests/test_reach_gate.py tests/test_reachability.py -q -k 'dispatch_context or dispatch_suggestions or escaping_registration or registry_requires_both_premises or runtime or roots_and_file_dependencies'` exited 0 with 14 passed and 113 deselected. These are existing baseline controls.
- The initial Opus plan review launched on the merged baseline from [plan-r2](reviews/plan-r2/BRIEF.md). The plan ruling follows disposition of its findings.
