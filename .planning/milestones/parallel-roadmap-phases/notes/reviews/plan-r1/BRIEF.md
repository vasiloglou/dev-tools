# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the proposed extension satisfy #248 with the existing dispatcher and the real phase workflow? Assess feasibility, scope and falsifiability, especially input integration, authority and recovery. Use read-only file inspection only. Do not run tests, checks or network commands. Keep findings concise and specific.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The preview can show the exact selection and prerequisites without effects.
- C2. Four eligible phases can run concurrently, 17.3 can start early and 17.6 requires all five verified outputs.
- C3. The proposed authority, verification and recovery rules preserve per-phase evidence and existing routes.

## The change under review

The files below, as they stand at `a2378ad1c580`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-roadmap-phases/notes/parallel-roadmap-phases-plan.md` | `79f36075e421405e40b981549e183cf1c30ab3bdd8553ba2a94680b088ab62a5` |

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
