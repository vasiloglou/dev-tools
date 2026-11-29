---
milestone: agent-quality
station: "phase-5"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-5
date: 2026-11-29
gates:
  - command: "python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base a30a23d --pending /private/tmp/agent-quality-phase5-record.msg"
    exit: 0
    output: "check: 3 commit(s) checked after a30a23d, 0 refused"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base a30a23d --strict"
    exit: 0
    output: "changed against a30a23d (a30a23d): 29 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_coders.py -q"
    exit: 0
    output: "87 passed in 31.30s"
  - command: "uv run --no-project --with pytest python -m pytest tests -q"
    exit: 0
    output: "696 passed, 3 skipped in 362.61s (0:06:02)"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_tools.py -q"
    exit: 0
    output: "210 passed, 3 skipped in 153.86s (0:02:33)"
  - command: "No-configuration coder_pool.py show against d878631 in three disposable PATH fixtures"
    exit: 0
    output: "available: codex,qwen,kimi,gemini identical bytes: 141 sha256: 3768f7c06b68d1820eaf767d13ccdb2133433cc62024b8fcd53f1fb86a10b41b"
  - command: "coder_pool.py show in the documented two-model pool fixture"
    exit: 0
    output: "  effective_tracks: 1"
  - command: "Compare d878631 and phase 5 coder_pool.py show --json for duplicate and malformed entries"
    exit: 0
    output: "['codex/gpt 5']: old=(0, 0), phase5=(1, None) (exit, effective_tracks)"
slow_gate:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  exit: 0
  output: "696 passed, 3 skipped in 362.61s (0:06:02)"
evidence:
  - path: .devtools/components/COMPONENTS.md
    sha256: 4116b95ff16970e65e3d651f08594ea423cc43d76d3938a654676e6809998d02
  - path: .devtools/components/modules/skills.md
    sha256: 06c220029321f7f7905609903fb9823cfd8130ef9aca964c0cc34bef150af7f8
  - path: .planning/milestones/agent-quality/README.md
    sha256: 95baa655058d243990ac70b67600bec84d3c75fe93a4747937041164da01fbdc
  - path: .planning/milestones/agent-quality/notes/phase-5-gate.md
    sha256: 668d75afe6ba0c371badb492fc4eb8dd2aae12c6cd6880ec7f56f07254794363
  - path: .planning/milestones/agent-quality/notes/phase-5-prove.md
    sha256: 00d042752e60ba444c8c972fe18c391c635092028d57329d8712a5cd7372409c
  - path: .planning/milestones/agent-quality/notes/phase-5-spec.md
    sha256: b00a10bfdf14237919943636e99299d787a1b5a04dbf509571d7371bf2e8d3ac
  - path: .planning/milestones/agent-quality/notes/reviews/phase-5-r1/BRIEF.md
    sha256: 1d3cb44be6ff8b4ff9a323a7e3c744005f5effd1645665ba002f0a872c91970b
  - path: .planning/milestones/agent-quality/notes/reviews/phase-5-r1/FINDINGS.md
    sha256: 4e51952357080f15883cbfda0488bd602e2ffc6bb85f679d64845cd7a32032ad
  - path: .planning/milestones/agent-quality/notes/reviews/phase-5-r1/brief.json
    sha256: 504354530acfc2ff40c69039c8021a4d6ee69d2c0c3a4c2ad335f79383b8aa53
  - path: .planning/milestones/agent-quality/notes/reviews/phase-5-r1/diff.patch
    sha256: d414bf3b0c7c0ee7c1c65390d2b3b06733992921b80d8afda6377e3977442b92
  - path: .planning/milestones/agent-quality/notes/reviews/phase-5-r1/review.md
    sha256: c375024ed37971f843a152b835d331780aa7e1401a97630990e00d26079f07b6
  - path: .planning/milestones/agent-quality/notes/reviews/phase-5-r1/run.json
    sha256: b169cae67a68cd05deaed0eaea7add6bda28319e2f7ff9fa0cc986cb4139a482
  - path: devtools/PLUGIN_VERSION
    sha256: 9940d4b5219de8404015bc18af844c88d7e9e9105682a5d47b1d369d027dbd25
  - path: docs/coders.html
    sha256: 64ea918ec3d31e60c4b31d784b9758f979c7cca3d26b3f9095dfb23c3cfbfcc7
  - path: docs/phase.html
    sha256: f6db1ed17a17f8d49d6c10f3f0e8a0c38891cab204e7b519292f2060d192f9fe
  - path: plugins/dvt-milestone/.claude-plugin/plugin.json
    sha256: c3fad0f5b75a0311632721764c76a100918492bf9eca073422cefaf99933e075
  - path: plugins/dvt-milestone/skills/coders/SKILL.md
    sha256: 0dd1fc2f1f92bb6479cc11d1632ba99ad1a56db07a6a04c85ca5050766a777d3
  - path: plugins/dvt-milestone/skills/coders/scripts/coders_tool.py
    sha256: 94290f2f8d637bb96ef7a58cf62941f3d7a3df4dd01ccbcf2c590f5b186cc946
  - path: plugins/dvt-phase/.claude-plugin/plugin.json
    sha256: 2a3be9b32078c65a29106691256fa6f3ea634c4271a7a49ba6d6ee64410f0433
  - path: plugins/dvt-phase/skills/coders/SKILL.md
    sha256: e180eb104727b3ddd63f6c61df3de8c44d29a1dcf5fdc4163cc6e4fb50401a74
  - path: plugins/dvt-phase/skills/coders/scripts/coders_tool.py
    sha256: 94290f2f8d637bb96ef7a58cf62941f3d7a3df4dd01ccbcf2c590f5b186cc946
  - path: plugins/dvt-phase/skills/process-phase/references/implement.md
    sha256: 116a19eab00f237f7c7e28de16fb9ba8eb840402a48495279e9f8f1014b36888
  - path: plugins/dvt-phase/skills/process-phase/scripts/coder_pool.py
    sha256: ce693ec32399298828dff86ba1346b3f414e2e0699101ee0a09d437c030e3b56
  - path: skills/coders/SKILL.md
    sha256: b230b9014dc28d3f2f673d4422280a55e708f19f341812db5999b04920e9c3d2
  - path: skills/coders/scripts/coders_tool.py
    sha256: 94290f2f8d637bb96ef7a58cf62941f3d7a3df4dd01ccbcf2c590f5b186cc946
  - path: skills/phase/process-phase/references/implement.md
    sha256: b8d63d465f30ccf90d3894b517c90659b917530444d049f0948b66c030781357
  - path: skills/phase/process-phase/scripts/coder_pool.py
    sha256: ce693ec32399298828dff86ba1346b3f414e2e0699101ee0a09d437c030e3b56
  - path: tests/test_coders.py
    sha256: d50ba5512520a5665ddd14066fed41066cdef20ccf0f04e396b0474d2625b640
  - path: tests/test_tools.py
    sha256: 7810f03155e35ded121133d7da4c25d409ce4a245ff379ef31c057f1c554d3d3
---

# Claim

Phase 5 resolves secondary coder entries by tool and model, stamps them independently, and measures one real task brief on each of the five routes the owner named. Record 002 supplied the identity prerequisite. The delegated spec and failing corpus are at f209808, and the implementation is at 32f610d. Both plugins carry 0.1.14.

## Scope and prove evidence

The owner selected qwen/deepseek-v4-pro, qwen/qwen4-max, qwen/glm-5.2, kimi and gemini. The latter two Qwen model names superseded the plan's live examples for this phase. The old qwen3.7-max example remains an offline compatibility fixture. The scope gate and two initially failing tests exited 0 for the working tree left by every coder. Four CLIs completed normally. Gemini's edit passed both gates, but its process timed out at 300 seconds and exited 124. Each scratch repository retained its original HEAD and test bytes.

notes/phase-5-prove.md gives the verbatim brief, commands, transcript digests, measured exits and the isolated local Kimi argument-parser refusal before its single provider session. Each Qwen stream named the requested model. The Qwen and Kimi command lines in Implement come from completed runs. Gemini already had an implementation command. No replacement Gemini invocation is claimed proven to completion by this run.

| Coder | CLI version | CLI exit | Scope exit | Test exit | Added lines | Seconds | Transcript SHA-256 |
|---|---|---:|---:|---:|---:|---:|---|
| qwen/deepseek-v4-pro | 0.24.4 | 0 | 0 | 0 | 7 | 44 | `398b35475f110643bcdc856791140993b59957894e73224baba1a0be4f3c8d8a` |
| qwen/qwen4-max | 0.24.4 | 0 | 0 | 0 | 7 | 17 | `6490607feed5e331aa184db24d43dbb36f5c2e1b6d1a2091dfa77bf3876af552` |
| qwen/glm-5.2 | 0.24.4 | 0 | 0 | 0 | 7 | 23 | `f05810822867f50a96654182f9e0f80bb2c3d956ae2a82558b3c1fa097d6158e` |
| kimi | 2.1.0 | 0 | 0 | 0 | 7 | 16 | `250bac6f2db22362377f44bdb7b1bbac0f849db91aa94c255f5ed46304e4e6a5` |
| gemini | 0.61.0 | 124 | 0 | 0 | 1 | 300 | `997fdd7bfe90159c0ad3344e9db82f74b693482b1192584b71ab3922de696bd6` |

## Refactoring review

The existing resolver applies tool defaults, accounts, PATH checks and the existing fallback. The tool/model selector splits only at the first slash. The phase tool still reads the same effective_tracks key. Account capacity counts unique tool/account pairs independently of how many models share them. The public stamp applies the configured model filter before any actual-model override. No account environment value enters a trailer. A baseline comparison measured identical no-config human output across three PATH fixtures, including the empty pool and Claude fallback.

## Refuted premises and open questions

Kimi prompt mode refused the interactive --yolo flag locally. The proven headless command uses --prompt without that flag. Gemini's correct edit and timeout establish two distinct outcomes for the close sweep. A CLI's internal provider calls and its actual invoice were not measured. No phase 6 trial was run. Its real run needs a separately named owner ruling under section 8.

## Independent review

One authorized Claude subscription review covered 32f610d and the supplied prove note. Its CHANGES_REQUESTED opinion confirmed the gate exits, model selections and transcript digests. The supervisor reproduced five findings and two style observations. Commit cf12a9e records the actual invocation and both Qwen time limits, differentiates the measured Gemini command from the existing recipe, confines Kimi guidance to the proven default, and documents the configuration and test-corpus migrations. The elapsed-time heading now includes both gates. An npm update command for the native Kimi distribution was rejected. See notes/reviews/phase-5-r1/FINDINGS.md. The repaired files have gate evidence and did not receive a second independent opinion.

Duplicate instances of a previously valid tool now share one account slot and identical selections collapse. A malformed model suffix on a known tool now exits 1. The comparison pinned the intended behavior and the no-config controls. The approved test file is retained in f209808. Later tests appended three previously uncovered invalid model selectors and updated one existing warning assertion to include Qwen and Kimi. No paid prove run was repeated to address the review.


## Gate output (verbatim)

Measured at `cf12a9ecea08d7f573f3792e245051ffc4160ef1` with the record commit pending.

```text
$ python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base a30a23d --pending /private/tmp/agent-quality-phase5-record.msg
check: 3 commit(s) checked after a30a23d, 0 refused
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
$ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base a30a23d --strict
changed against a30a23d (a30a23d): 29 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests/test_coders.py -q
........................................................................ [ 82%]
...............                                                          [100%]
87 passed in 31.30s
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests -q
........................................................................ [ 10%]
........................................................................ [ 20%]
........................................................................ [ 30%]
........................................................................ [ 41%]
........................................................................ [ 51%]
........................................................................ [ 61%]
........................................................................ [ 72%]
........................................................................ [ 82%]
......................................................................s. [ 92%]
ss.................................................                      [100%]
696 passed, 3 skipped in 362.61s (0:06:02)
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests/test_tools.py -q
........................................................................ [ 33%]
........................................................................ [ 67%]
................s.ss.................................................    [100%]
210 passed, 3 skipped in 153.86s (0:02:33)
exit 0
```

```text
$ No-configuration coder_pool.py show against d878631 in three disposable PATH fixtures
available: none identical bytes: 209 sha256: f17098cbab45f574a7b0eeb7744622a9a27a7169580b1cf38e1aeea0bf76b460
available: claude identical bytes: 314 sha256: 098ea977b8ec7ae3948983592289a8e5e1b4ef5ce0baf92c854dd5b6ad8a385f
available: codex,qwen,kimi,gemini identical bytes: 141 sha256: 3768f7c06b68d1820eaf767d13ccdb2133433cc62024b8fcd53f1fb86a10b41b
exit 0
```

```text
$ coder_pool.py show in the documented two-model pool fixture
coders:
  qwen/default: model=qwen4-max effort= risk=any
  qwen/default: model=glm-5.2 effort= risk=any
parallel:
  max_tracks: 4
  max_sessions_per_account: 1
  capacity: 1
  effective_tracks: 1
exit 0
```

```text
$ Compare d878631 and phase 5 coder_pool.py show --json for duplicate and malformed entries
['codex', 'codex']: old=(0, 2), phase5=(0, 1) (exit, effective_tracks)
['codex/']: old=(0, 0), phase5=(1, None) (exit, effective_tracks)
['codex/gpt 5']: old=(0, 0), phase5=(1, None) (exit, effective_tracks)
exit 0
```
