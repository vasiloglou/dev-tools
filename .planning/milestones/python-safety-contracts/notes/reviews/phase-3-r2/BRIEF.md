# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Short focused review of verified Phase 3 repairs. Check that outdated protected policy or accepted fixtures exit 2, unrelated JUnit cases cannot satisfy replay, home and input-file boundaries are active, and required protected input and approved amendment still behave. Report a concise verdict.

## The change under review

The files below, as they stand at `a8af3dc630bb` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `skills/commit-checks/scripts/python_contracts.py` | `1908cb93959a3f93d0097bb41f9906b01476b5bf63b77453cd6b68a028e47f11` |
| `tests/test_python_contracts.py` | `5d1d4a7313a80440f3cca159461d2708044f8557e7b6c4fbf260e07223a2234f` |
| `.planning/milestones/python-safety-contracts/notes/phase-3-repair.md` | `f6af0fd384a8238f5ba544f433e2a7321131abb79427321d62a3316f717681c3` |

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
