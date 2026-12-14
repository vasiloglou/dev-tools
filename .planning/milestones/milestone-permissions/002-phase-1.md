---
milestone: milestone-permissions
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-12-13
gates:
  - command: "\"$X\" \"$S/workflow-routing/scripts/setup.py\" resolve --project . --harness codex --requested milestone"
    exit: 0
    output: "milestone"
  - command: "\"$X\" \"$S/components/scripts/ontology_admission.py\" --root . start --kind phase --target milestone-permissions/phase-01"
    exit: 0
    output: ""
  - command: "\"$X\" \"$S/commit-checks/scripts/install.py\" --phase-readiness --root . --target origin/main"
    exit: 0
    output: ""
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" begin --target origin/main --state \"$N/phase-1-reach-start.json\""
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_permissions.py tests/test_plugin_parity.py -k milestone_permissions -q --tb=line"
    exit: 1
    output: "52 failed, 83 deselected in 0.06s"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write"
    exit: 0
    output: ""
  - command: "\"$X\" \"$C\" check --base HEAD --pending \"$J/p1-responses.msg\""
    exit: 1
    output: "check: 1 commit(s) checked after HEAD, 1 refused"
  - command: "\"$X\" \"$C\" check --base HEAD --pending \"$J/p1-responses.msg\""
    exit: 0
    output: "check: 1 commit(s) checked after HEAD, 0 refused"
  - command: "\"$X\" \"$T\" run \"$N/reviews/phase-1-r1\" --reviewer claude --wait"
    exit: 0
    output: ""
  - command: "\"$X\" \"$T\" sanitize \"$N/reviews/phase-1-r1\""
    exit: 0
    output: "review.md: nothing to replace"
  - command: "\"$X\" \"$T\" status \"$N/reviews/phase-1-r1\""
    exit: 1
    output: ".planning/milestones/milestone-permissions/notes/reviews/phase-1-r1: phase review by claude (claude-fable-5-2), done, 4 finding(s) in the ledger"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'milestone_permissions and (permissive_probe or permissive_non_commit)' -q --tb=short"
    exit: 1
    output: "6 failed, 90 deselected in 46.75s"
  - command: "git fsck --connectivity-only --no-dangling --no-reflogs HEAD ab3a259a origin/main"
    exit: 0
    output: ""
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-1 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-1 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 27 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-1 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-1 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 43 observed usage row(s)."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-1 --harness codex --session REDACTED"
    exit: 0
    output: "Phase entry check exited 0."
  - command: "usage_capture.py check --repo WORKTREE --journal PRIVATE --milestone milestone-permissions --phase phase-1 --harness codex --session REDACTED --completed REDACTED"
    exit: 0
    output: "Phase completion check exited 0 with 39 observed usage row(s)."
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_permissions.py tests/test_plugin_parity.py tests/test_toolchain.py::test_shipped_entry_inventory_smoke -q"
    exit: 0
    output: "136 passed in 694.39s (0:11:34)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_release_plugins.py tests/test_ci_local.py -k parity -q"
    exit: 0
    output: "60 passed, 11 deselected in 456.60s (0:07:36)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_plugins.py -q"
    exit: 0
    output: "358 passed in 348.80s (0:05:48)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py -q"
    exit: 0
    output: "10 passed in 22.07s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 178 paths, 44 executable pairs, 0 skipped, sha256=5df2f1160ee0f8c7d0b3fb16ea9ddd6c0b2e9a086a0633362cb6432b4fcac928"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.15 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base ab3a259ab5d5940510f351c4982ada16ea2a0d4e --strict"
    exit: 0
    output: "changed against ab3a259ab5d5940510f351c4982ada16ea2a0d4e (ab3a259): 38 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-1-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "444b6551c3c8c51f6ece8534679e962e846f58dac7d58a67b54475627edf02c1 devtools/release_plugins.py supply a disposition and replay scenario"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-1-reach-start.json --summary --output \"$g/reachfinal.json\""
    exit: 0
    output: "enforced local: 3 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 1
    output: "enforced cumulative: 3 obligations, 3 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "enforced cumulative: 3 obligations, 0 missing"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base ab3a259ab5d5940510f351c4982ada16ea2a0d4e"
    exit: 0
    output: "check: 3 commit(s) checked after ab3a259ab5d5940510f351c4982ada16ea2a0d4e, 0 refused"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py -q"
    exit: 0
    output: "10 passed in 28.87s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: ""
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 178 paths, 44 executable pairs, 0 skipped, sha256=b3e0cc14f77c9ba2861310339ab043905ee6d957db72fa588d2f2c6e17b611c8"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.15 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base ab3a259ab5d5940510f351c4982ada16ea2a0d4e --strict"
    exit: 1
    output: "git ls-tree -rz ab3a259ab5d5940510f351c4982ada16ea2a0d4e -- .: error: Could not read 37a9e0ca313513282b11a721924239748dca2d6d"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_permissions.py tests/test_plugin_parity.py tests/test_toolchain.py::test_shipped_entry_inventory_smoke -q"
    exit: 0
    output: "142 passed in 430.27s (0:07:10)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_release_plugins.py tests/test_ci_local.py -k parity -q"
    exit: 0
    output: "60 passed, 11 deselected in 360.18s (0:06:00)"
  - command: "\"$X\" \"$S/components/scripts/components_index.py\" changed --base ab3a259ab5d5940510f351c4982ada16ea2a0d4e --strict"
    exit: 0
    output: "changed against ab3a259ab5d5940510f351c4982ada16ea2a0d4e (ab3a259): 48 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-1-reach-start.json --summary --output \"$g/reach.json\""
    exit: 1
    output: "f0aebe6c780034b9035ace3878f22de73980f8c4bce7801d1e7771da3684c2f4 devtools/release_plugins.py supply a disposition and replay scenario"
  - command: "\"$X\" \"$S/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/milestone-permissions/notes/phase-1-reach-start.json --summary --output \"$g/reachfinal.json\""
    exit: 0
    output: "enforced local: 3 obligations, 0 missing"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "enforced cumulative: 3 obligations, 0 missing"
  - command: "\"$X\" \"$S/coders/scripts/coders_tool.py\" check --base ab3a259ab5d5940510f351c4982ada16ea2a0d4e"
    exit: 0
    output: "check: 5 commit(s) checked after ab3a259ab5d5940510f351c4982ada16ea2a0d4e, 0 refused"
  - command: "\"$X\" \"$C\" check --base ab3a259ab5d5940510f351c4982ada16ea2a0d4e --pending \"$J/p1-record.msg\""
    exit: 0
    output: "check: 5 commit(s) checked after ab3a259ab5d5940510f351c4982ada16ea2a0d4e, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "CI when the numbered close record reaches main"
  reason: "Focused tests and installed parity cover each phase"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 830c19135d5a590bbfaaf643c2f265a72531fd849ed25b4470a9c6693b2a2e6b
  - path: .devtools/components/decisions/2226a2bcb01b482291ad4355ca16a2cc.json
    sha256: 8a15093bbb5b2455cbf96b4b105f927658a3d958333f29aeedc2f2900886cf8e
  - path: .devtools/components/decisions/b0f2c53a747040f99de476ff50759e0a.json
    sha256: e2cfdd979f952de392958cb2627dcd9c3d64e8bc3a8998c07e4dba2e9882ee84
  - path: .devtools/components/graph.md
    sha256: ce198740c68500a1668e454f3acaed7e97746f49a0155a0f4e706997006f167a
  - path: .devtools/components/receipts/04a371f1f65f42cab27cf72490671e36.json
    sha256: 25e4846b7227ad5b1ebac03ef8738fd65d17f901caaf25aad95d578773aba9c5
  - path: .devtools/components/receipts/1d6a4ae2fd4a4fe48a529f0482896c51.json
    sha256: 653262bfb25909017ed2fd3f8292041d7d1e0ea399bb9188c9fbb317112f3c92
  - path: .devtools/components/receipts/1fa46674c4df4b298c9c8baf7a77bd44.json
    sha256: fc4878242c06295b01e8aa05744bde982405796f6d5b041ba85fc0fb0d803ad3
  - path: .devtools/components/receipts/3f10a57a4d7b4c04888ea84b597e501a.json
    sha256: 967093f8ff10154d9b738b4c241ff80b7f617f40e6f8bb06a0649395fc12c79d
  - path: .devtools/components/receipts/578a310346ee427ebeb0df8ca112915a.json
    sha256: 0c4e71ed3f416563ea5ab0823e541e652609b004902a391306a1bfc51bf961d5
  - path: .devtools/components/receipts/8506c78bd8964cecb45e1409aad3c526.json
    sha256: 9908daf31b95201ead67c7bd45789e7dc60cb59c2205072c1e6b61c00deaacd3
  - path: .devtools/reach-evidence.json
    sha256: f3aa785120d0e11d603420ba54b7f547075c3e6b20b1d3ac88d1b1b243b2d7d2
  - path: .planning/milestones/milestone-permissions/001-plan.md
    sha256: f6ec5408b486914f6d5cbd5de32fb6bdd84b0eb6aac705c95a64f81c99afaf83
  - path: .planning/milestones/milestone-permissions/evidence/phase-1-reach-final.json
    sha256: a5359ccd971a981b39879ce3603df2657c893202c7ae7cf31c384693af9115de
  - path: .planning/milestones/milestone-permissions/evidence/phase-1-reach-initial.json
    sha256: ddcefa83f1651b401cda1d3a88d030e5688ada5cec1ec22f58eec0c26ba2853b
  - path: .planning/milestones/milestone-permissions/evidence/phase-1-reach-repair.json
    sha256: 77b6a60668c388c54ef6d11a623f25df52de984d49bc59270f1e441a4e76c844
  - path: .planning/milestones/milestone-permissions/evidence/phase-1-reach-replay.json
    sha256: e999ac31fc839e9a8efbc4ef8bc2bc59563037060b0ff4019dc45ca32c0f8c5e
  - path: .planning/milestones/milestone-permissions/notes/auto-intake.md
    sha256: cf6dd5198673c23df452a6d972be29d1216f7b3111f4c146040166d1d5bc8671
  - path: .planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md
    sha256: e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513
  - path: .planning/milestones/milestone-permissions/notes/phase-1-answers.md
    sha256: 38b2c3ddaf0a6253750f2dadaf9fdc897a9344afbbfb6585e74dcf15884766b3
  - path: .planning/milestones/milestone-permissions/notes/phase-1-corpus/README.md
    sha256: 0663f54c33cfafddb19b14ce053484ec6046a41ab7ae0a8346a5155bfb8ed8c3
  - path: .planning/milestones/milestone-permissions/notes/phase-1-reach-start.json
    sha256: aa7614865160deee008f176dd3f3fb5203a820bebc88c409c35fee30d1937162
  - path: .planning/milestones/milestone-permissions/notes/phase-1-readiness.json
    sha256: e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37
  - path: .planning/milestones/milestone-permissions/notes/phase-1-review-ruling.md
    sha256: 6d2d9ff86fd3a26d1a668cdfb0db7629436d54a1da632ea029e3fd27a19fbbed
  - path: .planning/milestones/milestone-permissions/notes/phase-1-ruling.md
    sha256: 2b6e9fc39f527fa26a99e29e53cd93959c4d56863036445d016f79b957ba519e
  - path: .planning/milestones/milestone-permissions/notes/phase-1-spec.md
    sha256: b1adf99c51fc26bdfb5be41a0978fc0756a88e6d1547cdfd4522860f548d7ff7
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-1-r1/BRIEF.md
    sha256: de4ffe15a09765b379d3ab9713ea1d92c9e4b6cea8fa062cc399aecc0c0911ba
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 7ab1156c14a7521aba514bed5883f120d36fc577466c39cc64c758a471f72f1b
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-1-r1/brief.json
    sha256: 03ca0b20bdcf90af422212f66760ebe6caebd0fed6fe319c2e73d54144d2617c
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-1-r1/diff.patch
    sha256: fbb6e78893ca81061a0c60b68cd2a96cf76d561f3b7c13d59108efb4603f91c8
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-1-r1/review.md
    sha256: 7d0a2feca51ce0d0d2dbab53122859a1ededcff1382db4b9c991a7d8c90d7667
  - path: .planning/milestones/milestone-permissions/notes/reviews/phase-1-r1/run.json
    sha256: 02439a0cce0aedf48c70237d07845c57cd01edbc1267a13090c93bb873ce177f
  - path: .planning/milestones/milestone-permissions/notes/reviews/plan-r1/FINDINGS.md
    sha256: c679a486dfd21f1991e77d310a00fb7aacd935dbc2857988c9d78c4db6806f5c
  - path: devtools/PLUGIN_VERSION
    sha256: 83d303e6b26d4650921ff1388729c76bb1397419877ffcf30cb403e2a5501421
  - path: devtools/ci_local.sh
    sha256: f6411e5826084ce296a131fce8ddae0e6a2a1cfd15932df925c313ecb3155cc2
  - path: devtools/plugin_inventory.json
    sha256: 5f7a389915d79336a09bb8707076fa6191407b0774b86b2f50811f91b0a666e9
  - path: devtools/plugin_parity.py
    sha256: 8ceb580c0740443e93e92e728ee12af9872ad181f2ac863b548909631bba9647
  - path: devtools/release_plugins.py
    sha256: 664239e54a3bc2ea9dabf77adad710ecced6add168dc65408622650d6ef9ddbf
  - path: docs/milestone.html
    sha256: d4114824e93460e5f386743c4833134334ec9ab2523ef6af56a01c5bb977f64b
  - path: skills/milestone/process-phase/scripts/milestone_permissions.py
    sha256: db45398235a413165e6adb7c1b478f14f193c5f911cd43dc958f541656dcbe1d
  - path: tests/fixtures/plugin-parity/cells.json
    sha256: c86e1fa257b4c575f29b03bcec97d6e5d0d9671cb1cf7ee63e49075c2cb79959
  - path: tests/test_milestone_permissions.py
    sha256: 157a51f66228ee35464255f431e782e1fe8cc04ea4811617d92aea0f8e501692
  - path: tests/test_own_index.py
    sha256: 896d918ddcc40b15701833b675793ad4ac789d6e452316a1336d76ffb1e40af2
  - path: tests/test_plugin_parity.py
    sha256: 74c47974843701221d47169c3f72d0cb6ac62d21f9266bbc1bbfb5bfbf580a6d
  - path: tests/test_plugins.py
    sha256: 17a8ba34f49020262735e1ae7062b1fe2a24b86fcf3bd55e25c53c7a6403d749
  - path: tests/test_release_plugins.py
    sha256: 64eee8201a11ae52701e48d5e79b3786d4112753c98c13782522b149c79c24ae
  - path: tests/test_toolchain.py
    sha256: f69c2681ea5fc2d08d5bfb54e410ff3df3bed28834a9e0cd4c67779733b0c72d
---

# Claim

The focused comparison, parity and smoke command exited 0 after repair. All six branch mutants and the paired non-commit mutant caused installed parity to exit 1. Five additional mutants failed the focused installed probe.

## What shipped

The [delegated ruling](notes/phase-1-ruling.md) bound the first 11 sections of the [spec](notes/phase-1-spec.md) at 4719d205. The appended implementation findings preserve that input and the approved answers. The phase base is ab3a259ab5d5940510f351c4982ada16ea2a0d4e.

- **1A.** The 83-line milestone_permissions.py validates exact built-in types, all fields, flags and every alternative, including rows after a match. It accepts 128 alternatives and refuses 129. Unsupported action names and other invalid inputs share one closed error.
- **1B.** Eligibility and omission precede comparison. A single closest complete row supplies the differences. Field positions break ties. Exhaustion adds the budget label once after selection. All C01–C16, every changed field combination and both tie orders are exercised.
- **1C.** The new module performs no I/O. The installed probe calls both entry paths on each side. Six mutations retain shared bytes while changing runtime behavior on one or both sides. The independent catalog and release callers require 178 paths and 44 executable pairs, 8 solo and 12 dual controls, zero skips. The 168-path baseline, transitional maps and workflow pin remain unchanged. Both plugins are at 0.2.15. The site explains the limit.

The red harness at ede50ca1 covered 45 helper cases, six mutation prerequisites and one probe registration. All failures named missing artifacts. f0416feb added the implementation, count and catalog consumers, release pins and documentation. The new test file has 223 lines. Generated products account for 334 insertions in six files. The index, receipts and decisions account for 607 insertions across twelve files. The index entries milestone.permissions, plugins.parity and plugins.release explain the new behavior and invocation edges.

## Gate output (verbatim)

The commands, exits and verbatim summary lines are in the front matter. X is dvtm 0.2.14's bin/dvt-python, S its skills directory, T its review helper, N this milestone's notes and g a private output directory. The release diagnostic has its own exit convention.

The owner authorized a single supervised Codex driver at a time. A fresh arm, submit, entry, matching stop and completion were required for each turn. The completion checks observed 27, 43, 39 usage rows respectively. Private traces, identifiers, journal, counters and complete raw logs are outside Git. The checks establish these turns only.

The first selection ran 136 comparison, parity and smoke tests. Release and CI checks ran 60 tests with 11 deselected. Sync and plugin tests ran 358 and the graph consumer ran ten. All four focused commands exited 0. The earlier release diagnostic omitted untracked plugin additions. The committed status exited 1 for a ready candidate, as selected.

The initial reachability and range checks identified the same three missing investigations at 355cf238. The original parity routing loop and skipped-cell increment remain intact. The release guard changed the required summary counts. 15b81967 records the three dispositions. The staged replay and committed range both exited 0 with three obligations and zero missing. Build-root replay alone does not execute the parity or release functions. Their focused tests exercise them directly. The pending coder check first refused the reach evidence for missing attribution. It exited 0 after recording the coordinator attribution. The implementation driver wrote the tests and product. The coordinator handled the verification evidence separately.

## Independent review

The [review](notes/reviews/phase-1-r1/review.md) requested changes against 355cf238. Claude Code checked all 39 digests, compared randomized cases, confirmed copy equivalence and ran build, parity and index checks. It could not run pytest or rebuild mutations. The coordinator rebuilt a disposable mutant with both providers accepting every non-commit action. An exhausted review matched and parity exited 0. The first attempt omitted builder inputs and produced no behavioral evidence.

The [ledger](notes/reviews/phase-1-r1/FINDINGS.md) records all four findings and the [delegated response](notes/phase-1-review-ruling.md). Six regression tests failed against the earlier runner. 5ee6f266 hardens the probe against those six mutations and narrows the branch assertion to the correct direction. The focused 13 tests exited 0. No comparison, catalog or approved oracle changed. The review helper status exited 1 because six files changed after review. The authorized follow-up is for blocking repairs. No second opinion was obtained for hardening.

The first post-repair component comparison hit an unreadable Git tree. The exact tree and its objects were readable on retry and connectivity exited 0. Two concurrent pytest selections lost their parent before producing an exit. Neither supplies evidence. Both were restarted. The strict comparison exited 0. The repair changed the blob IDs, requiring new investigations of the same three arms. The final phase and range checks exited 0 after updating the evidence at 0c2f2252. The generated plugin payload was unchanged, so the earlier sync and plugin selection still applies.

## Refactoring review

None needed. One field table and one row validator serve the five actions. The ranking expression operates on positions, keeping ordering and the exhaustion rule separate. The small installed probe uses the existing loader and observation checks. The test rows and independently reviewed catalog remain separate so a schema error in the product cannot supply its own expected answer. No refactor deferred.

## Boundary

One reviewer is one reviewer. The opinion covers only the bytes in the brief. The later reach evidence and this record have no review opinion. No enrollment, key custody, signature verification, persistence, clock or expiry handling, host trust, prompt rendering, launch, spending, local commit authority, hook migration or driver authorization follows from these comparisons. The measured driver checks apply only to this implementation. No native hook firing, provider billing, release publication or full CI result is claimed.

## Open questions

The plan assigns owner proof and recovery to phase 2, native capture limits to phase 3, enforceable spend and commit boundaries to phase 4 and user-facing decisions to phase 5. Phase 5 must resolve F2. How can intake show the fewest necessary changes when the nearest alternative and an exhausted budget together produce two labels? It may never combine permissions across rows.

## Refuted premises

A pair of matching installed copies can agree on a wrong answer that the initial two checks do not cover. The pre-repair six failures and the paired M2 rebuild refute the broader claim in phase-1-r1/BRIEF.md. The findings ledger and review ruling above bind that result. Claim coverage only for the demonstrated controls.
