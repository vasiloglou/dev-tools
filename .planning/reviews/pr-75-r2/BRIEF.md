# Review brief: a pull request

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Assess the repaired PR head, focusing on the supervisor re-lock lifecycle, normal existing sync manifests, colon paths and the documented coverage and reviewer prerequisites. Do any material defects remain? Identify a concrete legal input for each functional finding. Evaluate previous dispositions against the approved scope. Do not rerun the full suite.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The audit inventories new Python modules and function or class definitions and each changed non-Python product file.
- C2. Restart handling also preserves the reviewed candidate after interrupted acceptance.

## The change under review

Pull request #75, https://github.com/vasiloglou/dev-tools/pull/75, at head `f7cc0b43b5a356805ac9ecba2e69fcb5de70edc0` (base `1e6c39f7a27691241c53636f2f190a8a16a2ccbc`). Its diff is `.planning/reviews/pr-75-r2/diff.patch`.
Your checkout is at that head, so the files in it are the PR's.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-75-r2/diff.patch` | `286b7e2a18b9c882d324514e9b457515775f2974c875da4e51a4b8f461a8030b` |
| `.planning/reviews/pr-75-r1/FINDINGS.md` | `7fa092dbc1c4a1199f05dc2b32565ba60b8df3febe55590b3dc8e7b90f63b2f8` |
| `.planning/milestones/duplication-audit/008-pr-75.md` | `9e637a6cb0958d5e1341f1e428f6d478d8244fd89e17566b6c8c02e81c882420` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `6bacddf263f49f5bbd46fdcd7a87bbe0cadcd02b2a090ec46c668e406ee14efd` |
| `tests/test_tools.py` | `79e31ac5079667dec6a7550926c196222f295c6f467d7c1c6389aaeaa5fe220f` |
| `docs/phase.html` | `de813857669ab363c3ee926ea0721ce66642d550afd3451a43fc35402afebb2f` |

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
