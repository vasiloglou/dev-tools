---
milestone: agent-quality
station: "phase-4"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-4
date: 2026-11-29
gates:
  - command: "python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base 46a6835 --pending /private/tmp/agent-quality-phase4-record.msg"
    exit: 0
    output: "check: 3 commit(s) checked after 46a6835, 0 refused"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base 46a6835 --strict"
    exit: 0
    output: "changed against 46a6835 (46a6835): 30 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_coders.py -q"
    exit: 0
    output: "83 passed in 25.90s"
  - command: "uv run --no-project --with pytest python -m pytest tests -q"
    exit: 0
    output: "692 passed, 3 skipped in 395.09s (0:06:35)"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_tools.py -q"
    exit: 0
    output: "210 passed, 3 skipped in 145.23s (0:02:25)"
  - command: "python3 <phase-plugin>/skills/coders/scripts/coders_tool.py report --phase-dir .planning/phases/04-quality (disposable fixture)"
    exit: 0
    output: "codex/m\t1\t1\t1\t1/1 (1.00)\t0/1 (0.00)"
  - command: "Concurrent round writes in a disposable repository: eight distinct task ids followed by four writers targeting one new id"
    exit: 0
    output: "independent writers [0, 0, 0, 0, 0, 0, 0, 0] duplicate writers [0, 2, 2, 2] complete rows 9"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_own_index.py -q"
    exit: 0
    output: "9 passed in 3.24s"
slow_gate:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  exit: 0
  output: "692 passed, 3 skipped in 395.09s (0:06:35)"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: f6e9756819df2df62b0576416d68abf8f879788e862df715bd2481c8ef4889cd
  - path: .devtools/components/modules/skills.md
    sha256: 8e086a417d25d6dcbd82f5b2fcb20e1745a2b3035c564eef1e4e89dae1e203df
  - path: .planning/milestones/agent-quality/README.md
    sha256: 0c183d4ba492c530941c32177a7e300c3939770a8f8cf461947278d031e26c84
  - path: .planning/milestones/agent-quality/notes/phase-4-gate.md
    sha256: 624170faab6995ed56f4dc4de5e7a68db054f772ac9ba135393e2332427b0e3e
  - path: .planning/milestones/agent-quality/notes/phase-4-spec.md
    sha256: df732beb660cd3e0d262c5c4e7a9a8dca4e1df3ff583264421f5a37d1a3ffea1
  - path: .planning/milestones/agent-quality/notes/reviews/phase-4-r1/BRIEF.md
    sha256: 8d4f615e1d3d77c0d59f6dc291525e7dd80d57e567466ee4fed0f250c712f7d5
  - path: .planning/milestones/agent-quality/notes/reviews/phase-4-r1/FINDINGS.md
    sha256: 2d010dd64f80e991fab38b482507c520a9b449751aeef9ce201e4b993f71e59a
  - path: .planning/milestones/agent-quality/notes/reviews/phase-4-r1/brief.json
    sha256: 0e3700b29a30da0bcbbc685f752d2e5499407fe2a7e512ab622514f2605db653
  - path: .planning/milestones/agent-quality/notes/reviews/phase-4-r1/diff.patch
    sha256: 349ee8a450b9783eb3c0fef44ae516eaccf78ad3c515eabb64e189a3df1cfdba
  - path: .planning/milestones/agent-quality/notes/reviews/phase-4-r1/review.md
    sha256: 59f89cda9ed8bd9225f5494a8c3210c28a95146961f3479af880aea0d982772d
  - path: .planning/milestones/agent-quality/notes/reviews/phase-4-r1/run.json
    sha256: f94858bf39179cd5c6f200ebbe07fbd3ae99dfafdb86e445880a67940075fe64
  - path: devtools/PLUGIN_VERSION
    sha256: 976e7492a0ab4e0e742f1c8af5c345fde0d450bfb22c01b0e40c4cf80a42cd10
  - path: docs/coders.html
    sha256: e1bb8b48b2eccae647f996639f0c99df555cf19492c2b48dd97c64e2f7b3aad4
  - path: docs/phase.html
    sha256: 5d5488f1d081b1a7d76f162d716e1104c3051829e634a1ad36711e1aaa3149be
  - path: plugins/dvt-milestone/.claude-plugin/plugin.json
    sha256: 5d5da980e2acce9d9e43a4612afe91dcb9dbdcd28e2a914298348fb133165bb5
  - path: plugins/dvt-milestone/skills/coders/SKILL.md
    sha256: f4566c677f3fcf448481b4ccf440b8e70f95542be8ea01dbfff2a678b18a6898
  - path: plugins/dvt-milestone/skills/coders/scripts/coders_tool.py
    sha256: b7ce368188654ef879966efcee9479b2212e43e41ac79429d99fb8a78a643ad2
  - path: plugins/dvt-phase/.claude-plugin/plugin.json
    sha256: 3bd73433f78632c10e466d6522f05b7c7248d128ebae22b80a03c267886a7657
  - path: plugins/dvt-phase/skills/coders/SKILL.md
    sha256: 427b743ee8f7eb2f5ec5cd241af5f908adc08be89a4aa9d2d773cdafdcbe5704
  - path: plugins/dvt-phase/skills/coders/scripts/coders_tool.py
    sha256: b7ce368188654ef879966efcee9479b2212e43e41ac79429d99fb8a78a643ad2
  - path: plugins/dvt-phase/skills/process-phase/references/close.md
    sha256: 790615afc22b3c7b2ecb41503d6cef9f9a79a65fee8391826fb1dffadc4f1bb3
  - path: plugins/dvt-phase/skills/process-phase/references/implement.md
    sha256: 86c53fc0de83c0c08b3b996f574f57d6ecf8d9ccc199e7d378c70163e83ac105
  - path: plugins/dvt-phase/skills/process-phase/scripts/codex_gate.py
    sha256: f66c5502612a195b449603952b08625325702cdf50f2c840b094629fe2dce861
  - path: skills/coders/SKILL.md
    sha256: 048d26a61c5ac6b84924f91a9a00e5e6f670e28cd68d2131aa08885bb89f63cb
  - path: skills/coders/scripts/coders_tool.py
    sha256: b7ce368188654ef879966efcee9479b2212e43e41ac79429d99fb8a78a643ad2
  - path: skills/phase/process-phase/references/close.md
    sha256: 198eca139efe1a05b1d17ab6d785262266516afc5705020d00928e33b1bbb7ff
  - path: skills/phase/process-phase/references/implement.md
    sha256: d5b3fee0e5ef8eb7b97d45acf3a01b22b7d5d2807ef499a06e22d55e6e34514e
  - path: skills/phase/process-phase/scripts/codex_gate.py
    sha256: f66c5502612a195b449603952b08625325702cdf50f2c840b094629fe2dce861
  - path: tests/test_coders.py
    sha256: e925850dd21af19f5717711d6ff6c3dd9442e11803654ea23eeb025329f44216
  - path: tests/test_tools.py
    sha256: 014cdddc8ab936914b898941373632afae43694609297217f2d26f5c832dcef2
---

# Claim

The phase workflow records a measured row for every primary coding round and joins the retained work to a project-unique Task trailer. A report with no rounds file preserves its previous shape. Phase 4 uses the identity and report established by records 002 and 003. Its delegated gate binds the spec and executable corpus. At 20c50a8 all three new corpus cases failed. At a1e70e5 they exited 0.

## What shipped

The optional scope-gate JSON output supplies the added-line count on refusals as well as acceptance. The versioned JSON Lines ledger admits independent primary and trial run keys, rejects duplicate keys without explicit replacement, and separates elapsed seconds from retention. The close check finds a kept task's unique reachable commit after a cherry-pick and matches the author trailers as a set. Tasks with the same commit subject remain separate. Phase metrics exclude trials and give first-round opportunities only to the first coder.

The generated site capture comes from a two-round disposable checkout. The committed plugin version is 0.1.13. The coders and phase pages, skill, implement and close references describe the new entry points.

## Independent review and refactoring

The Claude subscription review covered a1e70e5 and returned CHANGES_REQUESTED. Findings F1 and F2 reproduced in Git fixtures for supervisor touch-ups and a takeover after all earlier work was discarded. Both were fixed at 0038a4b by recording and measuring the supervisor's edit as a primary round. The reviewer accepted the implementation of P4.1–P4.9. F3 reproduced and was rejected: an extra blank line is an invalid JSON Lines record, and the error identifies the line. The repaired files have focused regression and full-suite evidence. They did not receive a second independent opinion.

The final changed-component gate called for an updated entry for the scope gate. Its description now includes JSON counts and violations. The dedicated project index suite exited 0 after that documentation change. The scope gate owns its measured numbers. The attribution script reuses its trailer parser and reachable Git history. The supervisor owns the phase file and writes under a common Git directory lock before atomic replacement. A disposable checkout with eight concurrent writers preserved all eight rows. Four writers racing for the same new key produced one success, three duplicate refusals and nine intact rows in total.

## Refuted premises and open questions

The existing human scope-gate output did not expose the added-line count for every refusal. The optional JSON form supplies it without changing existing output. A check driven only by the ledger also misses a task commit when its ledger is absent. A separate fixture first exited 0 incorrectly, then verified that absent and trial-only ledgers are refused and that tasks already recorded in another phase are recognised. These clarifications belong in the close sweep.

Phase 5 has its phase 1 prerequisite. The plan also requires the owner's choice of paid prove runs by coder. The available qwen, kimi and gemini executables were located and a scratch brief with initially failing tests was prepared. No provider implementation or trial was started. Phase 6 and close depend on the remaining phase records.


## Gate output (verbatim)

Measured at `0038a4bfa35890abd43eaca2abd96dbad2b9122f` with the record commit pending.

```text
$ python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base 46a6835 --pending /private/tmp/agent-quality-phase4-record.msg
check: 3 commit(s) checked after 46a6835, 0 refused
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
$ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base 46a6835 --strict
changed against 46a6835 (46a6835): 30 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests/test_coders.py -q
........................................................................ [ 86%]
...........                                                              [100%]
83 passed in 25.90s
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests -q
........................................................................ [ 10%]
........................................................................ [ 20%]
........................................................................ [ 31%]
........................................................................ [ 41%]
........................................................................ [ 51%]
........................................................................ [ 62%]
........................................................................ [ 72%]
........................................................................ [ 82%]
..................................................................s.ss.. [ 93%]
...............................................                          [100%]
692 passed, 3 skipped in 395.09s (0:06:35)
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests/test_tools.py -q
........................................................................ [ 33%]
........................................................................ [ 67%]
................s.ss.................................................    [100%]
210 passed, 3 skipped in 145.23s (0:02:25)
exit 0
```

```text
$ python3 <phase-plugin>/skills/coders/scripts/coders_tool.py report --phase-dir .planning/phases/04-quality (disposable fixture)
since: all history; repairs: 0; findings: 0
unknown standing lines: 0
primary rounds: 2, tasks: 1
coder	tasks	rounds	scope refusals	rounds/task	first acceptance
claude/stuck	1	1	0	1/1 (1.00)	0/0 (undefined)
codex/m	1	1	1	1/1 (1.00)	0/1 (0.00)
exit 0
```

```text
$ Concurrent round writes in a disposable repository: eight distinct task ids followed by four writers targeting one new id
independent writers [0, 0, 0, 0, 0, 0, 0, 0] duplicate writers [0, 2, 2, 2] complete rows 9
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests/test_own_index.py -q
.........                                                                [100%]
9 passed in 3.24s
exit 0
```
