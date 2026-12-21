---
milestone: parallel-roadmap-phases
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-21
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q ../close248.uTPaFJsF/test_findings.py --tb=short"
    exit: 0
    output: "2 passed in 10.35s"
  - command: "git diff --exit-code dc38eb2eaa638ad9e77d238c16e04a4ff61d6c21 HEAD -- . ':(exclude).planning/milestones/parallel-roadmap-phases/**'"
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q ../close248.uTPaFJsF/test_boundary.py --tb=short"
    exit: 0
    output: "2 passed in 74.37s (0:01:14)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base origin/main"
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_preview"
    exit: 0
    output: "4 passed in 28.50s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k selected_phase"
    exit: 0
    output: "98 passed, 336 deselected in 282.82s (0:04:42)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k 'early_duckdb_preview or resume_journey'"
    exit: 0
    output: "4 passed, 430 deselected in 193.26s (0:03:13)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q 'tests/test_governed_completion.py::test_r1_merge_parents[inherited]' 'tests/test_governed_completion.py::test_r1_merge_parents[drop]' --tb=short"
    exit: 1
    output: "1 failed, 1 passed in 19.76s"
  - command: "cd ../close248.uTPaFJsF/base && uv run --no-project --python 3.11 --with pytest python -m pytest -q 'tests/test_governed_completion.py::test_r1_merge_parents[inherited]' --tb=short"
    exit: 1
    output: "1 failed in 36.57s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q ../close248.uTPaFJsF/test_inherited.py --tb=short"
    exit: 0
    output: "1 passed in 36.56s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q ../close248.uTPaFJsF/test_close.py --tb=short"
    exit: 0
    output: "1 passed in 82.62s (0:01:22)"
  - command: "RELEASE=\"$P\" uv run --no-project --python 3.11 --with pytest python -m pytest -q ../close248.uTPaFJsF/test_stop.py --tb=short"
    exit: 1
    output: "1 failed in 17.00s"
  - command: "RELEASE=\"$P\" uv run --no-project --python 3.11 --with pytest python -m pytest -q ../close248.uTPaFJsF/test_stop.py --tb=short"
    exit: 0
    output: "1 passed in 50.46s"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state \"$N/phase-2-REACH-START.json\" --summary"
    exit: 0
    output: "enforced cumulative: 15 obligations, 0 missing"
slow_cadence:
  command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
  trigger: "After each plugin rebuild and at close on beast-3"
  reason: "Verify generated delivery outside the first preview check"
evidence:
  - path: .planning/milestones/parallel-roadmap-phases/001-plan.md
    sha256: 7b664b68825e9d1134bad5784b5154ba0c438c39d4103d3aef0c884f5356ba32
  - path: .planning/milestones/parallel-roadmap-phases/002-phase-1.md
    sha256: d00e508a372ecf38c7ed8b6a812389ae9ffe706fb8e3025e2edce9018528bf04
  - path: .planning/milestones/parallel-roadmap-phases/003-phase-2.md
    sha256: a5ac37bdb074c1de484dc7b3d5101b0c89e3c2989ee03679aaf4aabfe1bd65cc
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/attestation.json
    sha256: 661b3f4a033aec93cd6dcef2e9e0dc96113ef1d1718f3a88e89d0309401b1667
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/README.md
    sha256: 03b63f86a8ea21e979820c068b4491463f36b2d8ac6704034aca78c389c2c629
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/base.txt
    sha256: 42172a13a9099719e2d6e2d0259dca2bbcfaf378162e80132d80492be5bd5110
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/events.json
    sha256: 2acdbf0d3dacbd57f8b1834e19a378a32cdd95ca452675c0590c74d2d27d41f5
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/findings.txt
    sha256: ef443f266ac28b054456f43aabe1b690f80f9790948ddaa0c221047d633966d2
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/first-recovery.txt
    sha256: 6bf81da7507caf06fa1a3373f71390694cd0d9bcc1ea122d936caaedd096c5bb
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/first-stop.txt
    sha256: d9966d1d2075a3a07738b2ebcec1e84327f82e1da3003ad9c7101ed69551b6ae
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/isolated.txt
    sha256: db5daa249e09b130b6ca4779885f366dbe8d545466905176bc1cb791f7e539fd
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/parents.txt
    sha256: 161c6212ddc13e44eb509b1ac7d78b06bb435be948bef8f5b4ddc0135328ddc5
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/prefix.txt
    sha256: 0ec221364b4a19ae50c37fada551ae3079d7cf9834beaa4629e1f4404b65fc9e
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/recovery.txt
    sha256: 5a66e51e60a1e2df2d94fee81725161a63897a88087b76da88e8235ff43e5d14
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/runs.json
    sha256: 14776c442ae51ce1751d536508e3adeedf9b4172a7b622e927b26be1c9eacd15
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/squash.txt
    sha256: 1d67ce35188ff81477013227476a0cdc472f25e526206aa91276644786167da5
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/stop.json
    sha256: 760d878661d8ece7f7af0cc8927abee215573bff1208580bd40874e5bd64ac38
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/test_close.py.txt
    sha256: e3c39e808ca60c73e5f89e7a5db2721ca8fb0dbb9db38782113e4d388226b080
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/test_findings.py.txt
    sha256: 2c772f349f713664d1167915cb3212e7cac4003cb810d1ad99eb52cce07e6f86
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/test_inherited.py.txt
    sha256: 7eb48f6e71f5790baa3077a6faa6f1b78252371a701ff0285198f45e0e7d3966
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/test_stop.py.txt
    sha256: f201e1d4211789ed4c05908db62d0c43714d5b7528b12dbd166a4c5f3e0a8c9e
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/probes/trace.txt
    sha256: f908e65c13a822d62ebde15cfbce7a0aea60539ab9b69897c05db99c7fcc8432
  - path: .planning/milestones/parallel-roadmap-phases/evidence/close/verification.json
    sha256: c8055c815303006fd61ee01d27446f1b2e63a2aa1a227cd1d03df36deffc10e9
  - path: .planning/milestones/parallel-roadmap-phases/notes/close-ruling.md
    sha256: 5d6c13fe39e3ad57afd56d15d28e6a1bd73023b8f81c5ac4cab8faec65b02810
  - path: .planning/milestones/parallel-roadmap-phases/notes/parallel-roadmap-phases-plan.md
    sha256: bde1c3bd43e3687da647b87128bdf0b5a1491a0879a1561a1746aaa67c617862
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/close-r1/BRIEF.md
    sha256: 63d82d5e0c2a1e7749a3979c905da8b6cd4bde3130dbdc2e65005ad468fc11ed
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/close-r1/FINDINGS.md
    sha256: 6ac76b31f49580ea5db271d8c461f3225d3d4dca5fe201fa75ffb0d43c49ad53
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/close-r1/brief.json
    sha256: 1ec2f2b0f21d157482df53414e5b033f2761a1d0ace6395a8b5d24a6b1f42385
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/close-r1/review.md
    sha256: 41a5421556d5594ece74d5169f51e6edd0063add018e09b4b0f15eccb1df1dcd
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/close-r1/run.json
    sha256: 748e18e422bbfc15e6f9d7aed68ed3756b2dae8d947dbabf0b56f5c9c21ec3ee
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/close-r2/BRIEF.md
    sha256: e4bca6a4a753132553f6ab8e4badc4f089d82e592ba837d4663e737204a6f71e
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/close-r2/FINDINGS.md
    sha256: 722554d4677f88faed7605ae98cda6796f96d18aa34e8529e623193cd9d04002
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/close-r2/brief.json
    sha256: 5d97424b6018690d2c5984d34f0df2ee3906758e36df7bbd205d33155d2f12cc
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/close-r2/review.md
    sha256: 8c3854a0e63b96b0db21bb354d0d79f1857d8d05063481dc82f44a6d258a285e
  - path: .planning/milestones/parallel-roadmap-phases/notes/reviews/close-r2/run.json
    sha256: b3f0dd46933a031d4ae86d655f43c05c5655f47f0e317dd670a319d14d60df65
---

# Claim

Local close of [#248](https://github.com/vasiloglou/dev-tools/issues/248) covers two phases. The [approved plan](001-plan.md) led to the [read-only preview](002-phase-1.md) and [dispatch and recovery](003-phase-2.md). The [owner’s accepted limits](evidence/close/probes/README.md) narrow G2 and G3 for local close. The dispatcher fills the slot freed by 17.2 while other work is active. It admits 17.6 after all five predecessors have verified outputs.

## Gate output (verbatim)

The header records command summaries and exits from beast-3. P and RELEASE identify the isolated dvtm 0.2.103 installation, N the milestone notes. The four preview cases also occur within the selected-phase group.

~~~text
4 passed in 28.50s
98 passed, 336 deselected in 282.82s (0:04:42)
4 passed, 430 deselected in 193.26s (0:03:13)
enforced cumulative: 15 obligations, 0 missing
enforced local: 10 obligations, 0 missing
~~~

## Dispatch evidence

Four slots, six agent identities and six linked worktrees. A plus marks a launch and a minus marks settlement and release.

~~~text
+17.1 +17.2 +17.4 +17.5 -17.2 +17.3 -17.3 -17.1 -17.4 -17.5 +17.6 -17.6
~~~

| Phase | Start | Tested | Accepted merge | Verified inputs |
|---|---|---|---|---|
| 17.2 | be6e4476714a | 0b5f1f34bf4c | fc56aef401d9 | 16.5 |
| 17.3 | fc56aef401d9 | 335c6bb5ae0c | fef5312f5bf5 | 17.2 |
| 17.1 | be6e4476714a | 215bdae107fe | 65b94254c7c2 | 16.5 |
| 17.4 | be6e4476714a | 5824072fdef2 | adad1c6805fa | 16.5 |
| 17.5 | be6e4476714a | 30647f522559 | 664df5cf2616 | 16.5 |
| 17.6 | 664df5cf2616 | ff9ad49a2a4c | 1111c2b9e7ab | 17.1, 17.2, 17.3, 17.4, 17.5 |

Full fixture revision IDs and observed restart results are in the [question sweep](evidence/close/verification.json). The [scripts, traces and diagnostic outputs](evidence/close/probes/README.md) cover disposable Git repositories. The evidence records at 8b56980d carry the gate results from dc38eb2e. A comparison on beast-3 verified identical inputs outside the milestone folder and original scripts and traces byte for byte. The fixture checked five individual products and then all six together once. The protected comparison for 17.3 included 17.2. The protected comparison for 17.6 included all five earlier products. Each phase-only comparison contained just its own product.

When 17.2 stopped with settlement uncertain, 17.1, 17.4 and 17.5 finished. The old reader saw the active and held rows. After the host confirmed settlement, resume accepted 17.2, 17.3 and 17.6 without duplicating launches. In the uninterrupted example, replacing the proof for 17.2 after completion held 17.2, 17.3 and 17.6 across restart. The integration ref stayed unchanged.

## Four hardening items

The [Phase 2 ledger](notes/reviews/phase-2-r1/FINDINGS.md) supplies the original reproducers. Close changes no product code.

| Item | Handling and remaining limit |
|---|---|
| F1 · External edit | Preserve the exclusive pin. The prior writer must be an ancestor and its Git entries must match. Restoring bytes alone after a squash cannot repair missing ancestry. Phase mode has no automatic replacement path. Restore verified content or wait for an authorized successor. |
| F2 · Missing candidate | Keep the reservation until the host reconciles the attempt, tips and settled charge. A definite negative verification of a prepared candidate releases shared paths after the lock and tip checks. A missing candidate alone proves nothing about effects. |
| F3 · Stale status | Accepted residual for the dev-tools maintainer. Bound status and takeover both report exit 1 on stale observation. Refresh the authenticated observation and query status again. Status cannot authorize a release or takeover. |
| F4 · Callable proxy | Expose saved_run directly on the adapter. The recovery probe verified an explicit partial after refreshing status. A partial supplied only by dynamic lookup remains unsupported. |

## Residuals and ownership

The dev-tools maintainer owns the four residuals in the [sweep](evidence/close/verification.json). The [follow-up table](evidence/close/probes/README.md) names the checks due before stage-level restart or rewritten histories are supported and at the next changes to status reporting and the governed merge fixture. A stopped worker with a partial commit stays held. Completion recovery does not demonstrate mid-phase continuation. The unmodified positive governed merge control exited 1 before completing its assertions.

## Independent review and ruling

The [first review](notes/reviews/close-r1/review.md) requested changes. I retained the missing scripts and outputs, reproduced the stopped-prefix and ancestry limits and assigned the original merge fixture failure. The [first ledger](notes/reviews/close-r1/FINDINGS.md) records each disposition. The [final independent check](notes/reviews/close-r2/review.md) approved the corrected scope. The [final ledger](notes/reviews/close-r2/FINDINGS.md) binds three follow-ups. A held 17.6 did not start on either of two resumes after replacement of the 17.2 proof. A negative host replay with decision, requirement and catalog paths reserved prevented publication. The maintainer must verify actual conflict detection and catalog regeneration before live use. Parity against fd0f2b66 and the strict index exited 0. Recheck both on the integrated tree before a PR.

Owner ruling on 2026-12-21 in the development conversation, retained in the [close ruling](notes/close-ruling.md).

> I approve the local milestone close with the four recorded limits. Commit it locally and finish.

## Refactoring review

The close exercised the shared coordinate loop and reservation book through existing fixtures. The phase adapter already separates Git settlement from scheduling. No product edits or additional dispatch path were needed at close.

## Refuted premises

The inherited merge test assumes that product/feature.py is outside component checks. The staged check refused that path with ambiguous_scope on the candidate. The unchanged inherited test failed at the same assertion on base 016de540. A disposable copy changed only the added path to product/tests/feature.py to keep it outside the component census. The positive merge assertions then exited 0. The original dropped-evidence control also exited 0. The unchanged inherited test remains a separate fixture issue for the dev-tools maintainer.

The first takeover probe imported milestone_execution.py directly and failed because its companion globals were absent. Loading it through the installed Milestone.companion supplied the required context. No change to the dispatcher was needed.

## Boundary

Both plugins have offline preview and controlled execution evidence. The controlled host supplies authenticated observations, decisions, candidate generation, catalog reconciliation and replay. These examples exercise Git integration and synthetic regression checks. They establish no live deployment, speedup or external authority. No full dev-tools suite, release, push, PR, merge to main or GitHub issue closure occurred.

## Open questions

None.
