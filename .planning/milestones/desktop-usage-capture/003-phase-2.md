---
milestone: desktop-usage-capture
station: phase-2
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-2
date: 2026-12-15
gates:
  - command: "install.py --phase-readiness --root . --target origin/main"
    exit: 0
    output: "{\"hook\": {\"state\": \"managed\", \"detail\": \"active\", \"fix\": \"\"}, \"checks\": {\"index\": {\"configured\": true, \"installed\": true}, \"project_rules\": {\"configured\": false, \"installed\": true}}, \"reachability\": {\"state\": \"enabled\", \"source\": \"31a88c748421527cfab973edaedd1bf3bc7d737a\", \"detail\": \"reachability: enabled in 31a88c748421527cfab973edaedd1bf3bc7d737a\"}}"
  - command: "reach_gate.py begin --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-2-REACH-START.json"
    exit: 0
    output: "{\"base\": \"31a88c748421527cfab973edaedd1bf3bc7d737a\", \"start\": \"4f556eccb9926fe20a85ed0df6beb8c8a0176fc9\", \"target\": \"origin/main\", \"target_sha\": \"31a88c748421527cfab973edaedd1bf3bc7d737a\", \"version\": 1}"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 --dist load tests/test_usage_progress.py -k desktop_route -q --tb=short"
    exit: 1
    output: "2 failed, 10 passed in 6.26s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 2 --dist load tests/test_usage_progress.py -k desktop_route_guide -q --tb=short"
    exit: 1
    output: "2 failed in 0.86s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 --dist load tests/test_usage_progress.py tests/test_usage_controller.py tests/test_usage_journey.py -q --tb=short"
    exit: 0
    output: "361 passed in 85.50s (0:01:25)"
  - command: "PYTHONPATH=\"$PWD/tests\" uv run --no-project --python 3.11 --with pytest python -m pytest ../test_route_example.py -q --tb=short"
    exit: 0
    output: "2 passed in 6.99s"
  - command: "python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=a36fa022191506db432834aeebecf70010849224755e6a9ed383e4a0196c7e64"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-2-REACH-START.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 7 --dist load tests/test_usage_progress.py tests/test_usage_controller.py tests/test_usage_journey.py -q --tb=short"
    exit: 0
    output: "363 passed in 82.47s (0:01:22)"
  - command: "python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=db353590ccad9bbe916dd883bb9e6f00185b1a124adb69ebe9214654442ee8c4"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-2-REACH-START.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "plugins/dvtm/skills/components/scripts/components_index.py changed --base 2f04b8a2 --strict"
    exit: 0
    output: "search rules: no new findings\ncapability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.\nchanged against 2f04b8a2 (2f04b8a): 28 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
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
  - path: .planning/milestones/desktop-usage-capture/notes/phase-2-REACH-START.json
    sha256: 303d44cdebb38bd4a0568647372d315ab557a22572b0fd0c096da61c9feb7e20
  - path: .planning/milestones/desktop-usage-capture/notes/phase-2-gate.md
    sha256: 6f8a55c0d15150805b762d5d059690434e465f050eb23424042d087a41f8fc08
  - path: .planning/milestones/desktop-usage-capture/notes/phase-2-readiness.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/desktop-usage-capture/notes/phase-2-spec.md
    sha256: b8f65564d2cd12ea4f29e380bde79f0d873c7a8a865cdb83b981a1c1b144973c
  - path: .planning/milestones/desktop-usage-capture/evidence/phase-2/capture.json
    sha256: d80d75ed33b060520e6bf27586332a9ea687c6166a788bdf62c5d6516895cd53
  - path: .planning/milestones/desktop-usage-capture/evidence/phase-2/cost.json
    sha256: 48721ba41f93f864a3650ec1a99c88aa8c1b849433ff0313daf048bdd119ee92
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-2-r1/BRIEF.md
    sha256: 4c202412dc3058753546b68d29bd171842aacdc2af131999ada504180ba73497
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-2-r1/FINDINGS.md
    sha256: 4240a3587618768026debc6e9ce50f15d1df780f26c041495b4e2c4ffd3071d2
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-2-r1/brief.json
    sha256: 5620a588296cee606a2a370d5a61a3ed380735229027af97634f79a8e59a3b83
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-2-r1/diff.patch
    sha256: 031d7a790d355d5069a7a15183e6d5071b96c45f2c4b82c4eaa8b85d89d5f7bb
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-2-r1/review.md
    sha256: e1da7830361b6b6c2bb4e37d828b43679d9b70b0a7cfceb01dce8fa19b18f367
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-2-r1/run.json
    sha256: 3c710eada48ab6826117b5966a4547a4a666e22a421c7188351e8d7a686e113e
  - path: .planning/milestones/desktop-usage-capture/notes/phase-2-corpus/README.md
    sha256: 2fb4bcd35c03fbe48029d73850c083a775999a5bc04313af17e6e692c99a6b60
  - path: .planning/milestones/desktop-usage-capture/notes/phase-2-corpus/expected.md
    sha256: a629d70ac2baf69889738beedf3784c2f565774500def103f55da79c82d7602a
---

# Claim

ROUTE uses the approved one-phase selection in both installed plugins with synthetic peers. Qualification wrote nothing. Entry preceded a scoped edit and matching completion. Missing qualification, provider mismatch and revoked authority prevented edits. Declined optional work launched nothing. The controller and progress suites exercised budgets, interruptions, producer overlap and resumed authority. The first run exposed the missing instructions in both packages. The second identified that the dispatcher was being checked instead of the installed roadmap guide. The final run includes the executable guide example, replacing the temporary external smoke test. The source links and four public support tables now agree.

## Gate output (verbatim)

    install.py --phase-readiness --root . --target origin/main
    {"hook": {"state": "managed", "detail": "active", "fix": ""}, "checks": {"index": {"configured": true, "installed": true}, "project_rules": {"configured": false, "installed": true}}, "reachability": {"state": "enabled", "source": "31a88c748421527cfab973edaedd1bf3bc7d737a", "detail": "reachability: enabled in 31a88c748421527cfab973edaedd1bf3bc7d737a"}}

    reach_gate.py begin --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-2-REACH-START.json
    {"base": "31a88c748421527cfab973edaedd1bf3bc7d737a", "start": "4f556eccb9926fe20a85ed0df6beb8c8a0176fc9", "target": "origin/main", "target_sha": "31a88c748421527cfab973edaedd1bf3bc7d737a", "version": 1}

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 --dist load tests/test_usage_progress.py -k desktop_route -q --tb=short
    2 failed, 10 passed in 6.26s

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 2 --dist load tests/test_usage_progress.py -k desktop_route_guide -q --tb=short
    2 failed in 0.86s

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 --dist load tests/test_usage_progress.py tests/test_usage_controller.py tests/test_usage_journey.py -q --tb=short
    361 passed in 85.50s (0:01:25)

    PYTHONPATH="$PWD/tests" uv run --no-project --python 3.11 --with pytest python -m pytest ../test_route_example.py -q --tb=short
    2 passed in 6.99s

    python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict


    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=a36fa022191506db432834aeebecf70010849224755e6a9ed383e4a0196c7e64

    reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-2-REACH-START.json --summary
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 7 --dist load tests/test_usage_progress.py tests/test_usage_controller.py tests/test_usage_journey.py -q --tb=short
    363 passed in 82.47s (0:01:22)

    python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict


    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=db353590ccad9bbe916dd883bb9e6f00185b1a124adb69ebe9214654442ee8c4

    reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-2-REACH-START.json --summary
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

    plugins/dvtm/skills/components/scripts/components_index.py changed --base 2f04b8a2 --strict
    search rules: no new findings
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against 2f04b8a2 (2f04b8a): 28 file(s) differ; 0 to fix, 0 warning(s), 0 to reread

## Driver evidence and review

The authorized dvtm 0.2.45 controller checked fresh entry and matching measured completion outside the worktree. The redacted capture evidence lists the driver attempts. The owner delegated the spec gate with auto=true. The private usage_capture.check_phase replays exited 0 for each completed attempt with observed evidence and no trace issues. This is one independent reviewer. Gemini via agy reviewed f2959b7a with limited unchanged context. The two hardening findings reproduced. Both were fixed in 68f72a11 after review. The gates below include the repaired files.

## Measured cost

The [path breakdown](evidence/phase-2/cost.json) compares 2f04b8a2f77d4400eeac3e185abde99a57799bfc to 68f72a11ad0e9fe761759c73a038a53363e29d83. Original and applied spec digests are b8f65564d2cd12ea4f29e380bde79f0d873c7a8a865cdb83b981a1c1b144973c and b8f65564d2cd12ea4f29e380bde79f0d873c7a8a865cdb83b981a1c1b144973c. See the approvals there for the frozen revision.

| Category | Original | Applied | Added | Ratio |
|---|---|---|---|---|
| source | [35, 400] | [35, 400] | 62 | 0.155 |
| tests | [40, 230] | [40, 230] | 146 | 0.6347826086956522 |
| fixtures | [0, 70] | [0, 70] | 4 | 0.05714285714285714 |
| generated | [65, 4000] | [65, 4000] | 88 | 0.022 |

## Boundary

The trusted supervisor must supply current authorization and real workflow operations. Desktop's native delivery remains unverified. The measured implementation here used the authorized released single-turn adapter. During replay I placed a temporary snapshot beside the controller ledger. The next drive exited 1 with “Inspect private controller state.” before reservation or launch. Removing only my replay files restored admission. Keep snapshots private outside that directory in phase 3. No owner settings changed.

## Open questions

None.

## Refactoring review

None needed. The new installed fixture reuses the peer and Supervisor and exercises the existing drive and advance interfaces. The digest change in check_behavior has no reuse opportunity in ignored_inventory. Reread plugins.parity, plugins.release and subsystem.release for the refreshed pins. Phase 1's strict index comparison against 811c6d48 was also rechecked with zero to fix or reread.
