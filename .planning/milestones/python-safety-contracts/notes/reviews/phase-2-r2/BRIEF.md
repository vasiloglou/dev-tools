# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Focused repair review. Check the seven regressions in tests/test_python_safety_review.py, treatment of unresolved call and ownership paths, and original versus fresh holdback results. Do any previous findings still block the bounded advisory pilot? Judge only Phase 2 and avoid running the full suite.

## The change under review

The work from `c55ee61` to the working tree at `c55ee61d7914` with uncommitted changes. Its diff is `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-r2/diff.patch`.
- new: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/evaluation.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/fresh-evaluation.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/fresh-held-back-answers.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/fresh-held-back.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/held-back-answers.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/held-back.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/phase-2-reach-report.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/phase-3-spec.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-corpus-r2/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-r2/diff.patch` | `ff67a192cbb650a3e4393121023bd22db25445598f308dd6d2b51cb40d921e3e` |
| `.devtools/components/COMPONENTS.md` | `6cbacae4b4c4fc3036b90e203b6e98a6600c8e0e57d19a2bd045ebcfb412a6c9` |
| `.devtools/components/modules/skills.md` | `fa96ac7d63ebecab44443b41be6a5b6f8d264e7149e6d92e8d513726aa2989d1` |
| `.devtools/reach-evidence.json` | `6c75d1821b046eaac3802cfa8d99cb48aafa4c2c7e2fa1b3ed5653d5c182cace` |
| `devtools/PLUGIN_VERSION` | `98dd682010591634781b7c8b2bd1e630eb2d868deffe1526cbb03ac09dd6b366` |
| `docs/components.html` | `4aa5c09582e3bd93fc1a46f6c4fb1710179ba71b3b16d1a7b7f07b2764d72e92` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `c0cd708d622a8ade6e194146c0da143b55ca6f5f7534d355628583669fc7d5a4` |
| `plugins/dvtm/skills/components/SKILL.md` | `c8f2c8325501550b8656ee63ec54aea9f00675087e91dbb51b86c989a73039d9` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `3698c834b858281f190c5b53a6c6258d9e377dc2e81a880c7cad05508e26a1c1` |
| `plugins/dvtm/skills/components/scripts/python_reach.py` | `555ec1897b9b197178cc9cfded8beb0cd8a97e9c483c03ce5a6b6f685ee1a061` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `fabea4fce7286c571fc4c1cc6d8ad528927c514265282ac4f9eff8763f9cf729` |
| `plugins/dvtp/skills/components/SKILL.md` | `5e5f32add8ef21d477da7ce925dd5b5b299fd2276037da050ad2ab1235e43277` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `3698c834b858281f190c5b53a6c6258d9e377dc2e81a880c7cad05508e26a1c1` |
| `plugins/dvtp/skills/components/scripts/python_reach.py` | `555ec1897b9b197178cc9cfded8beb0cd8a97e9c483c03ce5a6b6f685ee1a061` |
| `skills/components/SKILL.md` | `37e067933d137e862f76ea34e961b47b71c49f3798c91be85cca4bcd1ec02372` |
| `skills/components/scripts/components_index.py` | `3698c834b858281f190c5b53a6c6258d9e377dc2e81a880c7cad05508e26a1c1` |
| `skills/components/scripts/python_reach.py` | `555ec1897b9b197178cc9cfded8beb0cd8a97e9c483c03ce5a6b6f685ee1a061` |
| `tests/test_python_safety_review.py` | `09c98e0bc916476040a8c42cc1340f90f6c703502d4df20e7a2443f106df4dff` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/evaluation.json` | `92c8615c0eeeaec4f78820923c2b8496f33c0dfa0ae27f2bcbc5631beb51d53e` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/fresh-evaluation.json` | `afdf3b2e15d71c52ae5dd35585516c6f26bd2ad436ff88fceb731ec544965aa7` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/fresh-held-back-answers.json` | `73c9b76db20ff017f7b86c133baba1b9f5f7b9da5312d162e1da986bc055de57` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/fresh-held-back.json` | `84335fa41277c834d1cb0869d30882700504a10e7d6604d2fb7df0ffab632ff5` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/held-back-answers.json` | `91898d05cfe6d3ea7f32429292c7cce64ebeacdabe145c3ec1ceec090c89fbb9` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/held-back.json` | `2922fd987796e3d2f75970ffc2f769b4bd8ea937846fe1b225550cc8746ffe51` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-reach-report.json` | `f242c194e02390e93318b8ed7a09fb3348e5c2683aaf42675b38ac5ab5a47d37` |
| `.planning/milestones/python-safety-contracts/notes/phase-3-spec.md` | `f15afb5a069796fcea7ff724e62a25b71f78b5dcfd08f14cca8582fda6d0b183` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-corpus-r2/review.md` | `0763227e2cb23f8c5eda07cb289f99ac47cf6e161625ef378a4c8564d1944ca7` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/BRIEF.md` | `65418f67fff770226bf39505aca0fb8aa53d74c339ef93d7c3b7a6e16b51b347` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/FINDINGS.md` | `15808dfd698fd35d2612e66856631d21608b85f2a01a72da8a53b311b49eace8` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/brief.json` | `cc6b43b31b53dd3f1224c0c801e6f80d494a64827a37f6b2a100075e3b5f5449` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/diff.patch` | `e03c7837eb62eb2305841a8cb5569858da4c6c75873711f18abdae46d06b0d1f` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/review.md` | `d9703b156d3f286dbe70144e98de8c1db2041d3b90e72af6d6767b0c2444c6c1` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/run.json` | `2902a14156b7cfbda2d3274ec64f524d5672f814c088f016b7959c4e51ee2aa0` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-spec.md` | `ae9acda55cc6c23dcdd9983a6c6c244d1e8b9ae4a5d888cc2246d514cd3caf10` |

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
