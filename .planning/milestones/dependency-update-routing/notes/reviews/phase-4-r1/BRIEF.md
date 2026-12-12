# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the retirement, passive regression and two local CLI compatibility cases. Check retained evidence, whether ordinary native steering and frozen inputs are exercised, and unintended product changes. The two CLI cases intentionally use a loopback model fixture. No further model calls or claims of model quality. Report concrete consequential defects only, at most 180 words.

## The change under review

The work from `db1902ea0a817c3062b311f3ec2cb41020bc3e56` to the working tree at `db1902ea0a81` with uncommitted changes. Its diff is `.planning/milestones/dependency-update-routing/notes/reviews/phase-4-r1/diff.patch`.
- deleted: tests/dependency_routing_pilot.py
- deleted: tests/dependency_trial.py
- deleted: tests/fixtures/dependency_routing/PILOT.md

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-update-routing/notes/reviews/phase-4-r1/diff.patch` | `366bf365aed1f72e0737cd4d6a94358d6f645dbca43ccbc6e9e0d185e13c2926` |
| `.planning/milestones/dependency-update-routing/notes/phase-4/claude.json` | `9b341dd32c2840aadb8ac8fac44ccbb7c5bc810dd372d8fd24c92968a6ef5f90` |
| `.planning/milestones/dependency-update-routing/notes/phase-4/codex.json` | `1c53e7de11c5f6a5fa4802b4ccb53443ea3708ca9d0b10e9d74c50075db5ca20` |
| `.planning/milestones/dependency-update-routing/notes/phase-4/compatibility.py` | `28b085b991cde14e8735331bb8fd7b62a8fd199377e70163df369454f843a92d` |
| `.planning/milestones/dependency-update-routing/notes/phase-4/gate.md` | `5625537342e4b4b15ba703016a2b8bebc3cfcb364372ead8546583ffe12ee19c` |
| `.planning/milestones/dependency-update-routing/notes/phase-4/launch.md` | `ef300f429536e3cf8fed67018359655923e0fb57fc396e879e78b38c8ba55373` |
| `.planning/milestones/dependency-update-routing/notes/trial/README.md` | `1308932702d60ea5015dc1aaa499e75a4cb99c967a98e89ef9f3a947fb8cbfdf` |
| `tests/test_dependency_routing.py` | `4b3677cfacb13e17a6aeeb27ba6d6520a785cb90d1352c0f49f6ecd3178fc0a7` |
| `tests/test_dependency_trial.py` | `c6ed935498a0feda9989e3e5697f000faaba18a10e7e53945872c26400239670` |
| `.planning/milestones/dependency-update-routing/notes/phase-4-spec.md` | `ddde301d589d4d984126b0e750b542425db81d1f14eb84c337f746f374da9741` |
| `.planning/milestones/dependency-update-routing/notes/phase-3/baseline.md` | `a36bdf9daaafa00906c589f3f88c8ba90dffdd32c098c3a071433cd599f40f63` |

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
