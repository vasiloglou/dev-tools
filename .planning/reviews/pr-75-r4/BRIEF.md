# Review brief: a pull request

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently verify the third-round repair against F1, F2 and F3. Are any of those findings still unresolved at this head? Review the actual shared predicate, the two routes for the external fixture, the Git path handling, the parser fallback and their tests. Review the bounded delta from 7f0477c. Distinguish correctness blockers from ideas beyond these findings; the driver is already running the tests.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Non-empty inventories require an independent Claude Code reviewer for a Codex driver or a Codex reviewer for a Claude Code driver.

## The change under review

Pull request #75, https://github.com/vasiloglou/dev-tools/pull/75, at head `05c647d39d53d61eaf9a84efbed3bc6d0a767d75` (base `1e6c39f7a27691241c53636f2f190a8a16a2ccbc`). Its diff is `.planning/reviews/pr-75-r4/diff.patch`.
Your checkout is at that head, so the files in it are the PR's.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-75-r4/diff.patch` | `3f8804ca45b0b3b79233e7493caa2e85afb1930de2200ba15e02cfa0a63f40db` |
| `.planning/reviews/pr-75-r3/FINDINGS.md` | `1dc483b4e7e35c7aa4c4b0b496bf20d6ff707344e2c38a9310910b51b356baed` |
| `.planning/milestones/duplication-audit/010-pr-75.md` | `8c020dfbc10f62bffca16410bb71d5a371ee5c826743b8a7cc44d988f090e06c` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `f2e3fd1784e9c192cfe99010cca397725d2a59787b42edbdc9347b6cdbce887a` |
| `tests/test_tools.py` | `0deee358d797109a84a019df2c71fe1076ec40c622e60fb697ec235b23d6abc7` |
| `docs/phase.html` | `5d182107d2f9d83fe4dae0cc4e432f2788e9ab4fcd05337b10030247847c250f` |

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
