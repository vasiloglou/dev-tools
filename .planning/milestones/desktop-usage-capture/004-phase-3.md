---
milestone: desktop-usage-capture
station: phase-3
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-12-15
gates:
  - command: "install.py --phase-readiness --root . --target origin/main"
    exit: 0
    output: "{\"hook\": {\"state\": \"managed\", \"detail\": \"active\", \"fix\": \"\"}, \"checks\": {\"index\": {\"configured\": true, \"installed\": true}, \"project_rules\": {\"configured\": false, \"installed\": true}}, \"reachability\": {\"state\": \"enabled\", \"source\": \"31a88c748421527cfab973edaedd1bf3bc7d737a\", \"detail\": \"reachability: enabled in 31a88c748421527cfab973edaedd1bf3bc7d737a\"}}"
  - command: "reach_gate.py begin --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-3-REACH-START.json"
    exit: 0
    output: "{\"base\": \"31a88c748421527cfab973edaedd1bf3bc7d737a\", \"start\": \"17356537d9da1541db5712b8749ea04ae0aa0cd6\", \"target\": \"origin/main\", \"target_sha\": \"31a88c748421527cfab973edaedd1bf3bc7d737a\", \"version\": 1}"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py -k desktop_counts -q --tb=short"
    exit: 1
    output: "9 failed, 1 passed in 2.25s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py -k desktop_counts -q --tb=short"
    exit: 0
    output: "4 passed, 6 subtests passed in 3.87s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py tests/test_usage_journey.py -q --tb=short"
    exit: 0
    output: "291 passed, 6 subtests passed in 119.93s (0:01:59)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_ci_local.py -k 'usage_accounting or parity_wiring' -q --tb=short"
    exit: 0
    output: "7 passed, 311 deselected in 8.35s"
  - command: "python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=8cadd06982367b11a4861c6dcfc50b87da622c566ea12bc28dc02a7658e47ea5"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-3-REACH-START.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "plugins/dvtm/skills/components/scripts/components_index.py changed --base 0e6fe4b2 --strict"
    exit: 0
    output: "search rules: no new findings\ncapability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.\nchanged against 0e6fe4b2 (0e6fe4b): 20 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py tests/test_usage_journey.py -q --tb=short"
    exit: 1
    output: "2 failed, 289 passed, 6 subtests passed in 145.16s (0:02:25)"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 --dist load tests/test_usage_capture.py tests/test_usage_journey.py -k 'desktop_counts_restart or standalone_support or page_explains' -q --tb=short"
    exit: 0
    output: "8 passed in 15.20s"
  - command: "uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py tests/test_usage_journey.py -q --tb=short"
    exit: 0
    output: "291 passed, 6 subtests passed in 160.58s (0:02:40)"
  - command: "python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=3442b32753054a2886b13e116258821ccbe93f4b3210db9d87816bf0917e4d38"
  - command: "reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-3-REACH-START.json --summary"
    exit: 0
    output: "enforced cumulative: 0 obligations, 0 missing\nenforced local: 0 obligations, 0 missing"
  - command: "plugins/dvtm/skills/components/scripts/components_index.py changed --base 0e6fe4b2 --strict"
    exit: 0
    output: "search rules: no new findings\ncapability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.\nchanged against 0e6fe4b2 (0e6fe4b): 34 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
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
  - path: .planning/milestones/desktop-usage-capture/notes/phase-3-REACH-START.json
    sha256: e6eac8114c73e27628dd0994102694335fb08bf8dcf862f3fb85f0bbeaa6c462
  - path: .planning/milestones/desktop-usage-capture/notes/phase-3-gate.md
    sha256: 69639dad1654215baad8d826ecbd0fea992c3e8f906c60b9eac01546c3379b46
  - path: .planning/milestones/desktop-usage-capture/notes/phase-3-readiness.json
    sha256: d9578b733e93050a8e319e66780492602649cb36a9bf438a85f792462b8e14a6
  - path: .planning/milestones/desktop-usage-capture/notes/phase-3-resume.md
    sha256: 0e43b04f2c4354c613675049dd1e7df97e97053b95abeb911e583adc896e88e1
  - path: .planning/milestones/desktop-usage-capture/notes/phase-3-runtime.md
    sha256: a64be572f5d8effd137c1eab786e8c9c38db9462c86803c0834ab7147de1b037
  - path: .planning/milestones/desktop-usage-capture/notes/phase-3-spec.md
    sha256: 107c5b2a925ce3df20aebe96797794838f055bb40f5bdb90abb7844a11ccb41a
  - path: .planning/milestones/desktop-usage-capture/evidence/phase-3/capture.json
    sha256: 0434fff484f6229f10edce7566b6b6c64f10c463bdeaa6f7cfff6619070a2898
  - path: .planning/milestones/desktop-usage-capture/evidence/phase-3/cost.json
    sha256: 0122cbc47eb12bf3f9f3e47cbb30e7ae9dfc241cba2a8e315bd48f7b8f8351c0
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 5997385f5471614121a0d0f041bb23ff96c08622a6d5ba51c9fcb68c82561c4c
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: f32c7240ab859a4b73aa09ca01ad2a20964c476e0963032cf7d7a15e05900de4
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r1/brief.json
    sha256: 21d25e1839bc1c9ed34a768e3f7bf711df6950e4e508e195f19cf6ce878dab9a
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r1/diff.patch
    sha256: 7147ab8991a223b15b35f833f273752a15bcb9f9202e3ecb815e4bf63bca943a
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r1/review.md
    sha256: eab3b8c7f12e08d073d064a5e31180aaee12f555c78354a0c5508bae59674e5e
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r1/run.json
    sha256: 4fb811c3478fcfd756cea2c8dde81602734a0983192912f363658b1c1b01e347
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r2/BRIEF.md
    sha256: 8736c1e171791c40c56c531d040a67133a2e051304f39c77d25f77bb781448fd
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: 0854ccb6cbd69c70f9deeab6275841a592af33276928d0da97e05ff2e9cff139
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r2/brief.json
    sha256: ebf738575255f756809ea953c015d1df3aa4d8159ff278fa5b0ee60032df0e1d
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r2/diff.patch
    sha256: 368133d74447ff3e33c55944340ad28a4ca8a3a0e133580e8f6e38677c5f0d11
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r2/review.md
    sha256: da3a7b2f6d7e2f2d5ab1f759d871fae106c5d2fb456323c36da7e9bd21fc9107
  - path: .planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r2/run.json
    sha256: 84932ea67b0f1f55126e09dec9a8d2b910c9e70be10cc7dc8bd96da71179c0b8
  - path: .planning/milestones/desktop-usage-capture/notes/phase-3-corpus/README.md
    sha256: 1cf5de291643494bc1cf2e6722ecc817a4f3556d5f45edd508fe4beba2934bf0
  - path: .planning/milestones/desktop-usage-capture/notes/phase-3-corpus/expected.md
    sha256: f2bfd3ba1f5cd63d1cb4a2209d37a213b2dc0783b88e32b908c4a35b91605a1c
---

# Claim

COUNTS reproduced 30 observed input tokens from two synthetic review launches after deleting their journal and replaying the private snapshot from a fresh process. The retained digest guarded replay. Both solo installs showed two helpers, partial coverage, unverified driver, zero driver observations and unavailable phase total. Duplicate suppression, missing sources, disjoint scopes, unassigned history, unknown counters, incomplete driver evidence, privacy and bad digest refusal were checked. The intermediate run correctly refused two changed guides before their reviewed document digests were refreshed. The final run on beast-3 used the committed packages.

## Gate output (verbatim)

    install.py --phase-readiness --root . --target origin/main
    {"hook": {"state": "managed", "detail": "active", "fix": ""}, "checks": {"index": {"configured": true, "installed": true}, "project_rules": {"configured": false, "installed": true}}, "reachability": {"state": "enabled", "source": "31a88c748421527cfab973edaedd1bf3bc7d737a", "detail": "reachability: enabled in 31a88c748421527cfab973edaedd1bf3bc7d737a"}}

    reach_gate.py begin --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-3-REACH-START.json
    {"base": "31a88c748421527cfab973edaedd1bf3bc7d737a", "start": "17356537d9da1541db5712b8749ea04ae0aa0cd6", "target": "origin/main", "target_sha": "31a88c748421527cfab973edaedd1bf3bc7d737a", "version": 1}

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py -k desktop_counts -q --tb=short
    9 failed, 1 passed in 2.25s

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 4 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py -k desktop_counts -q --tb=short
    4 passed, 6 subtests passed in 3.87s

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py tests/test_usage_journey.py -q --tb=short
    291 passed, 6 subtests passed in 119.93s (0:01:59)

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_ci_local.py -k 'usage_accounting or parity_wiring' -q --tb=short
    7 passed, 311 deselected in 8.35s

    python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict


    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=8cadd06982367b11a4861c6dcfc50b87da622c566ea12bc28dc02a7658e47ea5

    reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-3-REACH-START.json --summary
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

    plugins/dvtm/skills/components/scripts/components_index.py changed --base 0e6fe4b2 --strict
    search rules: no new findings
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against 0e6fe4b2 (0e6fe4b): 20 file(s) differ; 0 to fix, 0 warning(s), 0 to reread

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py tests/test_usage_journey.py -q --tb=short
    2 failed, 289 passed, 6 subtests passed in 145.16s (0:02:25)

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 3 --dist load tests/test_usage_capture.py tests/test_usage_journey.py -k 'desktop_counts_restart or standalone_support or page_explains' -q --tb=short
    8 passed in 15.20s

    uv run --no-project --python 3.11 --with pytest --with pytest-xdist python -m pytest -n 6 --dist load tests/test_usage_capture.py tests/test_usage_reporting.py tests/test_usage_accounting.py tests/test_usage_journey.py -q --tb=short
    291 passed, 6 subtests passed in 160.58s (0:02:40)

    python3 devtools/build_plugins.py --check --parity-base origin/main && python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict


    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=3442b32753054a2886b13e116258821ccbe93f4b3210db9d87816bf0917e4d38

    reach_gate.py phase --target origin/main --state .planning/milestones/desktop-usage-capture/notes/phase-3-REACH-START.json --summary
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 0 obligations, 0 missing

    plugins/dvtm/skills/components/scripts/components_index.py changed --base 0e6fe4b2 --strict
    search rules: no new findings
    capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
    changed against 0e6fe4b2 (0e6fe4b): 34 file(s) differ; 0 to fix, 0 warning(s), 0 to reread

## Driver evidence and review

The authorized dvtm 0.2.45 controller checked fresh entry and matching measured completion outside the worktree. The redacted capture evidence lists the driver attempts. The owner delegated the spec gate with auto=true. The private usage_capture.check_phase replays exited 0 for each completed attempt with observed evidence and no trace issues. Each round uses a single reviewer. One reviewer is one reviewer. Gemini via agy approved the runtime at 33124558 in phase-3-r1. The approved guide and missing-journal changes at 1f39ec8c were examined separately in phase-3-r2. Each review had limited surrounding context.

## Measured cost

The [path breakdown](evidence/phase-3/cost.json) compares 0e6fe4b20d630ab0a04e4e035dc7913769bc1512 to 1f39ec8c676dce8f64fee44166b765663bb19078. Original and applied spec digests are 107c5b2a925ce3df20aebe96797794838f055bb40f5bdb90abb7844a11ccb41a and 107c5b2a925ce3df20aebe96797794838f055bb40f5bdb90abb7844a11ccb41a. See the approvals there for the frozen revision.

| Category | Original | Applied | Added | Ratio |
|---|---|---|---|---|
| source | [35, 550] | [35, 550] | 144 | 0.26181818181818184 |
| tests | [60, 310] | [60, 310] | 174 | 0.5612903225806452 |
| fixtures | [0, 70] | [0, 70] | 2 | 0.02857142857142857 |
| generated | [50, 3500] | [50, 3500] | 80 | 0.022857142857142857 |

## Boundary

The accounting report cannot establish live entry. It counts only identifiable helper launches and child sessions and the input buckets whose values are known. The original Desktop session was never imported. Gemini via agy has no review journal integration. This phase does not qualify native hook delivery, inventory every helper or establish billing. A CLI update interrupted setup before reservation. The owner approved a temporary path to the retained 0.177.4 executable. The controller requalified it before guide edits and kept the existing ledger, state and limits.

## Open questions

None.

## Refactoring review

None needed. The existing scope_totals loop groups observations before pricing. New counts reuse its rows and summarize buckets, with separate namespaces for review and child identities. No new importer or state store. Checked coders.usage, plugins.parity, plugins.release, subsystem.measured_turn and subsystem.release. No reuse in ignored_inventory for the check_behavior digest update.
