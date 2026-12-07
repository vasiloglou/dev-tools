# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the five phases deliver the seven issue outcomes in their stated dependency order, with the compatibility and owner decisions the plan describes? Judge the milestone plan. Identify any observable gap, its consequence, and the earliest gate at which it matters. Distinguish a decision needed before phase 1 from a detail a later phase spec can settle. Use the named plan as the review input. Return findings and a verdict for the owner.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Each of issues #87 through #93 has an accountable phase and a falsifiable completion criterion.
- C2. The phase dependencies supply the prerequisites for the advertised independent work.
- C3. The verification and owner-gate contracts cover the supported delivery paths, existing installations and evidence replay.

## The change under review

The files below, as they stand at `7a3b194a9386`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-phase-checks/notes/reliable-phase-checks-plan.md` | `e3b0da992d2d046d26393d94821f1df60dc1f7bf3f2ab1327e3b3fddbe45e3eb` |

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
