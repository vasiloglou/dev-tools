# Review brief: a read-only verification

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Verify only the final #238 changes after phase-1-r1, particularly F2/F3 test coverage, F4 site wording and the generated search proof. Inspect the approved_planning_archive tests, changed site paragraph and proof against the reader. Can the final files support the close claims? Read files and local Git only, no project execution, tests, edits or network commands. Brief verdict with numbered findings only for demonstrable gaps. This is the sole verification call. Stop after it.

## The change under review

The files below, as they stand at `3a98dd5caa7f`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `tests/test_tools.py` | `7e7facbbd00ffaad11cc460f237ea6e6b9d03969209d3c47bb98b2eb25bec1d9` |
| `docs/components.html` | `f8176406a6ca25475e403928469b5ee8d71ec292ac013870112e75512d7a745e` |
| `.devtools/components/verification.json` | `778b676548a17dfcad74945d60f78cf2443794f998ecd9b7aff8d1b2409a871c` |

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
