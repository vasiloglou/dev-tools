# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Is the proposed one-phase milestone implementable, does it ask for an actionable capture event source without claiming hook trust, and are its boundaries and verification sufficient?

## The change under review

The files below, as they stand at `425b570f8119`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/ask-phase-capture-hooks/notes/ask-phase-capture-hooks-plan.md` | `9ab1f946a22560aef48a75fecc6a63d0fc60703d37f6a96b2919090bea48cb40` |
| `.planning/milestones/ask-phase-capture-hooks/notes/phase-1-spec.md` | `e473e51f7c1540fa5777c9e6b248a3b9a8c27445740eb7be02eff84be8bc5788` |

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
