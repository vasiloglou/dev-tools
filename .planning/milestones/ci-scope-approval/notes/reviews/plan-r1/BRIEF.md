# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Is this plan implementable as written, and does it let CI and the staged hook verify an owner-approved scope without weakening ruling D3 or any other refusal? What is missing, wrong or unsafe?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The approval is never read from the checkout, a commit, a pull request or the scope file; locally it comes from the clone's git config, in CI from an owner-set repository variable a pull request cannot change.
- C2. In the staged view comparing scope.json and its rulings with the index, not the parent HEAD, keeps the check on the candidate commit.
- C3. One core phase covers O1 to O4, and the dvt-mvp command can judge the stated expected result.

## The change under review

The files below, as they stand at `bfe073638c77`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/ci-scope-approval/notes/ci-scope-approval-plan.md` | `8ca3132229112c7d75b29321a196c6bc66e605bc30fa0a7518bc92fe144d6472` |

You may read anything else in the repository that helps you answer.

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
