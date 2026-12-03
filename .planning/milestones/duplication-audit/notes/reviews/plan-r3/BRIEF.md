# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the two documents consistently implement the four owner rulings and resolve the prior feasibility findings? Identify any concrete blocker to approving the milestone plan, distinguishing it from phase-spec details.

## The change under review

The files below, as they stand at `1e6c39f7a276`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/duplication-audit/notes/duplication-audit-plan.md` | `2890c7534801416ce11edb96a0b948e1cec09dc3cab054568583e520312766cc` |
| `.planning/milestones/duplication-audit/notes/phase-1-spec.md` | `58858f3a8838017311121915ac5940b59adfd34857a953775368f813e6a1f15c` |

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
