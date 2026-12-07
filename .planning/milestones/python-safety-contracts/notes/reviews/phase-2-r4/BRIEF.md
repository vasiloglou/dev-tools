# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Final narrow repair confirmation only. Verify that the revised conservative treatment resolves the exact r3 failures (alias handlers and suppress; cleanup after early return; positional or unpacked delete; raised tuple or conditional). Use only those reproductions and state a short verdict. This is a bounded advisory analysis.

## The change under review

The files below, as they stand at `c55ee61d7914` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `skills/components/scripts/python_reach.py` | `c775e9ca0f3a662c44d7d93bf42b4dd9dd54e7c8bfc67a79b4a8ffd8035d5e3a` |
| `tests/test_python_safety_review.py` | `3c80a3d34323d626a1a3dad3b35f255f5a87cdd9afb22b0b056ba3a77bcf4c85` |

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
