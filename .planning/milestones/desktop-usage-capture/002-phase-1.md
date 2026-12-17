---
milestone: desktop-usage-capture
station: phase-1
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-15
gates:
  - command: "install.py --phase-readiness --root . --target origin/main"
    exit: 0
    output: "{\"hook\": {\"state\": \"managed\", \"detail\": \"active\", \"fix\": \"\"}, \"checks\": {\"index\": {\"configured\": true, \"installed\": true}, \"project_rules\": {\"configured\": false, \"installed\": true}}, \"reachability\": {\"state\": \"enabled\", \"source\": \"31a88c748421527cfab973edaedd1bf3bc7d737a\", \"detail\": \"reachability: enabled in 31a88c748421527cfab973edaedd1bf3bc7d737a\"}}"
  - command: "reach_gate.py begin --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-1-REACH-START.json"
    exit: 0
    output: "{\"base\": \"31a88c748421527cfab973edaedd1bf3bc7d737a\", \"start\": \"290f00beb827e3a6f610ecff58c24f9f46983691\", \"target\": \"origin/main\", \"target_sha\": \"31a88c748421527cfab973edaedd1bf3bc7d737a\", \"version\": 1}"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_desktop_usage_status -q"
    exit: 1
    output: "2 failed in 6.44s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_desktop_usage_status -q"
    exit: 0
    output: "2 passed in 9.75s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 5 --dist load tests/test_tools.py tests/test_plugin_parity.py -k 'desktop_usage or parity_capture_status or verified_native_roadmap' -q --tb=short"
    exit: 0
    output: "42 passed in 41.85s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 --dist load tests/test_usage_capture.py tests/test_governed_completion.py -q --tb=short"
    exit: 0
    output: "216 passed in 92.38s"
  - command: "python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=aea9b1d0c11ab1d7d96336c312e2a084155ca7f53af8ec35d0b35685c8faf5bc"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-1-REACH-START.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close on beast-3
  reason: one full matrix at close
evidence:
  - path: .planning/milestones/desktop-usage-capture/001-plan.md
    sha256: a61d302eb03f4245ac5076a0290079e05781f088b3dffa1580975299e256efd0
  - path: .planning/milestones/desktop-usage-capture/notes/desktop-usage-capture-plan.md
    sha256: 941546569572ac8ee6031695579b45843a94e78b5b58f8dc3411c0267fcfb932
  - path: .planning/milestones/desktop-usage-capture/notes/auto-intake.md
    sha256: 7dfcaa1732bed546e7c35a6a6b213338f4f60947b63392a7fa1bd60a497b8cc6
  - path: .planning/milestones/desktop-usage-capture/notes/phase-1-REACH-START.json
    sha256: 0d53ed8757b2d86fa552f5e9682cb9d4e99ab967de076e9181a60184e166db3f
  - path: .planning/milestones/desktop-usage-capture/notes/phase-1-gate.md
    sha256: 8eaf814a1a031d064fd8365c72a5b876cd2ac3e3f980cb2286338bf5d1af5583
  - path: .planning/milestones/desktop-usage-capture/notes/phase-1-readiness.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/desktop-usage-capture/notes/phase-1-spec.md
    sha256: f4ba83a2e1bcb40458702d7fd375581dd27086d16b192237d5d7789c8f62c5af
  - path: .planning/milestones/desktop-usage-capture/evidence/phase-1/capture.json
    sha256: 6718abeacece6b589fe6fd2db000b6e62424c45d6cf5356951439c7dd458de25
  - path: .planning/milestones/desktop-usage-capture/evidence/phase-1/cost.json
    sha256: 692e782aaade548df403b796ac2295a0185271fef0a0f63d8316b84dc8deb0c3
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-1-r1/BRIEF.md
    sha256: b027b82ef73fa8c0ed29f184860057dfb6621882b197a2310365ff3d1c6b9322
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: e5a50e223bfbb12a4668a446b2fb888903ca1944f87b57afc7588eee010a0f85
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-1-r1/brief.json
    sha256: 10b40fa0ccce32be85db105988f78a75d5652c19373c6ebb309684a1cb574353
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-1-r1/diff.patch
    sha256: ff8492b3e11547a4f1a73522b4890946a2f77a5eee7b6d21f06355a4a0686c06
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-1-r1/review.md
    sha256: 44d6e5fc1b15b523c6b5b813d461bbccb20bdf6e50ba75855c8d256cfaae7763
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-1-r1/run.json
    sha256: 6f627cdf27a20014614e87c2b48638f24230cb772a0e82470a45cdf0df536572
  - path: .planning/milestones/desktop-usage-capture/notes/phase-1-corpus/README.md
    sha256: fe07cefe10840016405cdc934cfe387cbcdd59d5bc41c1cc5b20026525a7a1e6
  - path: .planning/milestones/desktop-usage-capture/notes/phase-1-corpus/expected.md
    sha256: 589c7207388ebfe4ad90365de12dd43840276fef09d273b9fb0594a09ca24092
---

# Claim

ENTRY demonstrates optional unbound capture alongside an active Git hook in both installations. The first red result fell within the 45 minute budget. The same example exited 0 about eight minutes after entry. The expanded matrix covers selected, invalid, deleted, governed and synced inputs, stale entry and child-only completion. Checks ran on beast-3. Initial readiness refused an invalid worktree-local hooks path. Removed that broken override and verified active managed checks. The first staged check called for seven catalog descriptions. After updating them the commit exited 0. The source estimate includes 291 component catalog lines outside the original policy estimate. No phase scope change.

## Gate output (verbatim)

    install.py --phase-readiness --root . --target origin/main
    {"hook": {"state": "managed", "detail": "active", "fix": ""}, "checks": {"index": {"configured": true, "installed": true}, "project_rules": {"configured": false, "installed": true}}, "reachability": {"state": "enabled", "source": "31a88c748421527cfab973edaedd1bf3bc7d737a", "detail": "reachability: enabled in 31a88c748421527cfab973edaedd1bf3bc7d737a"}}

    reach_gate.py begin --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-1-REACH-START.json
    {"base": "31a88c748421527cfab973edaedd1bf3bc7d737a", "start": "290f00beb827e3a6f610ecff58c24f9f46983691", "target": "origin/main", "target_sha": "31a88c748421527cfab973edaedd1bf3bc7d737a", "version": 1}

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_desktop_usage_status -q
    2 failed in 6.44s

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_desktop_usage_status -q
    2 passed in 9.75s

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 5 --dist load tests/test_tools.py tests/test_plugin_parity.py -k 'desktop_usage or parity_capture_status or verified_native_roadmap' -q --tb=short
    42 passed in 41.85s

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 --dist load tests/test_usage_capture.py tests/test_governed_completion.py -q --tb=short
    216 passed in 92.38s

    python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict


    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=aea9b1d0c11ab1d7d96336c312e2a084155ca7f53af8ec35d0b35685c8faf5bc

    reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-1-REACH-START.json --summary
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

## Driver evidence and review

The authorized dvtm 0.2.45 controller checked fresh entry and matching measured completion outside the worktree. The redacted capture evidence lists the driver attempts. The owner delegated the spec gate with auto=true. One reviewer is one reviewer. Claude Code was quota limited. Gemini via agy requested changes on 65baedbf. Static review had limited unchanged context. See phase-1-r1 for the verbatim findings, one repair after review, two deferred items and one rejected premise.

## Measured cost

The [path breakdown](evidence/phase-1/cost.json) compares 811c6d48cf930336d410d2c8148c80be66398ac5 to 2d87a8c092089c1f4f2b06ef3219eb6b7248bc3e. Original and applied spec digests are f4ba83a2e1bcb40458702d7fd375581dd27086d16b192237d5d7789c8f62c5af and f4ba83a2e1bcb40458702d7fd375581dd27086d16b192237d5d7789c8f62c5af. See the approvals there for the frozen revision.

| Category | Original | Applied | Added | Ratio |
|---|---|---|---|---|
| source | [75, 260] | [75, 260] | 433 | 1.6653846153846155 |
| tests | [65, 300] | [65, 300] | 169 | 0.5633333333333334 |
| fixtures | [0, 65] | [0, 65] | 6 | 0.09230769230769231 |
| generated | [150, 6500] | [150, 6500] | 412 | 0.06338461538461539 |

## Boundary

Git and usage readiness are independent. This does not qualify native events or recover the two earlier helpers. No change to which exception syntax the governed verifier accepts.

## Open questions

Should parity itself repeat the paired required cases?
Should governed exceptions accept escaped separators in decision cells?

## Refactoring review

Reuse roadmap_selection at entry with explicit completion mode. Share roadmap_exception between governed entry and completion. Keep roadmap_capture separate from final proof checks. The digest update in check_behavior shares no behavior with ignored_inventory. No new module or second live verifier.
