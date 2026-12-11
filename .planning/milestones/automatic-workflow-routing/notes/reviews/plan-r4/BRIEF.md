# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

What should the owner decide at the plan gate for this revision? Check all seven round 3 findings against the amended plan, using the phase 1 spec as context, and report any remaining issue with a concrete consequence.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Mixed setup has a feasible procedure for comparing effective settings and planning roots and resolving real installed script paths without modifying adopter files on conflict.
- C2. Both workflow families have bounded pre-delivery live checks, an accurate authority boundary, and an explicit recovery rule.
- C3. The installed-artifact rehearsal has a fixed budget and directly observes routing, prompt-hook context, and guard behavior.

## The change under review

The files below, as they stand at `314499028d90` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md` | `9b5964795781cb9f9189144e5b366026ede76e5f34a39bf44ea1853f33989488` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md` | `af4914faca1063b03954f4c0091f082358cc3520178e0d8e71b7ef550cb6422b` |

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
