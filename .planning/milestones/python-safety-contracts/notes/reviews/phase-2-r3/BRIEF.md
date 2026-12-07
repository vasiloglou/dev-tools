# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Short focused re-review of the Phase 2 product repairs. Check whether r2 F1–F6 are resolved or exposed as unresolved as intended, and whether any verified blocker remains within the already approved limited advisory contract. Do not review unrelated files or run the full suite.

## The change under review

The files below, as they stand at `c55ee61d7914` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `skills/components/scripts/python_reach.py` | `fecb98ca6c9ebd6daa67d086d194ed518b5ea8c524105d1ba9850c29b1036507` |
| `tests/test_python_safety_review.py` | `9a13a2fb3515692eeeda2cb7ce5a805f1a7ff2f561f1e3b7b4326ab0f4645e37` |
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-2-r2/FINDINGS.md` | `3838e247c53107ebc7c41cd26040bf0453e0a031c53b3e47fe736b924cadb105` |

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
