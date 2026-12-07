# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the pinned advisory checker (Git tree d6a9368abfed8b915b332a05c1b46943d6cf2d2b) for C2, supported source cases, false clear/finding paths, and whether it preserves existing reachability. Independently supply one sealed fenced JSON block (keys sources and answers) with four new varied supported app:entry holdback cases, one finding and one clear per rule. Each sources object contains id and source; answers maps id to rule and expected. Keep source, labels and case details inside the JSON block; give ordinary diff findings and verdict outside it. Do not reuse the earlier holdback variants.

## The change under review

The work from `c55ee61` to the working tree at `c55ee61d7914` with uncommitted changes. Its diff is `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/diff.patch`.
- new: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/evaluation.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/held-back-answers.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/phase-2-corpus/held-back.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-safety-contracts/notes/reviews/phase-2-corpus-r2/review.md (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-r1/diff.patch` | `e03c7837eb62eb2305841a8cb5569858da4c6c75873711f18abdae46d06b0d1f` |
| `.devtools/components/COMPONENTS.md` | `4e67b4ae14d1bb4ab626d796515dfe84f99daae6a22016e9077ad856e96c48ae` |
| `.devtools/components/modules/skills.md` | `7bc1cc10391ec180b87e7ac5e308783c7db524b6c8f741a282fabb77982a3a4e` |
| `devtools/PLUGIN_VERSION` | `98dd682010591634781b7c8b2bd1e630eb2d868deffe1526cbb03ac09dd6b366` |
| `docs/components.html` | `4aa5c09582e3bd93fc1a46f6c4fb1710179ba71b3b16d1a7b7f07b2764d72e92` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `c0cd708d622a8ade6e194146c0da143b55ca6f5f7534d355628583669fc7d5a4` |
| `plugins/dvtm/skills/components/SKILL.md` | `c8f2c8325501550b8656ee63ec54aea9f00675087e91dbb51b86c989a73039d9` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `3698c834b858281f190c5b53a6c6258d9e377dc2e81a880c7cad05508e26a1c1` |
| `plugins/dvtm/skills/components/scripts/python_reach.py` | `1e15139bd8069e95ea4c425977e63db83302ab0ea508ad28a9f8e000ef5ee80f` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `fabea4fce7286c571fc4c1cc6d8ad528927c514265282ac4f9eff8763f9cf729` |
| `plugins/dvtp/skills/components/SKILL.md` | `5e5f32add8ef21d477da7ce925dd5b5b299fd2276037da050ad2ab1235e43277` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `3698c834b858281f190c5b53a6c6258d9e377dc2e81a880c7cad05508e26a1c1` |
| `plugins/dvtp/skills/components/scripts/python_reach.py` | `1e15139bd8069e95ea4c425977e63db83302ab0ea508ad28a9f8e000ef5ee80f` |
| `skills/components/SKILL.md` | `37e067933d137e862f76ea34e961b47b71c49f3798c91be85cca4bcd1ec02372` |
| `skills/components/scripts/components_index.py` | `3698c834b858281f190c5b53a6c6258d9e377dc2e81a880c7cad05508e26a1c1` |
| `skills/components/scripts/python_reach.py` | `1e15139bd8069e95ea4c425977e63db83302ab0ea508ad28a9f8e000ef5ee80f` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/evaluation.json` | `92c8615c0eeeaec4f78820923c2b8496f33c0dfa0ae27f2bcbc5631beb51d53e` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/held-back-answers.json` | `91898d05cfe6d3ea7f32429292c7cce64ebeacdabe145c3ec1ceec090c89fbb9` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/held-back.json` | `2922fd987796e3d2f75970ffc2f769b4bd8ea937846fe1b225550cc8746ffe51` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-corpus-r2/review.md` | `0763227e2cb23f8c5eda07cb289f99ac47cf6e161625ef378a4c8564d1944ca7` |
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
