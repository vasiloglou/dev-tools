---
milestone: dependency-exposure
station: phase-1
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-13
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: numbered close merged into main
  reason: project close CI matrix
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_exposure.py -q"
    exit: 0
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation -q"
    exit: 0
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
  - command: "python3 INSTALL/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/dependency-exposure/notes/phase-1/reach-start.json --output .planning/milestones/dependency-exposure/notes/phase-1/reach.json"
    exit: 0
  - command: "python3 plugins/dvtm/skills/components/scripts/components_index.py changed --base f1b498de --strict"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/coders_tool.py check --base f1b498de --pending PRIVATE_MESSAGE"
    exit: 0
  - command: "python3 INSTALL/skills/commit-checks/scripts/install.py --phase-readiness --root . --target origin/main"
    exit: 0
  - command: "python3 INSTALL/skills/commit-checks/scripts/reach_gate.py begin --target origin/main --state .planning/milestones/dependency-exposure/notes/phase-1/reach-start.json"
    exit: 0
  - command: "python3 INSTALL/skills/process-phase/scripts/review_tool.py run .planning/milestones/dependency-exposure/notes/reviews/phase-1-r1 --reviewer claude --wait"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py arm --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1 --harness codex --session REDACTED"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py arm --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1 --harness codex --session REDACTED"
    exit: 0
  - command: "python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
evidence:
  - path: docs/dependency-exposure.html
    sha256: 3a7a25d3a0a2683210810015bab74970c065e1b4a0ff9ec3156e32a48aeb5a09
  - path: docs/index.html
    sha256: 0249adb8f3275df4b8d1eda32a79ab4b3245e505f42bb45082ad18d03595643b
  - path: examples/dependency-exposure/README.md
    sha256: eb45b3b52d5de74221dc16a3c12b80ea23e5ca0ae760b088f2aa7fcd814ac4b5
  - path: examples/dependency-exposure/round_trip.py
    sha256: b59c6231719478eb045130109fb78dc455e80233dc6af6b41eddb94fe2b9838d
  - path: tests/test_dependency_exposure.py
    sha256: 1dddccc3baf6afdbadd9fff646ca69a876530d541bd4475139d19556d5847623
  - path: .planning/milestones/dependency-exposure/notes/phase-1-spec.md
    sha256: ea24500fb5013b00b82b1cf4eb7a577f935a8d6488b781d44cbe5610a90d04df
  - path: .planning/milestones/dependency-exposure/notes/phase-1-ruling.md
    sha256: 68b066947f2133f03c310a02367501ade2c194b019d54a064c6e9400440f0fbf
  - path: .planning/milestones/dependency-exposure/notes/phase-1/layout-1280.png
    sha256: a652949b047666ef6554baef5568bfea5253389d2246ed26792438f5ef18e638
  - path: .planning/milestones/dependency-exposure/notes/phase-1/layout-375.png
    sha256: c3e65264c97eac8b8e9ce14dd37871a376f90f980ef782fc351fa5a88168f3a1
  - path: .planning/milestones/dependency-exposure/notes/phase-1/layout.json
    sha256: 2285e107158a189ecff0e01ca542e0592a114b7f87352ec71000efdf080fa380
  - path: .planning/milestones/dependency-exposure/notes/phase-1/layout.md
    sha256: b561ef93042fe786097b6cfaef694e9bf251daff4b131798ab862302c01f573e
  - path: .planning/milestones/dependency-exposure/notes/phase-1/measurements.json
    sha256: df0f2fb212826a86e64555e13cb91ad552388b2c00247b67c08facacfe7a3383
  - path: .planning/milestones/dependency-exposure/notes/phase-1/reach-start.json
    sha256: 2630d96d2851d19f173669feb2d11b994b45fb89d1bd089057b66a1908dc6e94
  - path: .planning/milestones/dependency-exposure/notes/phase-1/reach.json
    sha256: 988f539a55b3b60b54b912bb1de8058491b7c95266cb3f0ff6dd1ea0deac8f26
  - path: .planning/milestones/dependency-exposure/notes/phase-1/readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 84f3860a7b7d6a0f5e69635dc409aa572fa082e03fe9997f570be4075019fb9a
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-1-r1/brief.json
    sha256: 77d921de77cb14b3c89407562ba7863a830617f3e98e925a105b6ecc55a59fee
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-1-r1/review.md
    sha256: 54417e2289557b840c74a0918958a07ad4c08ecb89213e5ecc6be79e11458d95
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-1-r1/run.json
    sha256: ee49ec5a1395b201f3364d31916ad4f2bb62cc2820054a8ba4b86187db557e3b
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 8b8dd34d0c70f80fab3b0d36cc326ebcec49e131359dbda1a2201f00233e25e5
  - path: .planning/milestones/dependency-exposure/notes/reviews/phase-1-r1/diff.patch
    sha256: b0227b50313e9f9205e27cf738855e170d82ccf343b51c88c852eb5dbf3b0c44
---

# The bookshop exposes a dependency and a separate reader failure

## What shipped

Before diff review the phase 1 focused suite exited 0 on 17 tests. Independent parsed plan evidence ties the translation to the catalog directory through a declared read and an existing import. The covers plan is unrelated. There are six possible directions. The later helper import occurs only in the repair. In wave two the original writer has no peer, so a pair score cannot measure the missing reader.

- Frozen synthetic inputs, parser controls and answer key at bf83a17f. The 577 lines include the manifest, separate snapshots and expected outcomes. The larger fixture keeps the revisions independently replayable.
- Regression controls at 6d6a0660. The initial G1 exited 1 with 13 failures and four successes before implementation. The 288 test lines include relocation and offline controls.
- At 7eff1962, round_trip.py (78 lines) exercises the same reader within each schema. The original accepts the base payload and refuses either addition with exit 1. The revised reader accepts both and still refuses an unrelated key. The 160-line walkthrough and 85-line README include runnable commands. The index links to the walkthrough.
- [Browser observations](notes/phase-1/layout.md) cover both viewports, disclosures and text alternatives. No page overflow was observed. G2, G3 and G4 exited 0. The component comparison found no changed indexed entry to reread. The example leaves package exports unchanged.

## Independent review

[Fable 5.2 high](notes/reviews/phase-1-r1/review.md) approved the diff after checking its eight hashes, all ten reader combinations, working controls, isolated readers and relocated sync, G1–G4 and range checks. It challenged the breadth of the page checks. I reproduced the six findings against 7eff1962, including a broken link and a false exit label that escaped G1, a legal HTML entity that broke it, and a failed write that exited 1. [Dispositions](notes/reviews/phase-1-r1/FINDINGS.md) bind the repairs. The revision below has focused local verification only. The reviewer did not operate a browser or test hosted Pages. The browser evidence is separate. Project rules were unconfigured and the optional phase branch checker was absent. Both component checks ran.

Repair 41f8e436 distinguishes write failures (exit 3), documents the abbreviation convention and exercises page mutations. After the repairs G1 exited 0 on 28 tests. No approved key changed. Both measured turns completed with no reported trace issues.

## Refactoring review

None needed. The one short example separates the writer, validator and command boundary. Tests intentionally derive parser and AST evidence independently. Sharing the oracle with a later analyzer would weaken the controls. No product dispatch code changed and no structural work is deferred.

## Boundary

This is one synthetic demonstration. It establishes neither a model accuracy rate nor the time saved from a real intervention. The browser observations cover two widths in one engine. The import witnesses concern the snapshots only. There is no live trial, admission, tag or publication. For this diff, one reviewer is one reviewer. The review covers the submitted bytes alone.

## Open questions

The deterministic preview, candidate attribution and blinded scoring remain assigned to phases 2, 3 and 4 respectively. The project owner retains the prospective decision.

## Review coverage at the record

The review runner exited 0. I verified all original brief hashes against the retained patch and commit `7eff1962`. The separate coverage report (`review_tool.py status .planning/milestones/dependency-exposure/notes/reviews/phase-1-r1 --format json`) exited 1. The ledger has no validation problems. The following current files changed after review and carry no independent opinion on the new bytes.

- `.planning/milestones/dependency-exposure/notes/phase-1-spec.md`
- `docs/index.html`
- `examples/dependency-exposure/README.md`
- `examples/dependency-exposure/round_trip.py`
- `tests/test_dependency_exposure.py`



## Measurement and command scope

The attached measurement summary retains observed counters and coverage issues for 2 completed driver turn(s). INSTALL denotes the released dvtm 0.2.14 plugin, python3 the selected supported interpreter and PRIVATE the private journal. Session and run IDs stay private. Detailed local outputs identified only by hash are outside Git and checkable only with the retained originals. The pending check precedes staging this record. The coordinator checks the resulting commit separately.

## Gate output (verbatim)

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_exposure.py -q
    WARN `--no-project` was provided, but no project was found
    ............................                                             [100%]
    28 passed in 7.24s
    exited 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_disk_cleanup.py::test_t83_every_page_has_the_same_navigation -q
    WARN `--no-project` was provided, but no project was found
    .                                                                        [100%]
    1 passed in 0.09s
    exited 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exited 0

    python3 INSTALL/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/dependency-exposure/notes/phase-1/reach-start.json --output .planning/milestones/dependency-exposure/notes/phase-1/reach.json
    {"cumulative": {"diagnostic": null, "errors": [], "missing": [], "obligations": [], "ok": true, "policy_proofs": [], "version": 1}, "evidence_ok": true, "head": "41f8e436eb2d27d8701a1d196a71e56984a7272a", "head_ref": "refs/devtools/reach-report/8dec71e891847ac020e98ffe08a4592a7901edf38c960fbb8e86821ae4af5620", "head_tree": "7b3d29fa53ccca5cc7232bde25321c205e20bf61", "local": {"covered_by": "cumulative", "ok": true}, "local_base": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "merge_base": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "ok": true, "phase_start": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "policy_change": false, "status": "enforced", "target": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516"}
    exited 0

    python3 plugins/dvtm/skills/components/scripts/components_index.py changed --base f1b498de --strict
    search rules: no new findings
    changed against f1b498de (f1b498d): 66 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    python3 INSTALL/skills/coders/scripts/coders_tool.py check --base f1b498de --pending PRIVATE_MESSAGE
    check: 4 commit(s) checked after f1b498de, 0 refused
    exited 0

    python3 INSTALL/skills/commit-checks/scripts/install.py --phase-readiness --root . --target origin/main
    {"hook": {"state": "managed", "detail": "active", "fix": ""}, "checks": {"index": {"configured": true, "installed": true}, "project_rules": {"configured": false, "installed": true}}, "reachability": {"state": "enabled", "source": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "detail": "reachability: enabled in f1b498de7c8d80d83f45ecbb13eaf9a70c10c516"}}
    exited 0

    python3 INSTALL/skills/commit-checks/scripts/reach_gate.py begin --target origin/main --state .planning/milestones/dependency-exposure/notes/phase-1/reach-start.json
    {"base": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "start": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "target": "origin/main", "target_sha": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "version": 1}
    exited 0

    python3 INSTALL/skills/process-phase/scripts/review_tool.py run .planning/milestones/dependency-exposure/notes/reviews/phase-1-r1 --reviewer claude --wait
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py arm --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1 --harness codex --session REDACTED
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1 --harness codex --session REDACTED --completed REDACTED
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py arm --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1 --harness codex --session REDACTED
    exited 0

    python3 INSTALL/skills/coders/scripts/usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone dependency-exposure --phase phase-1 --harness codex --session REDACTED --completed REDACTED
    exited 0
