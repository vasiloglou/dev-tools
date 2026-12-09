# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Help plan this architecture ontology extension. What should change in the proposed GND integration, vocabulary, workflow or evaluation and why? Review only the supplied two documents.

## The change under review

The files below, as they stand at `314499028d90` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/architecture-ontology/notes/architecture-ontology-plan.md` | `5876e228f5ee559a891ca39de268a9f9e293164a7bebd227b937de7fc4dc5b17` |
| `.planning/milestones/architecture-ontology/notes/phase-1-spec.md` | `1e714af096c569709fcc3fab64d99c09a590e2dd3c0f9e4f520829acd7ef4a28` |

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
