# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Verify only the two exact r3 findings: raw failed phase reports must not suggest executing the candidate launcher, and released takeover must use the caller-selected test interpreter. The two matching tests include actual invocation. Is either prior blocker unresolved?

## The change under review

The files below, as they stand at `850bd4a9e010` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `skills/commit-checks/scripts/python_contracts.py` | `100ffcfa07f1893ac930ab64f63acde6eaad03a169b5e8818a7ca54090e75088` |
| `skills/dev-handoff/scripts/handoff.py` | `3e85a96027ce6345354d1dca11aa12810bdbcf96c042ef0cbfb952eaea184ab3` |
| `tests/test_python_safety_workflow_review.py` | `6b3a9d39e6defe57cebf86b2fe8554ed163005155a0e1133e1b777b10dab44b3` |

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
