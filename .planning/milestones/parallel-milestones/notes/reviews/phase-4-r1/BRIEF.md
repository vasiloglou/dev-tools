# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the product diff and cases for reproducible defects in Phase 4. Excludes generated copies, metadata, earlier context and evidence. Give at most four specific findings in under 550 words. Quote the last six words of the expected answers as receipt. End with a clear verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Status is read-only. Resume authenticates a complete private inventory, reattaches live work, avoids replaying accepted effects and holds ambiguous attempts. The host supplies trusted durable private facts and exclusive coordinator ownership.

## The change under review

The work from `65cea95269997fc43ed860a30f3a317e68567623` to the working tree at `28bb9a23c1a4`. Its diff is `.planning/milestones/parallel-milestones/notes/reviews/phase-4-r1/diff.patch`.
- Two lines of Git context. All changed product sources, tests and docs included. Excludes generated copies, manifests, index, project evidence, unrelated records and unchanged helpers. The approved spec and expected answers follow.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-milestones/notes/reviews/phase-4-r1/diff.patch` | `b10120a3a0907b572357d5bb91b77b5dd5947ba273643b19986923784ed32de2` |
| `.planning/milestones/parallel-milestones/notes/phase-4-spec.md` | `5e9c532958e21cc11cc151e84225ffdf82ad8ae886be4b7caf53b907045c2a23` |
| `.planning/milestones/parallel-milestones/notes/phase-4-answers/README.md` | `30e3114efe3b947b2631c08474d6ff4710ad41e4218cb30fc9216d27e0ee7329` |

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
