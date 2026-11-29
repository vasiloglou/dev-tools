---
milestone: agent-quality
station: "phase-6"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-6
date: 2026-11-29
gates:
  - command: "python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base 0a818f2 --pending /private/tmp/agent-quality-phase6-record.msg"
    exit: 0
    output: "check: 3 commit(s) checked after 0a818f2, 0 refused"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base 0a818f2 --strict"
    exit: 0
    output: "changed against 0a818f2 (0a818f2): 30 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_coders.py -q"
    exit: 0
    output: "103 passed in 102.38s (0:01:42)"
  - command: "uv run --no-project --with pytest python -m pytest tests -q"
    exit: 0
    output: "712 passed, 3 skipped in 311.86s (0:05:11)"
  - command: "Compare primary state and evidence digests, apply the saved patch in a separate disposable checkout, then run python3 -B -m unittest -q"
    exit: 0
    output: "Replayed saved patch in a separate scratch checkout. Task tests exited 0."
  - command: "Replay the original brief and retained patch through the repaired trial runner in a fresh dirty fixture; compare primary state, measurement and import"
    exit: 0
    output: "Primary rounds: 1 trial runs: 1 patch: 75eed59e2099c46dcf3e94b5773d74124d264edab99257fa64ac1681d096a7a3"
  - command: "uv run --no-project --with pytest --with 'get-nick-done[synth]==0.4.0' python -m pytest tests/test_tools.py -k suggestions_and_generated_cases_with_newer_gnd -q -rs"
    exit: 0
    output: "1 passed, 212 deselected in 9.69s"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_tools.py -k rules_are_tested_on_their_own_examples_with_real_gnd -q"
    exit: 0
    output: "1 passed, 212 deselected in 13.93s"
slow_gate:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  exit: 0
  output: "712 passed, 3 skipped in 311.86s (0:05:11)"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: ecfcb68596600d02433663ac4beede4a7bc91e41694ce800cbce603d209e88db
  - path: .devtools/components/modules/skills.md
    sha256: 6c4059bd7c4666c498fff34fd9eb70ff41f723a172556795df37cd5a3ac5f78e
  - path: .planning/milestones/agent-quality/README.md
    sha256: 5659c46385b33d976b3e2e38ecedb5c383b9675222c5ec022b0ae4f7414ea497
  - path: .planning/milestones/agent-quality/notes/phase-6-gate.md
    sha256: 6f1f24920624f482926270deb074c9cbd9fa21c3c2fa94f5de529246441a397c
  - path: .planning/milestones/agent-quality/notes/phase-6-spec.md
    sha256: 478cd8c1b98952f1fe041fa1adec596371e6bee74193e997fa59c3c97aca05d6
  - path: .planning/milestones/agent-quality/notes/phase-6-trial.md
    sha256: fd0e399127ef3f1858dd22b6c58775ce1543353c22546d7f0ca1a4be5158607f
  - path: .planning/milestones/agent-quality/notes/reviews/phase-6-r1/BRIEF.md
    sha256: bdf702e7180017c881760c41a113a9f01cf324d21a393b4a333a86ea58e33f9c
  - path: .planning/milestones/agent-quality/notes/reviews/phase-6-r1/FINDINGS.md
    sha256: 645ecd535bde740d3d30171dea64933456dc0211b8994e93dc8840431ecb9877
  - path: .planning/milestones/agent-quality/notes/reviews/phase-6-r1/brief.json
    sha256: 8f59910699137752f3b90b6a2a09019103baf7d11baafcc343a466a264eca791
  - path: .planning/milestones/agent-quality/notes/reviews/phase-6-r1/diff.patch
    sha256: d0bb62703b835a1bbd3880529059b842e2229676e483be00bf39cb90d960ccba
  - path: .planning/milestones/agent-quality/notes/reviews/phase-6-r1/review.md
    sha256: 696beb37efb8e54a704c32f73701b8ec9b8b048e6614f684f0a4104e5ea30297
  - path: .planning/milestones/agent-quality/notes/reviews/phase-6-r1/run.json
    sha256: ecdb207bad381a6778c2bd518817a49bf18239ff7e98da35f56e4c7a185a681b
  - path: README.md
    sha256: 96a15decf089a1af3f4acb80cd25d1ab76eff5dea75768f34e22dc8723d6bcbc
  - path: devtools/PLUGIN_VERSION
    sha256: e0a25b3b7adde370a854cb1b4866bdc4b565236f0ee65dcdb1b7cd1bc3b6f071
  - path: docs/coders.html
    sha256: 9de91b0a6302e5fbab9faae8b0fa3b49bd0716e6704ec6fae4f1854360ac3c5d
  - path: docs/milestone.html
    sha256: aabaebad1946d250db20dc33a8a47dd718849f08774142a70be81f707780978b
  - path: docs/phase.html
    sha256: a49d43d1faa96cceb4a0e7748c9bab834f485dde2ae9f4c566d0239f5b750437
  - path: plugins/dvt-milestone/.claude-plugin/plugin.json
    sha256: ab2569ac1730d07328be29ad4b083e334063585adbe15b0cc459a7d66faca205
  - path: plugins/dvt-milestone/skills/coders/SKILL.md
    sha256: 748f45830e065cae9fed25e6a3f20a60931c0ade542eb8f2cca7fe47d3301711
  - path: plugins/dvt-milestone/skills/coders/scripts/coders_tool.py
    sha256: 4374b65aa11c6dcc64eeca2a678625843a6e709a844ab2e540080696281618a1
  - path: plugins/dvt-phase/.claude-plugin/plugin.json
    sha256: f9e57163cba9768fe7e7e807d32a3d79e6e53461241aa2c9a010a718ff2af0d5
  - path: plugins/dvt-phase/skills/coders/SKILL.md
    sha256: 4963c71d597d6c8fd7a0b0dcb38b5c641ef4e68960b53f135446e51aba60d2e4
  - path: plugins/dvt-phase/skills/coders/scripts/coders_tool.py
    sha256: 4374b65aa11c6dcc64eeca2a678625843a6e709a844ab2e540080696281618a1
  - path: plugins/dvt-phase/skills/process-phase/references/implement.md
    sha256: f6d3c10d46d8ce00092a72cde2d4f046ef5cd2ec2e74f1139ae85f06ede962a0
  - path: plugins/dvt-phase/skills/process-phase/scripts/coder_pool.py
    sha256: 7d22c78fb0d6c9ff4d876efb07ba8d8752d8ebcf50b505610e13ec393a6f678d
  - path: skills/coders/SKILL.md
    sha256: 629a16ce3efaa42a05e4e9579373822c0c821cf47b1d077181e28b9bfeac9af7
  - path: skills/coders/scripts/coders_tool.py
    sha256: 4374b65aa11c6dcc64eeca2a678625843a6e709a844ab2e540080696281618a1
  - path: skills/phase/process-phase/references/implement.md
    sha256: f5028550b2eae33cd0dee4984065490dfc0ccc1c7e5150fbbd8ecd9ef7c5076f
  - path: skills/phase/process-phase/scripts/coder_pool.py
    sha256: 7d22c78fb0d6c9ff4d876efb07ba8d8752d8ebcf50b505610e13ec393a6f678d
  - path: tests/test_coders.py
    sha256: 8601211477bd7860ba63835fedab4e97ca7f051438c18277f2f39c91aa42a700
---

# Claim

A developer-local trials table selects a capped secondary coder run beside a primary task. The runner evaluates the same base, brief, scope and focused test in a disposable detached Git working tree. A separate supervisor import checks the result and patch and writes the trial rows to the phase ledger. Phase 6 uses the round schema and task identity from record 005 and the proved Qwen command from record 006. Delegated spec approval and the failing corpus are at b1cb489.

## Real trial

The owner authorized one paid qwen/qwen4-max trial. The supervisor announced the directory, capped the phase at one run and disabled the optional follow-up. The real stream identified qwen4-max. In its only round, the CLI, scope gate and two task tests all exited 0 in 29 seconds. The patch added seven lines; the primary added four. The disposable trial checkout was removed. Before importing, the primary HEAD, index tree, refs, worktree registrations and digests of all four pre-existing staged, unstaged and untracked files matched the before snapshot. The only new files were result.json and trial.patch under the announced directory. The supervisor imported the result and reproduced its comparison from the ledger. The saved patch also passed the task tests in a separate clean checkout.

The full measured row, base, before and after state and report are in notes/phase-6-trial.md. Patch SHA-256 75eed59e2099c46dcf3e94b5773d74124d264edab99257fa64ac1681d096a7a3. Transcript SHA-256 5e54ca9e83e8d2b37dea3bc5ff218725b8566812c5272e0a590aaddc7cb6ad60. The launch digest distinguishes the actual trial runner from later fixture-only changes. No further provider run is covered by the approval.

## Refactoring review and boundaries

The pool owns local TOML resolution. The attribution command calls it as a subprocess, reuses the existing scope gate and the lock and atomic replacement of the phase-4 writer. SQLite serializes reservations across concurrent tracks in the same Git checkout family. The cap includes imported historical rows. Failed or interrupted reservations persist. A new checkout with neither reservations nor saved history has no evidence about another machine’s spend.

Version 1 rows are still accepted. Version 2 stores explicit trial, CLI, scope and test information, including not run for a test that never starts. The report compares final trial outcomes and the paired primary line totals without affecting primary round counts. The trial has ordinary host process permissions. The primary fixture's round used a nominal zero-second duration; only the trial elapsed time was timed in this comparison. The result verifies a patch digest and reports what the supervisor measured; its digest does not authenticate an author. Private raw logs stay outside the phase branch. The real trial covered Qwen on this host; other outcomes and contention have fixture evidence.


## Independent review

Claude returned CHANGES_REQUESTED on the initial diff. The supervisor reproduced all four findings in six initially failing CLI regression cases. The fixes in a7c8895 cover supervisor test artifacts entering the coder tree, interrupted provider processes, unmeasured trial rows entering the success denominator, and scope-gate errors charged as scope refusals. All sixteen trial-specific fixture cases exited 0 after repair. The real trial remained a single paid session. Offline replay against the repaired tool reproduced the measured primary state, patch and outcomes. The phase review itself covered 8eb4b6e and did not supply an independent opinion on later repairs.

## Refuted premises and open questions

A test running in the trial tree was capable of polluting a subsequent round. The task test now scores a copy. A normal timeout handler was insufficient for supervisor interruption on POSIX. The final runner handles SIGINT and SIGTERM; an uncatchable supervisor stop may leave a temporary checkout and a consumed reservation. Unmeasured trials have unknown test outcomes and stay out of the rate denominator. These clarifications and the distinction between raw local transcripts and public result metadata belong to the close sweep.

The first full gate at the initial implementation exited 0 with 705 passed and 4 skipped. One of those skips was the host GND installation missing its synth extra. During a later full run on the repaired code the host GND executable disappeared between calls in an existing integration test: 1 failed, 711 passed and 3 skipped. The exact failing test exited 0 when rerun alone. The final full gate used a temporary PATH with the repository’s CI pin get-nick-done[synth]==0.4.0; it did not change the host installation. The three remaining filesystem fixtures require non-UTF-8 filenames that this host filesystem refuses.


## Gate output (verbatim)

Measured at `a7c8895b98b8cc9cbdfaaa31b5bb990611b12b4e` with the record commit pending.

```text
$ python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base 0a818f2 --pending /private/tmp/agent-quality-phase6-record.msg
check: 3 commit(s) checked after 0a818f2, 0 refused
exit 0
```

```text
$ python3 devtools/build_plugins.py --check

exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict

exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base 0a818f2 --strict
changed against 0a818f2 (0a818f2): 30 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests/test_coders.py -q
........................................................................ [ 69%]
...............................                                          [100%]
103 passed in 102.38s (0:01:42)
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests -q
........................................................................ [ 10%]
........................................................................ [ 20%]
........................................................................ [ 30%]
........................................................................ [ 40%]
........................................................................ [ 50%]
........................................................................ [ 60%]
........................................................................ [ 70%]
........................................................................ [ 80%]
........................................................................ [ 90%]
..............s.ss.................................................      [100%]
712 passed, 3 skipped in 311.86s (0:05:11)
exit 0
```

```text
$ Compare primary state and evidence digests, apply the saved patch in a separate disposable checkout, then run python3 -B -m unittest -q
Before and after maps are identical; protected files: 4
Verified patch: 75eed59e2099c46dcf3e94b5773d74124d264edab99257fa64ac1681d096a7a3
Verified transcript: 5e54ca9e83e8d2b37dea3bc5ff218725b8566812c5272e0a590aaddc7cb6ad60
Replayed saved patch in a separate scratch checkout. Task tests exited 0.
exit 0
```

```text
$ Replay the original brief and retained patch through the repaired trial runner in a fresh dirty fixture; compare primary state, measurement and import
Offline replay on final built script matched primary state, base, brief, patch, trial identity, added lines and three exits.
Primary rounds: 1 trial runs: 1 patch: 75eed59e2099c46dcf3e94b5773d74124d264edab99257fa64ac1681d096a7a3
exit 0
```

```text
$ uv run --no-project --with pytest --with 'get-nick-done[synth]==0.4.0' python -m pytest tests/test_tools.py -k suggestions_and_generated_cases_with_newer_gnd -q -rs
.                                                                        [100%]
1 passed, 212 deselected in 9.69s
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests/test_tools.py -k rules_are_tested_on_their_own_examples_with_real_gnd -q
.                                                                        [100%]
1 passed, 212 deselected in 13.93s
exit 0
```
