# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this change correctly match issue 178 numbered findings while preserving explicit declarations and rejecting ambiguity in live and retained validation? Inspect the source edits, tests, documentation and paired exports. Report findings as F1. etc and finish with a terminal verdict.

## The change under review

The work from `2b4089132ce69151f7920324f85850d52d02e521` to the working tree at `feb17202fdfc`. Its diff is `.planning/milestones/numbered-findings/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/numbered-findings/notes/reviews/phase-1-r1/diff.patch` | `ccf3527b6fb960fefc08f361e3a715b15ac1e76e6755126a3e364c5a8b43625f` |
| `.devtools/components/COMPONENTS.md` | `979180aeee91b74b7ee05de77cb92bef730e97f2a16efa89c54086a4921aaa2f` |
| `.devtools/components/modules/_root.md` | `d63344e3049413b3999bba2c7750206882739b9cc7ec2c36f972100f7090d24f` |
| `.devtools/components/modules/skills.md` | `786d44aa08d3f3f49a406eb6d4bf67d4e0d567caa95862bea9faff0b12f0db86` |
| `.planning/milestones/numbered-findings/notes/phase-1-REACH-START.json` | `bcd0ea3877916ea20d34b8c0c302c17e223253273e020e5cf77f1db68c2af603` |
| `.planning/milestones/numbered-findings/notes/phase-1-progress.json` | `3e56d8273a8fe60a87f2e68a9885a02440d4c550814a5302ed67d1a3066b56c7` |
| `.planning/milestones/numbered-findings/notes/reach-start.json` | `9948498fa7a0973342afdbaaa683af888fe8cdbb59d83728890c53318ad6a54a` |
| `devtools/PLUGIN_VERSION` | `44b138785fdb8f6cd34c24aa53c5e6b6451d64b55826c69e66a3d1499cbb075c` |
| `devtools/ci_local.sh` | `455d6b3e9dae985cfec6bc1146836f2b964d4b6c6dbaca7abcbfbb3d4277f530` |
| `devtools/plugin_parity.py` | `06335de16682e622ba1e46435a15f19768b8ec3c9938bb0dc4757da838fd8e49` |
| `devtools/release_plugins.py` | `78273775767beb973a4c2ed2056edbbbe1bb3f8d9ad6000a2d6b963b3be952d0` |
| `docs/milestone.html` | `fd755cf99b58a86ee89bbcba104fee1ae610bb8a96215b0a371a10ca89dbe18e` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `9b3854bf475b12e3f5b76de6df3e6fb3976b7e95eec65f22e7f704c99ff7c7dd` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-tool.md` | `632c9d707d0a4bbed2767e919901a941da501236b037aeb18ac302d434f254b5` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `99c368479d3431a743bbc69bfc3d68a2bb51d0ddcf464d9918fcaefc04e6cc3c` |
| `plugins/dvtm/skills/process-phase/references/review-tool.md` | `632c9d707d0a4bbed2767e919901a941da501236b037aeb18ac302d434f254b5` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `99c368479d3431a743bbc69bfc3d68a2bb51d0ddcf464d9918fcaefc04e6cc3c` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `eacd89c2e437286f6aac72a4b86a430c83c0dba8011e83b1a933594c19bbf792` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-tool.md` | `632c9d707d0a4bbed2767e919901a941da501236b037aeb18ac302d434f254b5` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `99c368479d3431a743bbc69bfc3d68a2bb51d0ddcf464d9918fcaefc04e6cc3c` |
| `plugins/dvtp/skills/process-phase/references/review-tool.md` | `632c9d707d0a4bbed2767e919901a941da501236b037aeb18ac302d434f254b5` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `99c368479d3431a743bbc69bfc3d68a2bb51d0ddcf464d9918fcaefc04e6cc3c` |
| `skills/milestone/process-phase/references/review-tool.md` | `0a010f5f73eccaf343b0fd3ecd2ee5353e15ce5e7851b356619d2d4a6b31276d` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `99c368479d3431a743bbc69bfc3d68a2bb51d0ddcf464d9918fcaefc04e6cc3c` |
| `tests/fixtures/plugin-parity/cells.json` | `91390488ba802ac0be8f954ef3a1125e52cad30887169e93e6605bcfddaf7137` |
| `tests/test_review_tool.py` | `c1388688801378d067a489c282e8f8b04ef0e1750bc622cb56acc7389aace301` |
| `.planning/milestones/numbered-findings/notes/phase-1-spec.md` | `d3dd468ed78bca196ca00f3b277cad4c0a87e5ada5ca89996621ce23c9050293` |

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
