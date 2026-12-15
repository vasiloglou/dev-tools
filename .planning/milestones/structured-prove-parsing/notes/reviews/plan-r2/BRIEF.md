# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can these phases deliver a structured, standard library only Prove parser with no regular expressions, consistent enforcement and backwards compatibility? Check decision boundaries, missing falsifiable gates and contradictions. Review the plan with the phase 1 draft as context. Supply numbered findings with concrete inputs and locations or No findings. State limitations and verdict. Under 400 words.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The same visible evidence and controlled settings drive all Prove consumers.
- C2. Each phase has a falsifiable exit and no dependency on a later phase.

## The change under review

The files below, as they stand at `d786491380e3`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/structured-prove-parsing/notes/structured-prove-parsing-plan.md` | `9e48620c392dddb5c457c7d94c30c97cd3eff2c4541e1b81d6ae4bf0b58975d1` |
| `.planning/milestones/structured-prove-parsing/notes/phase-1-spec.md` | `790bee1f5b54a9575ff996aa799e163bd57a83f65eb079605ee573952ea09863` |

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
