# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the implementation meet P5.1–P5.5, preserve existing account and fallback behavior, and document the proven command lines and their limits?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Multiple explicit models on one account can be independently selected and stamped without multiplying account capacity. The prove evidence distinguishes process completion from scope and test exits.

## The change under review

The work from `a30a23d` to the working tree at `32f610d55ce4`. Its diff is `.planning/milestones/agent-quality/notes/reviews/phase-5-r1/diff.patch`.
- new: .planning/milestones/agent-quality/notes/phase-5-prove.md (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-quality/notes/reviews/phase-5-r1/diff.patch` | `d414bf3b0c7c0ee7c1c65390d2b3b06733992921b80d8afda6377e3977442b92` |
| `.devtools/components/COMPONENTS.md` | `4116b95ff16970e65e3d651f08594ea423cc43d76d3938a654676e6809998d02` |
| `.devtools/components/modules/skills.md` | `06c220029321f7f7905609903fb9823cfd8130ef9aca964c0cc34bef150af7f8` |
| `.planning/milestones/agent-quality/notes/phase-5-gate.md` | `668d75afe6ba0c371badb492fc4eb8dd2aae12c6cd6880ec7f56f07254794363` |
| `.planning/milestones/agent-quality/notes/phase-5-spec.md` | `aa6998274038376b9f91346ddf41964ed8264c81a52b525c635037d444e91df5` |
| `devtools/PLUGIN_VERSION` | `9940d4b5219de8404015bc18af844c88d7e9e9105682a5d47b1d369d027dbd25` |
| `docs/coders.html` | `64ea918ec3d31e60c4b31d784b9758f979c7cca3d26b3f9095dfb23c3cfbfcc7` |
| `docs/phase.html` | `f6db1ed17a17f8d49d6c10f3f0e8a0c38891cab204e7b519292f2060d192f9fe` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `c3fad0f5b75a0311632721764c76a100918492bf9eca073422cefaf99933e075` |
| `plugins/dvt-milestone/skills/coders/SKILL.md` | `0dd1fc2f1f92bb6479cc11d1632ba99ad1a56db07a6a04c85ca5050766a777d3` |
| `plugins/dvt-milestone/skills/coders/scripts/coders_tool.py` | `94290f2f8d637bb96ef7a58cf62941f3d7a3df4dd01ccbcf2c590f5b186cc946` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `2a3be9b32078c65a29106691256fa6f3ea634c4271a7a49ba6d6ee64410f0433` |
| `plugins/dvt-phase/skills/coders/SKILL.md` | `e180eb104727b3ddd63f6c61df3de8c44d29a1dcf5fdc4163cc6e4fb50401a74` |
| `plugins/dvt-phase/skills/coders/scripts/coders_tool.py` | `94290f2f8d637bb96ef7a58cf62941f3d7a3df4dd01ccbcf2c590f5b186cc946` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `b89fb1b43e894348c8ba1d2b72e8fbcb4c53a2b78237785c3f13ca73c9450203` |
| `plugins/dvt-phase/skills/process-phase/scripts/coder_pool.py` | `ce693ec32399298828dff86ba1346b3f414e2e0699101ee0a09d437c030e3b56` |
| `skills/coders/SKILL.md` | `b230b9014dc28d3f2f673d4422280a55e708f19f341812db5999b04920e9c3d2` |
| `skills/coders/scripts/coders_tool.py` | `94290f2f8d637bb96ef7a58cf62941f3d7a3df4dd01ccbcf2c590f5b186cc946` |
| `skills/phase/process-phase/references/implement.md` | `ebe7f85e36aafe78a206d03834bfe675dc3fc72f196fc2aeea9af28e85f99826` |
| `skills/phase/process-phase/scripts/coder_pool.py` | `ce693ec32399298828dff86ba1346b3f414e2e0699101ee0a09d437c030e3b56` |
| `tests/test_coders.py` | `d50ba5512520a5665ddd14066fed41066cdef20ccf0f04e396b0474d2625b640` |
| `tests/test_tools.py` | `7810f03155e35ded121133d7da4c25d409ce4a245ff379ef31c057f1c554d3d3` |
| `.planning/milestones/agent-quality/notes/phase-5-prove.md` | `691ea11ea5452dfc6ad6685612b3ccfa92fe2d01761130855c991dca7eaa6bf2` |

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
