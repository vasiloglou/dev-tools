---
milestone: held-by-checks
station: phase-6
skill: process-phase
scope: phase-6
date: 2026-11-29
gates:
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-6-corpus/check.py (fef2b15)"
    exit: 1
    output: "phase-project.devtools.toml: git commit exited 0 and created src/myapp/unassigned.py"
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-6-corpus/check.py"
    exit: 0
    output: "phase-project.devtools.toml: hook reported no component for src/myapp/unassigned.py, preserved HEAD, then accepted the assignment\nmilestone-project.devtools.toml: hook reported no component for src/myapp/unassigned.py, preserved HEAD, then accepted the assignment"
  - command: "python3 skills/commit-checks/scripts/install.py"
    exit: 0
    output: "Git commit checks installed at skills/commit-checks/hooks; GND: gnd 0.6.0"
  - command: "python3 skills/commit-checks/scripts/check.py --range fef2b15..6dc71ba"
    exit: 0
    output: "all four phase commits checked; component index and applicable search exited 0"
  - command: "pytest tests/test_commit_checks.py -q (after review)"
    exit: 0
    output: "24 passed in 29.79s"
  - command: "pytest (public unavailable-judge controls for launch, phase transitions and takeover)"
    exit: 0
    output: "3 passed in 15.78s"
  - command: "pytest (sync, GSD migration, plugin and CI parity before review)"
    exit: 0
    output: "214 passed in 54.90s"
  - command: "pytest (initial review and prior project suites after the shared fixture correction)"
    exit: 0
    output: "276 passed, 3 skipped in 246.47s"
  - command: "pytest tests -q -rs (while the implementation fixtures were changing)"
    exit: 1
    output: "1 failed, 840 passed, 3 skipped, 39 errors in 524.93s (0:08:44)"
  - command: "pytest tests -q -rs (while the after-sync repair was being applied)"
    exit: 1
    output: "881 passed, 3 skipped, 2 errors in 546.41s (0:09:06)"
  - command: "uv run --no-project --with pytest python -m pytest tests -q -rs (isolated checkout of repaired source)"
    exit: 0
    output: "902 passed, 3 skipped in 557.69s (0:09:17)"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "(no output)"
  - command: "python3 skills/milestone/process-phase/scripts/review_tool.py status .planning/milestones/held-by-checks/notes/reviews/phase-6-r2"
    exit: 1
    output: "done, 7 finding(s) in the ledger; repaired bytes postdate review"
  - command: "python3 devtools/release_plugins.py status"
    exit: 1
    output: "0.1.21 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
    output: "6 examples judged"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
    output: "18 examples judged"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
    output: "42 examples judged"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --branches --require"
    exit: 0
    output: "2 examples judged"
evidence:
  - path: .planning/milestones/held-by-checks/notes/phase-6-spec.md
    sha256: a42c24dde9bec435ba3b98f0ebff32db215a23a4fe101db48cfa0136a9f42e35
  - path: .planning/milestones/held-by-checks/notes/phase-6-spec-gate.md
    sha256: 9f6ddf5f70682bf6d35c344db81273cb23492abc9d3393b22c907e4f183d023f
  - path: .planning/milestones/held-by-checks/notes/phase-6-corpus/check.py
    sha256: daa6f7da86f33097772fad3871cc31d7abbd896fe53c4c1a5e9d945bd8ead4e2
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-6-r2/BRIEF.md
    sha256: 2bd2bd425900133bdf6f6cf92d74f6014c53448c1a6bd9b44a640864b522df07
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-6-r2/brief.json
    sha256: c819ba5c54d38af56250f3fd1b6cb7f158816dd6039b584d0a8c08f82bed332e
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-6-r2/diff.patch
    sha256: 684ea5518a95092357eecb9f51bba01afadf9ec19822cc4a7ebcf47e042ec16f
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-6-r2/review.md
    sha256: c066d455a4b903e8bff45939c8dcd6cac12bd0c793361251a22d98da802bc25c
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-6-r2/run.json
    sha256: 0f02d6f0d9b4bbc3165683a1227218fbe0ef0bb978ed1406788aa9db793fdf49
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-6-r2/FINDINGS.md
    sha256: a1816ebecc2fc32cb38ecc0f140f99db1da20c2f10457446325ee4fdb39ec527
  - path: skills/commit-checks/SKILL.md
    sha256: a0927e22b51c9eb34d57e82e82de8581d2f6a7d1f56ab6792bdcf7d1e91ffc9f
  - path: skills/commit-checks/hooks/pre-commit
    sha256: 1c2310bf4d5c43c9afde6e976269c9fe00a4f8ae53b845b20add413aa8023049
  - path: skills/commit-checks/scripts/install.py
    sha256: 08f7ad51cebc24a5a37af876a0544412a8bd7cbc144679bb91bf63042ba1e20a
  - path: skills/commit-checks/scripts/check.py
    sha256: cb09cfccbeb5fbf6b0cc07c1a26fbff0e37c1d58eddd47ed7d502f6386f66cb2
  - path: skills/dev-handoff/scripts/handoff.py
    sha256: bd815148df47eed83d100592514f0c610aa6ef0ef02ad116fc35b33c7ed2a3e0
  - path: examples/phase-project.devtools.toml
    sha256: 305005be4fe3747f6278a0854f3472f42a41a7b2b3739c8e475d6bb148d75a75
  - path: examples/milestone-project.devtools.toml
    sha256: 8bae507124e6cc3670cac06bfbe72c4112f8f44d28e59de747f978c1bb867f0c
  - path: examples/components-check.yml
    sha256: e1f1a6f155815f13e0923db4417f483d9eb0e8782ef5c80e92d2f625d4f78a49
  - path: tests/test_commit_checks.py
    sha256: 43c80fef5385b83ad45e2b9c3ee9cf523ac2679ed3cc73d0d940197128d8f545
  - path: tests/test_commit_install.py
    sha256: b730331d3aedc3b6b0e1cf5502fe2fdb29d1df2f40a24d15b8050f1e818de42c
  - path: docs/adopt.html
    sha256: ce2b92b07a10c02222ed8efb4348ff7f15e615acbb73c9337837ae318dc48883
  - path: .github/workflows/gates.yml
    sha256: c0703d6db57d64484900f68703995245f3a99d4587c5f57f0775f302c3531744
  - path: devtools/ci_local.sh
    sha256: 3803114b3f7d997935486599e57a01674ba09766ac7cc440d449946bd4ca6694
  - path: devtools/PLUGIN_VERSION
    sha256: b436859fb641d04afbc4796b5df155639d6685280c4a0e8fe8791363d977f222
---

# Installing the checks

PR 66 merged at `fef2b15` after all three GitHub jobs succeeded at its approved head `1ec5dfc`. The owner authorized the one-time review bypass for that head. Phase 6 began at the merge with `auto=true`. The owner authorized local commits, parallel Codex agents, read-only independent Claude Code review and publication after local CI.

The first phase 6 commit, `a829712`, recorded the failing control before implementation. The phase example allowed a staged unassigned module into Git. The next commit recorded the component search and the decision to reuse the existing index and rule judgments.

## Delivery and gates

Both example configurations install a pre-commit hook and a pull-request workflow. The acceptance fixtures exercise the install through sync and the actual Git commit command. With the delivered equipment staged, the hook rejected an unassigned module and accepted the corrected catalog. Running the command read from the delivered workflow refused a range with a bad first commit even after a later commit repaired it. The adoption page uses output from that public route.

The additional controls exercise retained hooks, opt-in upgrades, fresh clone diagnosis, unavailable GND judgments, staged overrides and the distinction between local phase branches and shareable PR history. The staged gate uses a private index and the range gate judges commits against their own parents. Dev-tools enabled its own hook and search requirement and committed the new scripts through that hook. Both plugins include the executable hook at version 0.1.21.

The isolated full suite on repair commit `6dc71ba` exited 0: 902 passed, 3 skipped in 557.69s (0:09:17). Earlier full runs overlapped changes to shared fixtures and the installer CLI. The final gate used an immutable checkout.

## Independent review

The first review launcher exited 1 before it supplied a prompt to Claude Code. Its saved output is empty. The driver corrected the argument delimiter and repeated the launch with read-only Read, Grep and Glob access. Round 2 reviewed `5beb714` in an isolated checkout. The driver checked all 64 byte hashes named in the brief. Claude Code did not execute tests. The [findings ledger](notes/reviews/phase-6-r2/FINDINGS.md) records reproduction, disposition and verification for each of the seven numbered findings.

Commit `6dc71ba` repairs the seven findings. Public regressions cover existing and manually integrated hooks, durable plugin companions in fresh clones, strict component change checks, unrelated historical modules, GND wrappers, the strengthened acceptance control and custom-destination doctor reporting. The driver ran the repaired gates. The independent reviewer read the earlier snapshot.

## Refactoring review

The hook delegates to one staged/range runner. Both routes share requirement discovery, configured commands and override checks. Installer and doctor reuse the GND readiness probe. Existing index and phase commands own their respective checks. The new runner owns the Git view and the interpretation of subprocess exits. The public fixtures cover both adoption configurations and use only local stand-ins for launch tests.

## Refuted premises

A successful sync in one clone does not configure Git in its next clone. The delivered doctor reports the new clone’s local state. A corrected tip can conceal a failing earlier commit. Local branch status differs between two clones at the same head and cannot supply a reproducible pull-request gate.

## Open questions

The phase pull request supplies the GitHub workflow run. The milestone close reviews the full delivery against the plan, sweeps open questions and records any residuals. Merge, closure of issues 54 and 55, and a plugin release are owner actions.
