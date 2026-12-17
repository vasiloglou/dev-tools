---
milestone: python-regex-review
station: phase-4
skill: process-milestone-phase
scope: phase-4
date: 2026-12-17
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_reach_upgrade.py tests/test_plugin_parity.py -k 'paired_catalog or parity_upgrade_reach or upgrade_prior_catalog or upgrade_refuses_edited_companion or independent_cases_cover_the_verified_union or (feature_mutations and rows)' -q"
    exit: 0
    output: |
      41 passed in 108.67s (0:01:48)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 198 paths, 57 executable pairs, 0 skipped, sha256=d3699adef5050c045ee95563f9143d9ca61a8251a98cf32aa5e711edda7b0985
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: |
      changed against origin/main (020fde8): 196 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: |
      component search exited 0
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-regex-review/notes/phase-4-REACH-START.json"
    exit: 0
    output: |
      Enforced. 5 cumulative, 0 local obligations, zero missing.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py -k 'test_agy_packet or test_agy_panel or (replacement_route_reuses_native_cli_controls and agy)' -q"
    exit: 0
    output: |
      9 passed, 297 deselected in 14.30s
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "milestone close on beast-3"
  reason: "Run the full local suite once at close with pinned GND"
evidence:
  - path: .planning/milestones/python-regex-review/006-plan.md
    sha256: 0c56aadc0f9cd7c1d807477b5a905b8e61b600a7583f7f00f66e836dc8cbf722
  - path: .planning/milestones/python-regex-review/evidence/phase-4/attestation.json
    sha256: 029224cc5aafdd654f8d7768088cd3549c5a9f849c9c16348878294e83711eae
  - path: .planning/milestones/python-regex-review/evidence/phase-4/verification.json
    sha256: 86101f3f2115d68f34f550fd203d7034ca61b3e32ed93a5460bf1662c7571a1d
  - path: .planning/milestones/python-regex-review/notes/auto-intake.md
    sha256: f7a2d7209d44677e0dce17e403b57e5c3158c7a566e2e73f28f0d0e11c17e643
  - path: .planning/milestones/python-regex-review/notes/phase-4-REACH-START.json
    sha256: 3b2a8b22607aa1ddc5bed827873eb00590ecfd81e98e32cf3332e2b2e93eda7a
  - path: .planning/milestones/python-regex-review/notes/phase-4-approval.json
    sha256: ce8e3534998c8af01bfdc216064e7efe4b08235c353eb97b04b2106c29501cb4
  - path: .planning/milestones/python-regex-review/notes/phase-4-progress.json
    sha256: 50021e138cfb8a03104170223e410eaeef177bbcea1541e6e1db10e17e5c9043
  - path: .planning/milestones/python-regex-review/notes/phase-4-ruling.md
    sha256: 7250fb98f5e4a8c485d4c3b42057863944ed85165f2fee3ecfe2079cd033a4ac
  - path: .planning/milestones/python-regex-review/notes/phase-4-spec.md
    sha256: c5634ec9323f8a5962a852432248957f7737ba1975a1706ffd16abad1d5dbfbb
  - path: .planning/milestones/python-regex-review/notes/python-regex-review-plan.md
    sha256: 573e9cfb993bb75f5043b6400d4f749fe09602b07bc68f3afdfe4757853bc96b
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-4-r1/BRIEF.md
    sha256: ed61df153eb10597b2ecc3be7cbb1f48ee65546c104a7da44832785b0588eac7
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: cbda01078636d9fdbe07ea02bcdd7d2aa2c6d46e9b4b36d9bfa90e4b5293a47c
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-4-r1/brief.json
    sha256: 7d666e0dd692cac60aa1f0a58eb6f645b25f5457c96d92d1140e21cb4cf82861
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-4-r1/diff.patch
    sha256: bdc445b6f94e8940bb91894250f7b42311b079a84649319faeff006f1a1e15f2
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-4-r1/review.md
    sha256: e43f2943a8da85856103b17fc02b8dce144257ea87861f7e7ff970d10ad15350
  - path: .planning/milestones/python-regex-review/notes/reviews/phase-4-r1/run.json
    sha256: 1165d7a683e04335d319e44420a6f5b6634906839d846bcb4befc408bba61de2
---

# Claim

The delivery repair integrates main 020fde87 and restores both provider upgrade paths from 0.2.45. The installed catalog has 197 shared files and one provider manifest. The independent test derives the historical digests from the released Git objects. No matching rules changed. On beast-3, matches_release accepted all 22 changed files in the installer delivery set for each provider and refused each one-byte edit. The regex reader remains identical to d261c241 and the installer to 1448a533.

Two measured implementation turns recorded live entry and completion. The second continued the first delivery repair. Private identifiers and usage traces remain local. The owner instructed a merge through PR 182 and authorized the administrator review exception for that PR only once checks clear.

Gemini via agy approved the delivery repair with no findings. SHIP used three workers. SCRATCH used a private directory under the system temporary root. The final selection covers all affected failures.

## Refactoring review

Refactors NONE NEEDED. Use the existing digest lookup and independently derive the additional historical entry in the test. No change to upgrade logic is necessary.

## Gate output (verbatim)

Selected final lines from beast-3 follow. The verification receipt includes the silent commands.

SHIP

```text
41 passed in 108.67s (0:01:48)
```

PARITY

```text
plugin parity: 8 solo, 12 dual, 198 paths, 57 executable pairs, 0 skipped, sha256=d3699adef5050c045ee95563f9143d9ca61a8251a98cf32aa5e711edda7b0985
```

## Boundary

The owner requested a merge through PR 182. Plugin installation and publication remain separate decisions.

## Open questions

None.

## Refuted premises

The full run on b846f33 against 993c0a21 showed that the paired inventory count and upgrade catalog had fallen behind main. After synchronizing 020fde87, fixing only governed.py at 2298bc94 exposed rules_check.py next. The intermediate SHIP selection had two failing upgrade cases. Enumerating the actual delivered set identified 16 further changed companion paths. The repair uses exact 0.2.45 bytes from both provider trees, with path-specific digests. The affected SHIP and SCRATCH selections at cd8da210 cover all twelve failures. Redundant range and exit runs for the intermediate revision were stopped once the replacement was available. Final results refer to the repaired tree alone.

## Full suite history and affected verification

The original two-phase close evidence is preserved under notes/review-history/two-phase-close-r1. At 43b9b108 the suite exited 1 with 6694 passed, five failed and four skips. Nested pytest options, missing ripgrep and an unqualified mutation caused those failures. The fixture repair in 843f71df and the isolated runner resolved all five in the next full run.

On beast-3 the second full run used Python 3.11.18, pinned GND 0.7.4, ripgrep 15.2.0 on PATH and parallel options on the parent command only. No PYTEST_ADDOPTS was inherited by nested runners.

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 6 --dist worksteal --reruns 1 --only-rerun='timed out after' -rRs --tb=short --basetemp="$out/fulltemp"
12 failed, 7070 passed, 4 skipped, 6 subtests passed in 3498.14s (0:58:18)
```

Exit 1. macOS refused invalid UTF-8 filenames in test_tools.py at lines 2847, 2897 and 2918. The live synthetic reviewer at test_review_tool.py line 2589 requires separate selection. None of these skips was a required fixture. The two paired catalog tests and two upgrade cases are in SHIP. The six packet cases, one panel case and one replacement route case are in SCRATCH. Giving the latter a private temporary directory outside the home tree prevents inherited agy configuration. Ruling 006 specifies affected verification in place of a third full run. No green full run is claimed.
