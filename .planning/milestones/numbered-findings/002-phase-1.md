---
milestone: numbered-findings
station: phase-1
scope: phase-1
skill: process-milestone-phase
date: 2026-12-16
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py -q -k numbered_findings"
    exit: 0
    output: "19 passed in 9.43s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_tools.py -q -k plan_triage"
    exit: 0
    output: "97 passed in 133.82s (0:02:13)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_plugin_parity.py tests/test_release_plugins.py -q"
    exit: 0
    output: "619 passed, 1 skipped in 1284.05s (0:21:24)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=06359c8b5bee735f363315903b427179d45da6a793f6a76c9fa43efa06c5ad06"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "No output."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_tools.py -q -k native_kimi"
    exit: 0
    output: "11 passed in 89.49s (0:01:29)"
slow_cadence:
  command: "devtools/ci_local.sh"
  trigger: "milestone close"
  reason: "full platform matrix once at close"
evidence:
  - path: .planning/milestones/numbered-findings/001-plan.md
    sha256: e909a57c0fa6592c02ef110abec7f2f30728057af2eef656799e3542e6dcc9aa
  - path: .planning/milestones/numbered-findings/evidence/phase-1/attestation.json
    sha256: 8935819cb0d191cf83831e561251b331fa1b081febcfd5a99e21a06e6540c395
  - path: .planning/milestones/numbered-findings/evidence/phase-1/verification.json
    sha256: 12e3af9a75fb5f5c890b7ce09ca3d27e84df526e63908dc94c097905c61261e9
  - path: .planning/milestones/numbered-findings/notes/auto-intake.md
    sha256: f46a5016200fd1b07c528db2b159fe6ed3e40719d954db515785d786ae482cc1
  - path: .planning/milestones/numbered-findings/notes/numbered-findings-plan.md
    sha256: e9568757fa0d2b137b8ca286581fcf9742a21033a8e1aedf9b59f08126a92c0d
  - path: .planning/milestones/numbered-findings/notes/phase-1-REACH-START.json
    sha256: bcd0ea3877916ea20d34b8c0c302c17e223253273e020e5cf77f1db68c2af603
  - path: .planning/milestones/numbered-findings/notes/phase-1-approval.json
    sha256: 3743760abd65eea1ced67b8d002cc8f05210324bec669134e4aaab88990a67b6
  - path: .planning/milestones/numbered-findings/notes/phase-1-progress.json
    sha256: 9e9c990e175cfc942b0b1ce1b813193a8b933e65d05efacc4475187f4bc10f00
  - path: .planning/milestones/numbered-findings/notes/phase-1-ruling.md
    sha256: b168987fd4466b7553f038381ef1f101e5b5b6777108fc284cc5bfb516dadff9
  - path: .planning/milestones/numbered-findings/notes/phase-1-spec.md
    sha256: a504682367cd67810c065016ebaa6fbd5455c1b5410762af83154aed9251907f
  - path: .planning/milestones/numbered-findings/notes/reproduction.md
    sha256: 605e36be07ecea4fc8f8684a44d3ad85fac96526c49b3199ef0a81e723dd2860
  - path: .planning/milestones/numbered-findings/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 256716d242483d9edeccd9d9db1556d08cb78900f4c873878bcc4130fa369ff4
  - path: .planning/milestones/numbered-findings/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: cbda01078636d9fdbe07ea02bcdd7d2aa2c6d46e9b4b36d9bfa90e4b5293a47c
  - path: .planning/milestones/numbered-findings/notes/reviews/phase-1-r1/brief.json
    sha256: 600d1420104ce0b9699753a4791c62bc6ad19284fee3a36cff6cc811735af68e
  - path: .planning/milestones/numbered-findings/notes/reviews/phase-1-r1/diff.patch
    sha256: fef55b29eab66fbf9300a00aff366a717a60dde28fb952a3719267bdf9ef2a3b
  - path: .planning/milestones/numbered-findings/notes/reviews/phase-1-r1/review.md
    sha256: 3145b5766f575f25f912745f620f6c4ec3269456a5e3a806cc092f73eedf6459
  - path: .planning/milestones/numbered-findings/notes/reviews/phase-1-r1/run.json
    sha256: a9a3f7595f91f0f3a283e790d15f60db7e99dbcf776cfbdbe9a2deb158f96a49
---

# Claim

Issue #178 now accepts a complete ledger for sequential, top-level numbered bold findings. Status and retained evidence assign F1 through Fn independently per seat. Missing F2, mixed identifiers, restarts and gaps remain errors. Explicit IDs and review hashes are preserved. The initial numbered run exited 1 with seven failures. The final numbered and triage gates exited 0.

The owner extended the spec to native Kimi phase and close reviews. The original packet yielded no verdict and a supplementary review alone could not satisfy the phase gate. The rebuilt verifier checks policy, model, effort, command and packet identity for Kimi. It preserves the panel requirement. The first native run exited 1 with four failures. During verification the parity probe looked for a helper in the roadmap folder and a fixture changed a Python source under project checks. The probe now uses the installed process-phase helper and the fixture changes a text note. Both gates exited 0 after correction.

Kimi approved phase-1-r1 with no findings on the full amended patch, spec and file digests. Review status, the component index, export comparison, branch commit checks through 1f6e92f6, coder check and reach evidence exited 0. The approved rebuilt verifier observed the completed measured turn. Private capture material remains outside Git. The owner delegated the amended spec ruling under auto=true.

## Gate output (verbatim)

    19 passed in 9.43s
    97 passed in 133.82s (0:02:13)
    619 passed, 1 skipped in 1284.05s (0:21:24)
    plugin parity: 8 solo, 12 dual, 197 paths, 56 executable pairs, 0 skipped, sha256=06359c8b5bee735f363315903b427179d45da6a793f6a76c9fa43efa06c5ad06
    11 passed in 89.49s (0:01:29)

## Boundary

The command summaries below the claim come from beast-3. The build check emitted no output. The focused run includes one skip. No claim is made about the full platform matrix, which runs when a close reaches main. The branch contains rebuilt packages only. No publication or installed release change.

## Open questions

None.

## Refactoring review

None needed. Both live status and replay share declarations and plan_rows. Native review_round delegates to single_review, which reuses plan_run for Kimi and keeps panel validation separate.
