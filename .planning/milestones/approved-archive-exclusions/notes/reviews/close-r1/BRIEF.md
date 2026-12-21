# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the procedural #238 milestone close on the recorded topic base? Judge O1–O4, the sweep and evidence limits. Account for the post-review tests, docs and regenerated search proof, the owner-approved procedural exception and pending integration with #251. Use read-only inspection of these artifacts and relevant Git files. Do not run project code, tests or remote commands. Return a concise verdict and findings with IDs.

## The change under review

The files below, as they stand at `322023095a36`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/approved-archive-exclusions/notes/approved-archive-exclusions-plan.md` | `97956ce81c43baf44f3efab89dac3bf3b30f2a695ce4eeee9817133e15cf7fe0` |
| `.planning/milestones/approved-archive-exclusions/001-plan.md` | `07829a88e088b9ba4ba2adba87203566e2f513a6c5720e9402e3f98b43f4a963` |
| `.planning/milestones/approved-archive-exclusions/002-phase-1.md` | `08c1d8bab76496dcd50f0a6bdda8c9cabf9c9ec436b5882c575f719d704a5f35` |
| `.planning/milestones/approved-archive-exclusions/evidence/close/verification.json` | `ac8682dc530bda34339b171dd637f8e7213b0191410ffd203827532faf5ee0b3` |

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
