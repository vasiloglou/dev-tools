# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Focused final repair review of phase-2-r1 F1 and F2 on ddf04934. Check the repaired current-format freeze, gap registration and scalar handling for concrete remaining failures and regressions caused by these repairs. See r2-context.md for the unchanged helper definitions. Stay within those two repairs. Consider ordinary supported project syntax, not unrestricted YAML. Name any coverage limits. Read only. Do not invoke external tools or other reviewers. Report each finding with a distinct F-number and concrete counterexample. Do not access .codex, credentials or personal files.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Current phases can no longer silently freeze an empty contract due to malformed, missing, guard-only or unlocked traceability.
- C2. Quoted, spaced and commented values of version 1 are recognized. Duplicate and malformed versions fail closed.

## The change under review

The work from `be216bc7` to the working tree at `ddf04934a45c`. Its diff is `.planning/milestones/mvp-first-planning/notes/reviews/phase-2-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-2-r2/diff.patch` | `82e81955577f99d47d2463803b0cd39011b5387d445e6761198a07ffb3fb8730` |
| `.planning/milestones/mvp-first-planning/notes/phase-2/r2-context.md` | `4ece6e029f75125cb3f275d0734cc31b319ff53234ebb252d88499807bc6015b` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `d5bbd9e6010827e45f1f79173cccd5110aba51db27bf15eb1691d6c82b185fb0` |
| `tests/test_tools.py` | `c1347900e5616b80441f13e022c4d5a00178304fd1e6a5f209c21704d1b1bfb4` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `d5c62181cf05833bfe4af38cb2f133e8067c6eef54748ba943261cac5fdb9709` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `d5bbd9e6010827e45f1f79173cccd5110aba51db27bf15eb1691d6c82b185fb0` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `d5bbd9e6010827e45f1f79173cccd5110aba51db27bf15eb1691d6c82b185fb0` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `d5c62181cf05833bfe4af38cb2f133e8067c6eef54748ba943261cac5fdb9709` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `d5bbd9e6010827e45f1f79173cccd5110aba51db27bf15eb1691d6c82b185fb0` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `d5bbd9e6010827e45f1f79173cccd5110aba51db27bf15eb1691d6c82b185fb0` |
| `.devtools/components/COMPONENTS.md` | `75fb165ea1fba44fe2e9dd9608320c77ae6e3453c7aeccaa8f280bb69d2088af` |
| `.devtools/components/modules/skills.md` | `74576407525d447a6b39f9a18a55e49a37752bde81991dc4f4a93ab21c5dda6a` |
| `.planning/milestones/mvp-first-planning/notes/phase-2/repair-red.patch` | `5af7b74aa04b137ea18f7edbfb690f271dd820e9b7609b432d531a49105ed0ff` |
| `.planning/milestones/mvp-first-planning/notes/phase-2/reproduction.md` | `a7c3f5c8f5e9f43baf2b4db15da4ba528805548a1848ca7322789679cdf94716` |
| `.planning/milestones/mvp-first-planning/notes/phase-2-spec.md` | `4206fcf1f4b55acf9c22df2575386eb53283784dc87619980be426566346d6c9` |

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
