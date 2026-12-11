# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the milestone and first phase be implemented and evaluated as written under the supplied rules? Limit the report to consequential defects, with concise suggested repairs. Report concrete consequential findings with locations and reproductions, or READY when none remain.

## The change under review

The files below, as they stand at `fa7dc5308443`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.devtools/project.md` | `da2d83f4d862035c3bd69f6a40b85c7e6731b17c00fb0818d542ffc9bc0312f9` |
| `.planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md` | `f6e31113cbe0c0312083ba6680dc15fd5500b11a9ba868cfdb5667d910a133df` |
| `.planning/milestones/agent-context-selection/notes/phase-1-spec.md` | `b730e941da1822cce97ba862eb645b5a7d141b78593dc5ac39e2dd93631ce7ce` |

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
