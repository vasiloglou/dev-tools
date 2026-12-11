# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the two phases be implemented and verified as written against the pinned GND revision? Does the proposed predicate contract satisfy issue 113 within the agreed scope?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. An application can bind a model-named Boolean predicate and preserve the distinction between a false predicate and unavailable verification.
- C2. A different approved plan can be traced through a new runnable application and checked through its public entry point.

## The change under review

The files below, as they stand at `644af0b156fb`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-skill/notes/gnd-application-skill-plan.md` | `bf3aa97d263c302609d04e53c3e120a6b1dd86475c9df1727fdc982c7f868410` |
| `.planning/milestones/gnd-application-skill/notes/phase-1-spec.md` | `920d3378bec50316d18c34d5e757c5b983731f9938f26e58164490dd8a718bb5` |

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
