# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Are the revised plan and first phase spec implementable and verifiable on GND 391db8de? Identify any remaining blocking discrepancy with issue 113 and its agreed application-side binding scope.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The direct precondition uses fully bound external tuples without a whole-relation coverage claim.
- C2. The external roster trial can distinguish native denial, a false predicate and unavailable verification.

## The change under review

The files below, as they stand at `754f4c71143a`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-skill/notes/gnd-application-skill-plan.md` | `17f85e31caeeb72de3b019827ca0c013aa88599f75407b2c1da78c845ee6a209` |
| `.planning/milestones/gnd-application-skill/notes/phase-1-spec.md` | `bc53568388a38ec187889542418ff3ae6ab123bd5814cac40381f9cf33b62191` |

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
