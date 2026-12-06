# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Final read-only review of the small fresh-versus-resume clarification and matching documentation after round 2 approved the phase. Existing intake or prior activity is scoped to a milestone or direct phase. Is there a concrete blocker introduced by the delta? Return a final verdict.

## The change under review

The work from `53bf350` to the working tree at `5460d7b51441`. Its diff is `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r3/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r3/diff.patch` | `06357254ca87b496bea903acc1111e4ed2b51b31b1404db2bc9f3d099412bbe4` |
| `.planning/milestones/auto-workflow-gates/notes/close-sweep.md` | `7e58ba6a61e5cdda320d958ba256f3e8b59de04ebe1202d05371d14ac4bb1da9` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r2/BRIEF.md` | `a289a9f67b3fc06f140abd8f4373a0d99f6ae6c307461f8321efcff730f1d2cf` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r2/FINDINGS.md` | `2314f18e8be07085e681caf82273c18f16c4e02c21cebda9a6fb9835fb16554c` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r2/brief.json` | `4be5cc71cdad5b708f72ddb690a48942884835d78968ba8dce16bf999cab102a` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r2/diff.patch` | `4b48a5713c77c03e2ac1c6832cc130e71af35e4b0b80cb6850772f1f9aa34a4c` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r2/review.md` | `1a7e3ee2eb582b57544bf5e12349ff8fc6c74483f00033c1236ba3449156ce5d` |
| `.planning/milestones/auto-workflow-gates/notes/reviews/phase-1-r2/run.json` | `da03b6a1aa77d53a5ff284a28d71f489f5826f08de55582ce74a410f0e0dda05` |
| `docs/milestone.html` | `1b678aebb9f4fe82b99d760a14d538c2fb93ebf8681d536dd01294038cf5d84f` |
| `plugins/dvt-milestone/skills/process-phase/SKILL.md` | `ce81f2c7da4e538e0563c6678162962a1d5810ede157f6a674a34bfaaf865197` |
| `skills/milestone/process-phase/SKILL.md` | `066d291eff5601e7fa7c70402b92662982d72e9d88630738bfb37ca3d458517d` |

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
