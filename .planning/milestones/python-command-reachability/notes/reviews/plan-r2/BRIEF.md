# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the four phases be implemented and independently verified in the stated order, and do the acceptance criteria distinguish the promised behavior from incomplete or misleading evidence?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The proposed acceptance corpus and sequencing cover P1 through P4 and preserve the predecessor behavior.

## The change under review

The files below, as they stand at `2259ecb99216` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-command-reachability/notes/python-command-reachability-plan.md` | `0ba5e26c9f9333cb0959dc8b09af08a1539e6a58b4a13e1dde2a930c079ab6c6` |
| `.planning/milestones/python-command-reachability/notes/phase-1-spec.md` | `de4a9ac7f288458f19c772be0ac7e0a298f1117101feafdc3b94cf0857401e63` |
| `.devtools/project.md` | `8c0a5170c225c7cf98ca51d9cc7c5101380f3f75627b2b84927950fdfd510ef0` |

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
