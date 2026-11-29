# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the phase 2 spec for implementability, compatibility with the frozen reader and GND tag, and coverage of P2.1 through P2.12. Review defensively. Do not develop or reproduce exploits.

## The change under review

The files below, as they stand at `1ce90b842fd6`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/held-by-checks/notes/phase-2-spec.md` | `286770572446be39272b936b432c529231c97d8fe3f1ea6624d43fd52367c712` |
| `.planning/milestones/held-by-checks/notes/held-by-checks-plan.md` | `7e1a2de5d1af2487d3e133b5904e09718c62c0eda0f7159064a18ce594c97723` |
| `skills/dev-handoff/scripts/handoff.py` | `49836ced0ebfb9526c4c1f457f8e8c150f711ba0e738a64ed113883ce9703fd9` |
| `skills/components/scripts/rules_check.py` | `406421faffc39d0bc2461011c19e21e8d9fd366002aa679490bd60203d2f1203` |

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
