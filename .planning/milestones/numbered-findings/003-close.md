---
milestone: numbered-findings
station: close
scope: close
skill: process-milestone
date: 2026-12-16
gates:
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=06359c8b5bee735f363315903b427179d45da6a793f6a76c9fa43efa06c5ad06"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "No output."
slow_cadence:
  command: "devtools/ci_local.sh"
  trigger: "milestone close"
  reason: "full platform matrix once at close"
evidence:
  - path: .planning/milestones/numbered-findings/001-plan.md
    sha256: e909a57c0fa6592c02ef110abec7f2f30728057af2eef656799e3542e6dcc9aa
  - path: .planning/milestones/numbered-findings/002-phase-1.md
    sha256: c633891dffc2bce9700925ba34e0051d23d576895d4499f70ad4be6a92bd752d
  - path: .planning/milestones/numbered-findings/evidence/close/attestation.json
    sha256: 5ba7efc492ad73762fca8e4864fb57e7e252e585e32d53ddc1920ebb6e9ebb97
  - path: .planning/milestones/numbered-findings/evidence/close/verification.json
    sha256: 09808fc14a901886451d23818fda3e4014799ff4a4380218f6a93d0381cf0672
  - path: .planning/milestones/numbered-findings/notes/auto-intake.md
    sha256: f46a5016200fd1b07c528db2b159fe6ed3e40719d954db515785d786ae482cc1
  - path: .planning/milestones/numbered-findings/notes/close-delegation.md
    sha256: 3a094eb0c61bdaae891758f91f92ed7ac5c35d90d133d9f9b4d723ec6c83e828
  - path: .planning/milestones/numbered-findings/notes/close-ruling.md
    sha256: fad1de8bd1a2e561e9145cd5f53fb3f147e1cbc808f86fe6957ff0f36c41abd6
  - path: .planning/milestones/numbered-findings/notes/numbered-findings-plan.md
    sha256: e9568757fa0d2b137b8ca286581fcf9742a21033a8e1aedf9b59f08126a92c0d
  - path: .planning/milestones/numbered-findings/notes/phase-1-ruling.md
    sha256: b168987fd4466b7553f038381ef1f101e5b5b6777108fc284cc5bfb516dadff9
  - path: .planning/milestones/numbered-findings/notes/phase-1-spec.md
    sha256: a504682367cd67810c065016ebaa6fbd5455c1b5410762af83154aed9251907f
  - path: .planning/milestones/numbered-findings/notes/reviews/close-r1/BRIEF.md
    sha256: f2669690a112d604bf5ca5b3624fc5fd947a541d2dfa5084e713926051108c92
  - path: .planning/milestones/numbered-findings/notes/reviews/close-r1/FINDINGS.md
    sha256: 2e93811b9ccf5b051d3c8813ead0838df131ecc05b4af0000e2f3e556dcdbd89
  - path: .planning/milestones/numbered-findings/notes/reviews/close-r1/brief.json
    sha256: efa73543f9b4ab1eca6a263d1c20be43996bc8a3b957b8f49329148444b346ee
  - path: .planning/milestones/numbered-findings/notes/reviews/close-r1/review.md
    sha256: 6a00bbedc37d754e2e6d623bd9eacf945f5cde35655b431ca689d60a9e30a856
  - path: .planning/milestones/numbered-findings/notes/reviews/close-r1/run.json
    sha256: adf8a1286f30eb77867c4b2d6db38105e2ea4ddbb30daaa32a06c5d3e0614dff
---

# Claim

Issue #178 closes locally with one completed phase. Status and retained plan evidence now agree on sequential numbered bold findings per seat. The owner extended the spec to native Kimi reviews and approved verification with the tested rebuild. Kimi approved the phase. Its weekly limit prevented a close verdict. The owner then selected AGY and approved a separate verifier build for this close.

## Independent close review

AGY requested changes in close-r1. All five findings are dispositioned in the cited ledger. F1 was rejected because AGENTS.md schedules the full matrix when the numbered close reaches main. F3 was rejected because the owner authorized O4 and the tested rebuild in notes/auto-intake.md. The amended spec and ruling are bound by 002-phase-1.md. The plan required the full review tool file and focused retained checks. tests/test_tools.py was unchanged.

F2, F4 and F5 identified missing details in the summary. All three were carried to this record and discharged below with command results, the close demonstration, documentation and version evidence. No product repair or further review round was needed. The review tool reported five ledger rows and exited 0.

## Open-questions sweep

- 001-plan.md asks whether both paths agree on identical review bytes. Closed by the phase tests in 002 and the 19-case close rerun below.
- The plan asks whether numbered and ambiguous reviews agree across both paths. Closed by 002 and the 97-case triage rerun. Both paths accept complete sequential findings and reject mixed declarations and missing rows.
- 002-phase-1.md raised no additional questions. No outstanding refactors or unresolved findings remain.

## Refuted premise and residuals

The branch verifier accepts Kimi but refused the AGY close with BAD_REVIEW. The owner authorized the separate build in notes/close-ruling.md. Its patch and replay instructions are required for this close until the product supports AGY close verification. The installed release and the reviewed product remain unchanged by that build. Both close commands and reach verification exited 0.

## Gate output (verbatim)

    plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=06359c8b5bee735f363315903b427179d45da6a793f6a76c9fa43efa06c5ad06

## Additional close evidence for AGY

At 830478d8 on beast-3 each of these commands exited 0.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py -q -k numbered_findings
    19 passed, 250 deselected in 5.39s
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_tools.py -q -k plan_triage
    97 passed, 1283 deselected in 137.58s (0:02:17)
    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base e218f4fb
    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range 1f6e92f6..830478d8
    component search exited 0

At 1f6e92f6 the same commit check with --range origin/main..HEAD exited 0 against e218f4fb. Incremental checks through 95253e78 and 1fd4b22f exited 0. Phase and close attestations use the configured reach check. The phase attestation reports reach 0. The phase coder check with --base 2b408913 and the pending message exited 0. Review status for plan-r1, phase-1-r1 and close-r1 each exited 0. The focused skip was the opt-in live synthetic panel test, excluded by file selection at tests/test_review_tool.py:2589.

The same saved review bytes produced matching live and retained results in test_plan_triage_numbered_findings_status_and_replay for 2 and 12 findings. Missing rows failed in both paths. See tests/test_review_tool.py:3674 and the close reruns above. The documentation change at docs/milestone.html:850 and skills/milestone/process-phase/references/review-tool.md:252 explains explicit IDs and the fallback. devtools/PLUGIN_VERSION advanced from 0.2.51 to 0.2.53 on this branch. Both generated packages were rebuilt.

Artifact digests at 830478d8, also covered by the phase diff

    7f81e2261205e0364c58b6ad42d56f210c55488d1321df548bdab0e7112c6136  docs/milestone.html
    31050f5ba29a6396d2f91f144330cad30110de0efebf03ba2723d456c92fb16d  skills/milestone/process-phase/references/review-tool.md
    aec795d9db351320a0b415c2b9e13849a1530661b28376ba9cab860b5bb4af33  devtools/PLUGIN_VERSION
    bc53b2d69f7bcdff46a3e8819fc30e8595905e44bae6294f45a6d086e4e96b20  plugins/dvtm/.claude-plugin/plugin.json
    53bf189049673c1063cef6c49e245a6b5129a059ef184db1d99c1661183b1ccc  plugins/dvtp/.claude-plugin/plugin.json
    1143fa1091cb6f2b5dd6ce71d18bbbc828281c42b4027ee59b8c3bea9cf4982b  tests/test_review_tool.py

## Separate verifier checks

On beast-3 a disposable copy at 1fd4b22f with the retained patch applied produced the following result and exited 0.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py -q -k "native_kimi or verified_native_review or agy"
    47 passed, 222 deselected in 177.31s (0:02:57)

A direct check against the recorded AGY packet accepted the close and refused 14 cases covering phase use, reviewer policy, model, transport, effort, controls, command, destination, completion and hashes. The patched script matched the local build by SHA-256.

## Close ruling

Delegated (auto=true) approved on 2026-12-16. The owner requested “Approve the separate AGY verifier build, retain the patch, and finish #178 through milestone close with auto=true.” The decision scope and attestation digest are in the separate delegation and ruling notes.

## Boundary

The build check emitted no output. The close verifies local evidence. The full platform matrix is due when a numbered close reaches main. No pull request existed for the branch at close. No GitHub write, merge, tag or publication was authorized. Integration must reconcile the branch package version with newer main releases.

## Open questions

None.

## Refactoring review

None needed. The close adds only evidence. The phase already shares the parsing and review checks.
