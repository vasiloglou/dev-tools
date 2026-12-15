---
milestone: prove-experiments
station: phase-3
skill: process-milestone-phase
scope: phase-3
date: 2026-12-14
gates:
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-3 --harness codex --session <private>"
    exit: 0
    output: |
      Private run ID withheld.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_plugin_parity.py -k 'variation or challenge_execution' -q"
    exit: 1
    output: |
      4 failed, 278 deselected, 20 errors in 1.59s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k variation -q"
    exit: 1
    output: |
      19 failed, 3 passed, 129 deselected in 10.69s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k variation -q"
    exit: 1
    output: |
      10 failed, 25 passed, 129 deselected in 20.88s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge_comparison -q"
    exit: 1
    output: |
      6 failed, 2 passed, 151 deselected in 86.54s (0:01:26)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k 'future_identifier or incomplete or not_truncated' -q"
    exit: 1
    output: |
      1 failed, 2 passed, 165 deselected in 2.68s
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      ........................................................................ [ 41%]
      ........................................................................ [ 82%]
      ..............................                                           [100%]
      174 passed in 123.12s (0:02:03)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 181 paths, 44 executable pairs, 0 skipped, sha256=7dc6f6977fd7b55a470e04d5bede84e282bbf427d6fb480e1773149bcf00bacc
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k challenge -q"
    exit: 0
    output: |
      ..............                                                           [100%]
      14 passed, 145 deselected in 99.75s (0:01:39)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base 378d6ef2"
    exit: 0
    output: |
      No output.
  - command: "python ../reach_gate.py phase --target codex/prove-base-378d6ef2 --state .planning/milestones/prove-experiments/notes/phase-3-REACH-START.json --output ../p3reach.json --summary"
    exit: 0
    output: |
      enforced cumulative: 0 obligations, 0 missing
      enforced local: 1 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: |
      version in the tree: 0.2.25
      released: none yet
      a release is due: run `release_plugins.py tag` on main
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base f3dfea7a --strict"
    exit: 0
    output: |
      changed against f3dfea7a (f3dfea7): 64 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range 90c9ff54..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "python ../released214/coders/scripts/coders_tool.py check --base f3dfea7a --pending ../phase3-message"
    exit: 0
    output: |
      check: 3 commit(s) checked after f3dfea7a, 0 refused
  - command: "usage_capture.py check --repo <repo> --milestone prove-experiments --phase phase-3 --harness codex --session <private> --completed <private>"
    exit: 0
    output: |
      87 observations, 0 unknown rows, 0 trace issues. Private identifiers withheld.
  - command: "phase_tool.py milestone status --name prove-experiments --phase phase-3 --harness codex --format json"
    exit: 1
    output: |
      "code": "MISSING_APPROVAL",
      "message": "missing committed .planning/milestones/prove-experiments/notes/phase-3-approval.json",
slow_cadence:
  command: devtools/ci_local.sh
  trigger: milestone close
  reason: full platform matrix once at close
evidence:
  - path: .planning/milestones/prove-experiments/001-plan.md
    sha256: 480f08f90cac9868831968cf5d870eb3e2b740d2c709b12237d08caa113fdc97
  - path: .planning/milestones/prove-experiments/002-phase-1-override.md
    sha256: f0412a77a11d237563a19c13f0d0e5ae224dee0ffe7b264d65706f6c617f5c7e
  - path: .planning/milestones/prove-experiments/003-phase-2.md
    sha256: 08599a616e1ad4702dfa3022212b070386b0b0e61bfc3a528dede9b261821ead
  - path: .planning/milestones/prove-experiments/notes/auto-intake.md
    sha256: 907eef7956ca0ae2a86e0cc701f649eb1bf2d5d196626b918b26c0399200124a
  - path: .planning/milestones/prove-experiments/notes/prove-experiments-plan.md
    sha256: 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7
  - path: .planning/milestones/prove-experiments/notes/phase-3-REACH-START.json
    sha256: 59f598566facda92c28cdca718010e24a350b8720a8f72ee627c6a20e73e47d0
  - path: .planning/milestones/prove-experiments/notes/phase-3-readiness.json
    sha256: ba3a7d8ba2c2d0d1d1391f6d6748699c689810a60d8980fda8e3a88c0715900c
  - path: .planning/milestones/prove-experiments/notes/phase-3-ruling.md
    sha256: effe1903ef10a1031bbcdf086d15b746330e32e71c0f32025fd8b62e61e0a706
  - path: .planning/milestones/prove-experiments/notes/phase-3-spec.md
    sha256: 09a1d2a28dc767f96863e2dc1aae8fa0fb7321009342d56a3332b14c25f4b793
  - path: .planning/milestones/prove-experiments/notes/phase-3-corpus/README.md
    sha256: 4542c05a3c2460c850fdbd7ea1c26e6945aebf069c783383d21a228f2d70a7a4
  - path: .planning/milestones/prove-experiments/notes/phase-3-corpus/answers.json
    sha256: b5b201b39ce348c6b18943f6a1b69526dde4a37bea5c7c3ece305f2fb8ed848d
  - path: .planning/milestones/prove-experiments/notes/phase-3-corpus/inputs.json
    sha256: 8908b3b795eff637f8cb546af5f61f1fc96c721a8f8c62d05dfce3583660cec1
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 5d260e731498dc8961d88e887913d35aa145d4bb3db9b64efe8ef63adf401673
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 3de27c239bd787f5146aa44581e1afc5681b621181b6af5632812f26ef148142
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/brief.json
    sha256: 1a181caf7ab5939b6ca0a0996dcdc64dd26a96e4b66ef26c8579dc5a5c542447
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/diff.patch
    sha256: a8d18c42383c96f9a3b830e12c94dd06071205e5606a8151ec54799c0d7be84b
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/review.md
    sha256: 0330f1e45f4094a3707088baf90343852a93eb8303ae61c60cd5bdae968f3fa6
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r1/run.json
    sha256: f44cdda8fce60b1a79f30685ab16a7e8fa110c246d85c0519e9f490cf94e6c97
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/BRIEF.md
    sha256: 6fbcba3b9957f4bc31aee4763aa42f5312b8ada38599dc4c843b2b968e1fef2d
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: 7b79e381787253f44f0c46cd4cf1fb2b90496b7b727cf780c5e9daf74504cdc9
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/brief.json
    sha256: a19256c97ffe808748e6ebc189d81e55aa597b775fe9f0dc245f95368c4c312a
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/diff.patch
    sha256: 6057429a7720c13845300a9e0f0418090498211efa458adbf5d2cff3c7571c05
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/review.md
    sha256: 9b9e47715d970a729a9730bcd4bcb8628e9052ead97a617556b8d103811af821
  - path: .planning/milestones/prove-experiments/notes/reviews/phase-3-r2/run.json
    sha256: 57d2f48af832c42ba153d208dcd96045e77837bb4c4691d689905ead3950ed7e
  - path: .planning/milestones/prove-experiments/evidence/phase-3/reach.json
    sha256: da53fe46290fe1fb96a185f7f41d233cc4e65d7a3c0b1b5555ba23dc32f19a46
  - path: .planning/milestones/prove-experiments/evidence/phase-3/replay.json
    sha256: 17051716bbb3f2222689ad9c685ad53096703311237c4ecd5d41f44f846937c8
  - path: .planning/milestones/prove-experiments/evidence/phase-3/verification.json
    sha256: 007382b6aed860c0088fd78df7d5812c0e00fa165eba00ca92679d397044112a
---

# Claim

The phase 3 focused gates exited 0 for C3. The delegated ruling and record 003 establish the evidence-lane sequence. Phase 3 measures variations and retains discrepancies. Phase 4 owns the fault score.

## Gate output (verbatim)

    174 passed in 123.12s (0:02:03)
    14 passed, 145 deselected in 99.75s (0:01:39)
    enforced cumulative: 0 obligations, 0 missing
    enforced local: 1 obligations, 0 missing
    VERDICT: APPROVE

## Decision and evidence

The owner delegated D1–D4 through auto=true. Readiness, admission and the original reach anchor at f3dfea7a preceded the specification. The phase 3 ruling binds seven controls separately from their answers. T1–T6 cover the adapter and subjects, trial evidence and both synced clients. T7 covers the installed workflows. The initial tests exposed missing scripts and then a reader that ignored execution. All gates ran at the approved focused cadence. The pending coder check exited 0, with a post-commit check due on the record.

In the final registered trials, seed 17 and seed 29 each produced 19 rendered cases and 38 observations. Neither run was truncated. Each took less than a second including generation. The reference had zero mismatches. Ignore-branch returned allow instead of deny twice per seed. The reduction removed an annotation and the unrelated grant from the larger witness. The other witness needed no deletion. The replay inventory binds the exact execution reports, original inputs and retained reductions. Complete trial folders remain outside history on the build host. The tests can regenerate them. Unknown and unexecuted observations remain distinct. The C2 zero-subject and unsupported gaps stay visible.

One reviewer is one reviewer. Gemini 4 Neon High found seven issues at 39d72779. The first ledger binds each reproduction. The old no-op test stayed green with its target guard removed. Re-keying the altered input isolated the intended check. Ten variation and six mutation cases exposed problems before 98faee7e. Gemini approved the repairs at 2b92fb60 with no new findings. The review was by inspection and did not cover the whole truncated packet. Installed parity and mutations ran separately. The retained review patch and brief preserve their original whitespace.

The second round noted missing incomplete-replay tests and a malformed identifier on a future event. The latter reproduced. Follow-up e6328345 validates identifiers before applying event time and adds regression coverage. It received no further independent opinion under the two-round budget. The final focused gate covered this follow-up. The installed reader and runner remained unchanged from 98faee7e.

The component edits cover phase.state, plugins.parity, plugins.release, subsystem.release, subsystem.rule_check and subsystem.phase_status. The reach replay exercises the packaging root and the focused cases verify child digest checks directly. The example gained 275 lines. The phase reader gained 151 and removed two. The parity runner gained 35 and removed two. The two test files gained 299 lines. These totals exclude regenerated files.

Private usage capture exited 0 at entry and completion with 87 observations, 49820 fresh input tokens, 14885473 cache reads, zero cache writes, 25374 output tokens and 1594 reasoning output tokens. No unknown rows or trace issues were reported. Identifiers and raw observations remain private.

## Boundary

Native status exited 1 for missing approval JSON. The sequencing decision in record 002 remains distinct from native replay. No substitute approval or attestation was issued. Release status exited 1 for unpublished local version 0.2.25. No pull request exists. Full CI remains at milestone close.

The frozen fictional cases do not establish fidelity to an adopter's baseline. The checker validates submitted links and deletion sequences without running subjects or proving minimality. Exhausted searches preserve incomplete replays. No claim of seven-fault coverage, product support, lock promotion or inherited evidence.

## Open questions

How will phase 4 demonstrate that an unrelated discrepancy earns no credit when all branch controls are withheld? Carry the missing native replay question from record 002 to close.

## Refuted premises

The first ledger F1 and F2 show why stale IDs could conceal a missing transformation check. F4 shows that a budget stop once discarded the best replay. F7 refutes the assumption that a single fixed desk number exercises the policy. The bound ledgers and replay evidence above retain these outcomes.

## Refactoring review

Executed. Extracted the installed execution probe while reusing the registered challenge fixture. Kept execution reading separate from rendering and application evaluation. Independent identifier interpretation keeps a subject implementation out of the oracle. The release inventory check still serves both deliveries. No additional refactor deferred.
