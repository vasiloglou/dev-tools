# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Which requirements, if any, are ambiguous, infeasible or missing a falsifiable acceptance case, especially when an agent resumes from a fresh checkout or changes the accepted tests together with the product? Verify against relevant repository files and cite specific consequences.

## The change under review

The files below, as they stand at `314499028d90`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-safety-contracts/notes/python-safety-contracts-plan.md` | `82f05a2a77beb5fee5f58ff3856a9e3c7cb34e06a4f575fe77de6b74c5dafea3` |
| `.planning/milestones/python-safety-contracts/notes/phase-1-spec.md` | `d4ba7044bd8793f6938243d0b52808f2031413881ac0ad84c388051ffd5984e1` |
| `.planning/milestones/python-safety-contracts/notes/check-catalog.md` | `ba09473413705ffc55b30a958cb2365f977995b149dd26251ab5a34d19bd366f` |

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
