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
| `.planning/milestones/structured-prove-parsing/notes/structured-prove-parsing-plan.md` | `95a8450222256b2f097e15da9e6f94f6ddea768f2a10fdef565d06fb161580b9` |
| `.planning/milestones/structured-prove-parsing/notes/phase-1-spec.md` | `2b2b2390cd910b86af6e525c68ce3cdcba9e9edbeb5d62d48c8d28aa63e539d6` |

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
