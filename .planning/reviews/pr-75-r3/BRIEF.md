# Review brief: a pull request

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Evaluate the second-round repair against pr-75-r2/F1 through F4 and the supplied regression cases. Does the repaired path inventory, fixture re-lock and interrupted acceptance preserve the approved boundaries? Identify material blockers, if any, in the changed implementation. The driver runs the affected suites; do not start a duplicate suite.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The audit inventories new Python modules and function or class definitions and each changed non-Python product file.
- C2. Restart handling also preserves the reviewed candidate after interrupted acceptance.

## The change under review

Pull request #75, https://github.com/vasiloglou/dev-tools/pull/75, at head `7f0477c84dc207a7afb14027d9c6367ea03e2b83` (base `1e6c39f7a27691241c53636f2f190a8a16a2ccbc`). Its diff is `.planning/reviews/pr-75-r3/diff.patch`.
Your checkout is at that head, so the files in it are the PR's.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-75-r3/diff.patch` | `850abe4b7ff30342dce1a9019b8b7ff092ee989b74bd11207ce425599f4fd342` |
| `.planning/reviews/pr-75-r2/FINDINGS.md` | `0c13993698c31fc458a0e63d422aea0f23c54b545373acb53fb010dfa61f380b` |
| `.planning/milestones/duplication-audit/009-pr-75.md` | `3cec03e0717fbee394e524a6eb7cfa9186decc5170b4ae0df430ec8a00c91a74` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `96fede3e13393f9fbaea36e2d1a68e3810c12c6a22349d2ecb640b7575a0150f` |
| `tests/test_tools.py` | `ba296d0f7eba0a2bf3c9f0edc48a21516b961af65a79317919144bf9b130b074` |
| `tests/test_own_index.py` | `bb1951bc493c3b785b59649c706890fcf0142f547155fbf78726e192eddd3f02` |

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
