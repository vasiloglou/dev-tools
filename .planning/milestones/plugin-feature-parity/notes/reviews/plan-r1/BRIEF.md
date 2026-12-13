# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can these phases deliver every current and future feature in either plugin without changing project history or authority? Check the scope, evidence, sequencing and refusal cases against the repository.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Both installations can independently run both workflows.
- C2. The proposed gates detect loss, divergence and inaccessible features.
- C3. The implementation and compatibility requirements can be exercised as written.

## The change under review

The files below, as they stand at `34a215028cf9`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/plugin-feature-parity/notes/plugin-feature-parity-plan.md` | `968a60881b4b65a2e3016c63b445b0362b7a6d17ea73a6c72e9ba7686bd5b201` |
| `.planning/milestones/plugin-feature-parity/notes/comparison.md` | `8f52b016e2eb5ab6f975f48b13c5afb21a629343afcf3e41f15a269fb2ef9a7e` |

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
