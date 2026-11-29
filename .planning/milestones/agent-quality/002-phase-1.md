---
milestone: agent-quality
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-11-29
gates:
  - command: "uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q"
    exit: 0
    output: "156 passed in 109.29s (0:01:49)"
  - command: "uv run --no-project --with pytest python -m pytest tests/test_coders.py -q"
    exit: 0
    output: "61 passed in 115.89s (0:01:55)"
  - command: "python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base d878631 --pending /private/tmp/agent-quality-phase1-record.msg"
    exit: 0
    output: "check: 3 commit(s) checked after d878631, 0 refused"
  - command: "python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py who --by component"
    exit: 0
    output: "note: the working tree differs from HEAD; components are the working tree's"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base d878631 --strict"
    exit: 0
    output: "changed against d878631 (d878631): 69 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)"
  - command: "git diff --name-only d878631 HEAD -- '*.py'"
    exit: 0
    output: "tests/test_plugins.py"
  - command: "uv run --no-project --with pytest python -m pytest tests -q"
    exit: 0
    output: "670 passed, 3 skipped in 741.85s (0:12:21)"
slow_gate:
  command: "uv run --no-project --with pytest python -m pytest tests -q"
  exit: 0
  output: "670 passed, 3 skipped in 741.85s (0:12:21)"
evidence:
  - path: .devtools/coders_tool.settings.json
    sha256: 5e647ee7ce8d73292f37dc6added5af02511f209ec94af7e6530c4925cc923fa
  - path: .devtools/components/COMPONENTS.md
    sha256: 5d8e9605625bc51d754779cc02b5c682ef08929f9047d59c3966c2020bc1ef78
  - path: .devtools/components/graph.md
    sha256: cd0a8e33e7fcb123f640be9281c962d56186edc03c9bc6cbb7a67327875684c8
  - path: .devtools/components/modules/_root.md
    sha256: cd2a49c0d7fc50fdbb4f1d2fb67ca01bcaa5bc87ef395db8d0aead14d9b975b6
  - path: .devtools/components/modules/skills.md
    sha256: d9613d2b987a493bd253e452df8ac318d7dda3ad5f224b54dd417d39b80eceb8
  - path: .planning/milestones/agent-quality/README.md
    sha256: 703ec5507c65cdf9cf8769208878f1748a91b929aaeef1a2bbaac23da2562428
  - path: .planning/milestones/agent-quality/notes/phase-1-gate.md
    sha256: e16183ba81846392a9c7a678d932946b937d0f41574c6ff09099d3c4227fbdf8
  - path: .planning/milestones/agent-quality/notes/phase-1-spec.md
    sha256: 961eded8b3c680d439529bc4c14389a261b08cef9e16eceb713c458e2d614f6a
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 765aec12c74539b1a90d44a1d03219f73ca1826bc00580fb523ed6556df58e6d
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 437956488775f121871775a24faec11853c18ed44b418c1a36fc4b1e465ebd29
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/brief.json
    sha256: 04f5b429851e44b209aaeaa0b16e1a20076594a7bedb7ec4dcf680a485e48ca1
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/diff.patch
    sha256: 75d04b8a671b462b9d56bdfe478b6d085265948f9f7bdf7a3ccd835c7f680b7d
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/review.md
    sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/run.json
    sha256: 1bd39e59bc26cf9ad25d99921ee9443ac3d069e03221fc07c9e894a14fa2a5f6
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1-retry/BRIEF.md
    sha256: c6944b0a210e236579ac783f625404352b54ab1b666d8703582d0685713e8494
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1-retry/FINDINGS.md
    sha256: eb34bbd4a8cc28edc7940dc3b3b0ecbe27074d42d1665a25cf163f77aa92f972
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1-retry/brief.json
    sha256: 8c8e40c928cb474bcd7a4694bb16af7828dc904fd38fab363a2b03d63fc2c161
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1-retry/diff.patch
    sha256: 75d04b8a671b462b9d56bdfe478b6d085265948f9f7bdf7a3ccd835c7f680b7d
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1-retry/review.md
    sha256: fff1796d91c5b17f08e117777759555433fb417dfb21750e642650d2f2cc00ad
  - path: .planning/milestones/agent-quality/notes/reviews/phase-1-r1-retry/run.json
    sha256: 9d635d734c2a8705f5dbe7ce94fa68a4c53fa12754490d6fff91a95138af5d84
  - path: AGENTS.md
    sha256: 228f55050da4d6aa2825633f0130dfa59d8d7d88d48356f0b5ea029131630a6b
  - path: README.md
    sha256: fdd42fc64152783053f723fb59e378da0ab364bd7f092898d916586929f55a8f
  - path: devtools/PLUGIN_VERSION
    sha256: fecf23c4b3c2c29381d4c14cacb998939eb53f5791b99ab7e4e0bc7972c44524
  - path: devtools/build_plugins.py
    sha256: cb2189e5b923f86b13c2199ab84f964145b935cc2bb8e035908082fe30273a39
  - path: docs/coders.html
    sha256: 33aa0465c4d92efc616882e4527072b5cbcf7d977925c5228add7fa9d93bef9b
  - path: docs/index.html
    sha256: 7fa394862dac84500acac3bdef17aefe80d6274d15dc2e548826cf91b84e5b9c
  - path: docs/milestone.html
    sha256: 39531f61ee22a8f12f649838ce06b50f37bfa4eb6ce7f13c47476aa6f5856886
  - path: docs/phase.html
    sha256: d513ab4c8b4aaf51afc9782dfd3fd7ac15e2974e5620e440c3b4870c41148244
  - path: examples/milestone-project.devtools.toml
    sha256: cb8fe6dcfc1fa6c61ac88a79b5d0cef1b7c7b9fd2984f3a7460219e7724a0dbf
  - path: examples/phase-project.devtools.toml
    sha256: 7e321fa0fa890fa862c2929809093e26b7957043267d0cbc75bf5aa0219c65e7
  - path: plugins/dvt-milestone/.claude-plugin/plugin.json
    sha256: 239dad9b9aa62c1d690e55227fd76d5108cd353feee7063d0ac7674be7d16d9d
  - path: plugins/dvt-milestone/skills/coders/SKILL.md
    sha256: 80aeecc60356bfb72e6668cbf5edd5bfe25f91db8cb60fa8293d71b63901620f
  - path: plugins/dvt-milestone/skills/coders/scripts/coders_tool.py
    sha256: 6e0b6b0e9907896f0deca56aa9ae6730ea59f01ffa8fff632860c99d12c1208c
  - path: plugins/dvt-milestone/skills/dev-handoff/SKILL.md
    sha256: d4ba5560736f70e28c047a56cb9943cf2819c6c4dd5a50f99651a93e6339f66b
  - path: plugins/dvt-milestone/skills/process-phase/SKILL.md
    sha256: d1c2f924a341833d8f48077cabb6f1c9583e45870cdfe29948e29e1fcfe6d9cb
  - path: plugins/dvt-phase/.claude-plugin/plugin.json
    sha256: d644144ec869c26f063279fac62d3a04230add0f8b1c6bed5182d93d56beed4e
  - path: plugins/dvt-phase/skills/coders/SKILL.md
    sha256: 1d5fe83298e3de9850f3570dadc3b3704286ed759b8502e7f80b24f30d68683f
  - path: plugins/dvt-phase/skills/coders/scripts/coders_tool.py
    sha256: 6e0b6b0e9907896f0deca56aa9ae6730ea59f01ffa8fff632860c99d12c1208c
  - path: plugins/dvt-phase/skills/dev-handoff/SKILL.md
    sha256: e62679ad9ae8f3dbbcf55dad62ebc626cccf18a86ca53e3b23a1eea2997d0aca
  - path: plugins/dvt-phase/skills/process-phase/SKILL.md
    sha256: b90d904e0af0df3f36118aba8068ff31eabece2a02d596fc96b2cd7e06f86fed
  - path: plugins/dvt-phase/skills/process-phase/references/close.md
    sha256: 070ede33449e235a9fccaef33676f953d6581034eb19e9c05f58007e6e161f18
  - path: plugins/dvt-phase/skills/process-phase/references/implement.md
    sha256: cfad2d7057daa57a862e1e3fa7d29d319fe94596395e853b5a113b31cac1724d
  - path: plugins/dvt-phase/skills/process-phase/references/orient.md
    sha256: 246b4f56a18fe79a844486b259b5269e9ca8e18647a297bf4a781154aed04f7f
  - path: plugins/dvt-phase/skills/process-phase/references/specify.md
    sha256: 832d2bb12668e5c1c430d2b8683998d89906e552f521d41e7b488039ebb8cafd
  - path: skills/coders/SKILL.md
    sha256: 8334480c86ef5c5495b08a8c5be4a6217f6d39b7afec06b5be8b555a0060734c
  - path: skills/coders/scripts/coders_tool.py
    sha256: 6e0b6b0e9907896f0deca56aa9ae6730ea59f01ffa8fff632860c99d12c1208c
  - path: skills/dev-handoff/SKILL.md
    sha256: deb12590ad98535f79bbeae552bcdaf341097713d5d64800b8e94385be4cd35f
  - path: skills/milestone/process-phase/SKILL.md
    sha256: d901f243a7390d8d3ec9486752f59bda5eee9f1d4d4cca70da60c641ae4ab374
  - path: skills/phase/process-phase/SKILL.md
    sha256: 30d95e219935b6ad9bdf6e77a152afe0c13eb6d40a327ed29248209a9812ff77
  - path: skills/phase/process-phase/references/close.md
    sha256: 6d39ab3bd411f40a6c88d5ac63530d3d3944585f15770de6c7a3484dfd1256f5
  - path: skills/phase/process-phase/references/implement.md
    sha256: 8efb018cd319d94890de85c585d7e2308b4d5eeddab6ab7dc4622e835efa98a2
  - path: skills/phase/process-phase/references/orient.md
    sha256: e6852af22b54182264f2395d1b5a364427ed35c575a17c34355d73dbca9d4cbc
  - path: skills/phase/process-phase/references/specify.md
    sha256: d4cc331d60c27631a42783764a77ce52ef096f56361211cae566f8d5c4485016
  - path: tests/coders_corpus/README.md
    sha256: c16e67a7c72011fe52bd8d49f6a8578c91e9b01c1a1bce98cc34bcfd442dc3be
  - path: tests/coders_corpus/expected.json
    sha256: cea751218653394fe43d840d22bdb75c75a48cdbdd6c7ac7d189a1e54541aeed
  - path: tests/test_coders.py
    sha256: 7455bd767946b313dc5c8efcae1049e1fc71e819e7bac0bf16c7982d03163862
  - path: tests/test_plugins.py
    sha256: ff4f1425b3bda9e6789d2fe19e48936f7ecbf5055ecc2b65d6dbb149bdc113b8
---

# Claim

Phase 1 delivers coder trailers, a refusing attribution gate, and a count of standing text lines by coder and component in both workflows. The phase 1 spec and corpus were ruled by delegated approval on 2026-11-29, under the owner's milestone-wide delegation. The receipt is in `notes/phase-1-gate.md`. The plan gate in record 001 matched its eight original evidence digests before work began.

## What shipped

- `skills/coders/scripts/coders_tool.py` writes a trailer with `stamp`, validates history and staged changes with `check`, and groups Git blame counts with `who`. It permits joint authorship and an explicitly configured historical co-author mapping. The dev-tools settings exclude generated plugin copies.
- Both plugin builds and both example sync configurations deliver the skill. The phase workflow credits delegated coders and acceptance-test writers. The milestone workflow checks the pending record message and checks again after commit. Counted WIP commits preserve the known writers.
- The site includes two real captures, from a small fixture and from this branch. The plugin manifests carry 0.1.10. The component index covers 13 of 13 modules. The release subsystem's advisory reread concerned the builder's expanded skill list. Its release-to-builder call path is unchanged.
- The red corpus was committed as `13da6d6` before tool implementation. Forty corpus cases failed because the tool did not yet exist. They turned green in the first implementation. Additional fixtures covered the spec's T1–T19, including all four delivery layouts and the optional model override.

## Independent review

One reviewer is one reviewer. The owner authorized Claude Code subscription reviews with Codex driving. The initial helper invocation produced no opinion. The installed Claude CLI treated the prompt after the variadic directory option as another directory. A temporary copy of the released helper inserted the CLI option delimiter before the prompt. The retry recorded the resulting invocation, scope, artifact digests and independent opinion. Its verdict was CHANGES_REQUESTED. All seven ledger rows were reproduced. Six new controls failed against the pre-repair bytes. The prepared merge command already worked, and its new fixture pins that behaviour. The repaired bytes have focused regression evidence and no later independent review opinion.

## Refactoring review

None needed. The script runs the existing pool and component-index interfaces as processes in the four layouts. The fixture checks that each missing sibling has the command-specific result. Product scripts stay independently installable. The builder still owns plugin generation and the sync still discovers the unit from its SKILL.md.

## Boundary

The trailer records the committer's statement about authorship. A reviewer cannot verify who typed a line from its trailer alone. In this checkout Git follows some lines copied from older files, so even a newly added script can have a few inferred lines. The component map describes the working tree, and blame follows moves according to Git's heuristics. Unnamed provider defaults share one model label. The merge tests use ordinary repositories with complete local history. The old-Git test substitutes a version response. The reviewer did not establish behaviour with shallow history or custom octopus merge drivers.

## Refuted premises and open questions

- Phase 1's draft suggested `git merge --trailer`. Git 2.53.0's merge command accepts a message file with `-F`. The gate supplement and the merge fixture cover that correction.
- The helper's assumption about Claude's prompt position failed with Claude Code 2.1.322. Carry the launcher repair and its regression test to the review-helper maintainer. The local retry changed the invocation and preserved the original failed evidence.
- Q8 is assigned to the phase 2 spec. Q1–Q7 remain with the milestone's close sweep. S7 accepted the loss of model identity when the pool and transcript name only a default.


## Gate output (verbatim)

Measured at `380043d70169e05ca0dbf70b8418d26e62b2d601` with the record commit pending.

```text
$ uv run --no-project --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py -q
........................................................................ [ 46%]
........................................................................ [ 92%]
............                                                             [100%]
156 passed in 109.29s (0:01:49)
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests/test_coders.py -q
.............................................................            [100%]
61 passed in 115.89s (0:01:55)
exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base d878631 --pending /private/tmp/agent-quality-phase1-record.msg
check: 3 commit(s) checked after d878631, 0 refused
exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py who --by component
group	coder	lines
(no component)	claude/claude-fable-5-1 (inferred)	9644
(no component)	claude/claude-fable-5-2 (inferred)	5604
(no component)	claude/claude-opus-5-5 (inferred)	4924
(no component)	codex/gpt-6.2-astra	669
coders.attribution	codex/gpt-6.2-astra	364
coders.attribution	claude/claude-fable-5-1 (inferred)	3
components.index	claude/claude-fable-5-1 (inferred)	1477
components.index	claude/claude-opus-5-5 (inferred)	245
components.index	claude/claude-fable-5-2 (inferred)	186
components.rules	claude/claude-opus-5-5 (inferred)	571
components.rules	claude/claude-fable-5-1 (inferred)	380
components.rules	claude/claude-fable-5-2 (inferred)	152
handoff.notes	claude/claude-fable-5-2 (inferred)	1187
handoff.notes	claude/claude-opus-5-5 (inferred)	139
handoff.notes	claude/claude-fable-5-1 (inferred)	3
migrate.from_gsd	claude/claude-fable-5-2 (inferred)	1345
migrate.from_gsd	claude/claude-opus-5-5 (inferred)	45
migrate.from_gsd	claude/claude-fable-5-1 (inferred)	18
phase.coder_pool	claude/claude-fable-5-1 (inferred)	450
phase.coder_pool	claude/claude-opus-5-5 (inferred)	21
phase.codex_gate	claude/claude-fable-5-1 (inferred)	57
phase.state	claude/claude-fable-5-1 (inferred)	1677
phase.state	claude/claude-fable-5-2 (inferred)	334
phase.state	claude/claude-opus-5-5 (inferred)	60
phase.test_selection	claude/claude-fable-5-1 (inferred)	58
phase.test_selection	claude/claude-fable-5-2 (inferred)	1
plugins.build	claude/claude-opus-5-5 (inferred)	226
plugins.build	claude/claude-fable-5-2 (inferred)	11
plugins.build	claude/claude-fable-5-1 (inferred)	5
plugins.build	codex/gpt-6.2-astra	3
plugins.release	claude/claude-opus-5-5 (inferred)	213
plugins.release	claude/claude-fable-5-1 (inferred)	8
review.rounds	claude/claude-opus-5-5 (inferred)	881
review.rounds	claude/claude-fable-5-2 (inferred)	29
sync.copies	claude/claude-fable-5-1 (inferred)	935
sync.copies	claude/claude-opus-5-5 (inferred)	499
sync.copies	claude/claude-fable-5-2 (inferred)	94
skipped: 3 file(s)
note: the working tree differs from HEAD; components are the working tree's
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
$ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base d878631 --strict
reread: subsystem.release (entry not edited): its members changed: plugins.build
changed against d878631 (d878631): 69 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)
exit 0
```

```text
$ git diff --name-only d878631 HEAD -- '*.py'
devtools/build_plugins.py
plugins/dvt-milestone/skills/coders/scripts/coders_tool.py
plugins/dvt-phase/skills/coders/scripts/coders_tool.py
skills/coders/scripts/coders_tool.py
tests/test_coders.py
tests/test_plugins.py
exit 0
```

```text
$ uv run --no-project --with pytest python -m pytest tests -q
........................................................................ [ 10%]
........................................................................ [ 21%]
........................................................................ [ 32%]
........................................................................ [ 42%]
........................................................................ [ 53%]
........................................................................ [ 64%]
........................................................................ [ 74%]
........................................................................ [ 85%]
............................................s.ss........................ [ 96%]
.........................                                                [100%]
670 passed, 3 skipped in 741.85s (0:12:21)
exit 0
```
