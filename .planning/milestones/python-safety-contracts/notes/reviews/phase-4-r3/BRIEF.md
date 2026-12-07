# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Confirm just the two Phase 4 follow-up repairs: recovery must not direct the owner to the staged green candidate launcher, and an alternate interpreter must appear in the actual replay. Check the two named tests and give the concise verdict.

## The change under review

The files below, as they stand at `850bd4a9e010` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `skills/dev-handoff/scripts/handoff.py` | `8573b4db2c7d71674bda1688582e7fd390c5106ac5bca88956e96281272b8b38` |
| `tests/test_python_safety_workflow_review.py` | `f5dd8a2dd01656b18210d93e180b1b4db6b11559615deaae6f73df6ab3dd6331` |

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
