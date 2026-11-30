# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review phase 6 on the committed snapshot against P6.1 through P6.12, D8/D9/D15/D20/D22, and Git compatibility. Read the new installer, staged/range runner, handoff doctor, both examples/workflow and tests. Check that local checks observe the staged bytes, the range checks every commit against its parent, valid scoped overrides and unavailable judgments stay distinct, hooks preserve existing user state, and takeover stays passive. Examine old adopters, subprojects/worktrees, CI and dev-tools own use. Prioritize reproducible user-visible defects. Use safe read-only inspection, no external actions or launches. Number each finding F1, F2, etc. and give the public symptom, concrete evidence and a benign control.

## The change under review

The work from `fef2b15` to the working tree at `5beb714f462c`. Its diff is `.planning/milestones/held-by-checks/notes/reviews/phase-6-r2/diff.patch`.
- new: .planning/milestones/held-by-checks/notes/reviews/phase-6-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/held-by-checks/notes/reviews/phase-6-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/held-by-checks/notes/reviews/phase-6-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/held-by-checks/notes/reviews/phase-6-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/held-by-checks/notes/reviews/phase-6-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/held-by-checks/notes/reviews/phase-6-r1/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/held-by-checks/notes/reviews/phase-6-r2/diff.patch` | `684ea5518a95092357eecb9f51bba01afadf9ec19822cc4a7ebcf47e042ec16f` |
| `.devtools/components/COMPONENTS.md` | `d9808c4b0a6159543346de1f73203c511018e3ef9c1745c63e8defa7c2dad012` |
| `.devtools/components/decisions/266f61ce55014a1e807578853fd17116.json` | `1bc338704c5f97fa24d6c4a2e79e4c874e14613abd2100203f9ab91434065212` |
| `.devtools/components/decisions/6de90efb965145ff85e7c50fc2a41589.json` | `d9fdd4d91932787e2030818773ec2e1313c14836bdb2b02a134ae2281517e8a3` |
| `.devtools/components/graph.md` | `d94f29c44883be2505819a61c81718047e7ee249e1a30c0bb97351a6b7fc1214` |
| `.devtools/components/modules/_root.md` | `54e2cd13ff63085a6cdd0d7c0003e27b14e30b593aedd1eb6118b299168d22c2` |
| `.devtools/components/modules/skills.md` | `a4780591da37b47b220bfdf7c9faa54144f9ae343d762bfad38ecf98d69b5ba0` |
| `.devtools/components/receipts/e4ff6a4a141540d0bd8ddd32fa62b934.json` | `601ad66495cb0be7d8f58813038aeb4bcbc300f21c21c6dff72e5590252c2243` |
| `.devtools/components_index.settings.json` | `86ad135d1fcef12ada2b1ee2040a67cc42c7ae4f5ff8770bc3ca8e3bea6aecf7` |
| `.devtools/project.md` | `03494148ef2042e10e2fb409e0f6a86cc9d15da700df8261b1d785ec7bdf544c` |
| `.github/workflows/gates.yml` | `c0703d6db57d64484900f68703995245f3a99d4587c5f57f0775f302c3531744` |
| `.planning/milestones/held-by-checks/notes/phase-6-corpus/check.py` | `5045273d5796a9fbcfc019e0203a92742980197aa207c019f9f148bdca2ffeb2` |
| `.planning/milestones/held-by-checks/notes/phase-6-spec-gate.md` | `9f6ddf5f70682bf6d35c344db81273cb23492abc9d3393b22c907e4f183d023f` |
| `.planning/milestones/held-by-checks/notes/phase-6-spec.md` | `a42c24dde9bec435ba3b98f0ebff32db215a23a4fe101db48cfa0136a9f42e35` |
| `CONTRIBUTING.md` | `cf1cf0d5e912d2638a26c1269ed2dba3862abaf2bd51edddb0ae91a164fbb8af` |
| `devtools/PLUGIN_VERSION` | `b436859fb641d04afbc4796b5df155639d6685280c4a0e8fe8791363d977f222` |
| `devtools/build_plugins.py` | `01a645eedde107501a3e251258b30119059bbc52f549e9cbd40eb1b1e0fabdb7` |
| `devtools/ci_local.sh` | `3803114b3f7d997935486599e57a01674ba09766ac7cc440d449946bd4ca6694` |
| `docs/adopt.html` | `3145a03819bf18975ae51221b06aa21e3dadd6fe4f54cf9e66cf599ad64048d6` |
| `docs/components.html` | `b240eff7dd496cd2622c00ac4e791d7fe61357c78d9e24acba44d0ecd41f120c` |
| `docs/index.html` | `dc1648ac685311952214cec86e5a852f5066e6d9400261bbb9d7306a1b03bfbc` |
| `docs/phase.html` | `aa6dc4a3485cf23407cfcb8c81f10b9bc52cbda17b23d3afaeb0a367c755fe5e` |
| `examples/components-check.yml` | `e1f1a6f155815f13e0923db4417f483d9eb0e8782ef5c80e92d2f625d4f78a49` |
| `examples/milestone-project.devtools.toml` | `0121aae5514fa83b51e05095cf5265034e434f7ead0943930233d4c3f3e7908e` |
| `examples/phase-project.devtools.toml` | `ac0e135ec0415bf80f59c5810208f4dba9341b45739594ec402a6e6d9de5e2cb` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `b11183e6ef91f9ec080875ad51d716e35fdef991e51d3cb01ff9b458c5a267e7` |
| `plugins/dvt-milestone/skills/commit-checks/SKILL.md` | `f6d815b9a019ffa8138016178f77a2a2f6c64ce79cb3143f0055678e2f43d92e` |
| `plugins/dvt-milestone/skills/commit-checks/hooks/pre-commit` | `1c2310bf4d5c43c9afde6e976269c9fe00a4f8ae53b845b20add413aa8023049` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/check.py` | `a4269f543b3d376280a70af55554c237a7e1d041783a9591517d14d89a18797d` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/install.py` | `ea744a2285d5be918b6c2e72bdadcb4c144af796531cbbfcd5340889e029b5ed` |
| `plugins/dvt-milestone/skills/components/SKILL.md` | `32d77f60efc76b75726b09032b05fcb745cab76eee180a5ff1b0ac398f76ef7a` |
| `plugins/dvt-milestone/skills/dev-handoff/scripts/handoff.py` | `7bbb99ff089e6f8204aa12286a45c48a295dcbcbdedace08b597cb92d1785fef` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `910d4afabfa10d857a523802a7938f00c9c419cb94e8a5103f9f3aff0095c707` |
| `plugins/dvt-phase/skills/commit-checks/SKILL.md` | `cfc3f0e702e22a93111949c5dc455265fdf35d5092293b891ecb6d6d882d37c2` |
| `plugins/dvt-phase/skills/commit-checks/hooks/pre-commit` | `1c2310bf4d5c43c9afde6e976269c9fe00a4f8ae53b845b20add413aa8023049` |
| `plugins/dvt-phase/skills/commit-checks/scripts/check.py` | `a4269f543b3d376280a70af55554c237a7e1d041783a9591517d14d89a18797d` |
| `plugins/dvt-phase/skills/commit-checks/scripts/install.py` | `ea744a2285d5be918b6c2e72bdadcb4c144af796531cbbfcd5340889e029b5ed` |
| `plugins/dvt-phase/skills/components/SKILL.md` | `978456f0eeb8873d96e0f4588fe0a80bba2aef37c5b5c9326cc13cf71e1a2c37` |
| `plugins/dvt-phase/skills/dev-handoff/scripts/handoff.py` | `7bbb99ff089e6f8204aa12286a45c48a295dcbcbdedace08b597cb92d1785fef` |
| `skills/adopt-devtools/SKILL.md` | `4a561ea67294c7b418df229af3d16bfde334818c9f974eb850dd1d5c652bf631` |
| `skills/commit-checks/SKILL.md` | `d29297f89f3241f94f5e9a2ba11c3cb758bb747e35a147daff569af639b6cd90` |
| `skills/commit-checks/hooks/pre-commit` | `1c2310bf4d5c43c9afde6e976269c9fe00a4f8ae53b845b20add413aa8023049` |
| `skills/commit-checks/scripts/check.py` | `a4269f543b3d376280a70af55554c237a7e1d041783a9591517d14d89a18797d` |
| `skills/commit-checks/scripts/install.py` | `ea744a2285d5be918b6c2e72bdadcb4c144af796531cbbfcd5340889e029b5ed` |
| `skills/components/SKILL.md` | `18e3b5e6a49a1fb27c1708610b6d676f4a966cc2a688cf7326acd6f2a01ad106` |
| `skills/dev-handoff/scripts/handoff.py` | `7bbb99ff089e6f8204aa12286a45c48a295dcbcbdedace08b597cb92d1785fef` |
| `tests/test_ci_local.py` | `86ac3e1c33f6c8531aa6de62dba0c4139851d143f3c0d114c99a98ae765d6479` |
| `tests/test_commit_checks.py` | `001cb3baa32e9aae1498247ce16547fe8acc07d9e7e3d6acf79ea69496bb980a` |
| `tests/test_commit_install.py` | `6b61ac148738a84a1600719003672fae530cb0c07e4896c322a61d646b20fc58` |
| `tests/test_handoff.py` | `65121b49e5628c7cc10c3af9f84583cdf41b3f760b8e83b919d723510844171c` |
| `tests/test_own_index.py` | `829309e5cb28c0768bf7442b7f1284d90d17b96d9edfff891c295bf8e52b7f2f` |
| `tests/test_phase_branches.py` | `02f6655d98d67d3da9ee5560429a2163ad0603a10e77f9b04e5907e55a9e075f` |
| `tests/test_phase_rehearsal.py` | `ef3d813af2c58c88bd438a44fa07d78bf48b81a169cb89d53b90672a6c6f5d5e` |
| `tests/test_plugins.py` | `cfe7ce42e202f95fcb70d8893626a1d8b59a7f29e7d05d078a1d8b24a2c1fd5e` |
| `tests/test_review_tool.py` | `626c55a70ed503462b9342f1df6fe5960f22b4198df23592139dc4b36a656e4a` |
| `tests/test_sync.py` | `5c1473ddfd5993bf2525fdf335faea49f3f970dda3c4f3f49215a2fda6ff5fca` |
| `tests/test_tools.py` | `0855be3f11526d7d08f514592c33f8b2d1b31b51849000fb8fe20891144b240c` |
| `.planning/milestones/held-by-checks/notes/reviews/phase-6-r1/BRIEF.md` | `001b0726892e5beff8c630856f8c5176f9436f556b6eb7ac4f922b353adae8d3` |
| `.planning/milestones/held-by-checks/notes/reviews/phase-6-r1/FINDINGS.md` | `0599021fb2c370461dbc5bbb8772062c3bb1146226d6a5ec69d0f9d819dd9413` |
| `.planning/milestones/held-by-checks/notes/reviews/phase-6-r1/brief.json` | `09fea76d367ff5d82d190c49bdba459892a7f971f3ae777678bfdf76ae7f6fb5` |
| `.planning/milestones/held-by-checks/notes/reviews/phase-6-r1/diff.patch` | `684ea5518a95092357eecb9f51bba01afadf9ec19822cc4a7ebcf47e042ec16f` |
| `.planning/milestones/held-by-checks/notes/reviews/phase-6-r1/review.md` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/held-by-checks/notes/reviews/phase-6-r1/run.json` | `d12f237fedd819c7672f9bcc25b5336c039080be303d2e7369b37e997e0fbc60` |
| `.planning/milestones/held-by-checks/notes/held-by-checks-plan.md` | `7e1a2de5d1af2487d3e133b5904e09718c62c0eda0f7159064a18ce594c97723` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
