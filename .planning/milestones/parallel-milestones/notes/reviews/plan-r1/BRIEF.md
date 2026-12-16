# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can these four phases be implemented and tested in order against the six acceptance criteria for #171? Examine boundary cases in phase readiness, shared ownership, authority, contract changes and interrupted dispatch. Distinguish a defect in the proposed contract from detail left to a phase spec. Cite section and a concrete counterexample for each defect.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A1 and A6: the six-milestone example permits 31 to start after qualified DuckDB while both sibling workers remain active, yet phase 3 waits for both decisions.
- C2. A2 and A3: parallel dispatch preserves bounded capacity, isolated usage, exclusive writes and each milestone's own gates and authority.
- C3. A4 and A5: stale results and duplicate launches are prevented across contract revisions, failure, restart and takeover without blocking unrelated work.

## The change under review

The files below, as they stand at `2d2e8c6ea9df`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-milestones/notes/parallel-milestones-plan.md` | `82a7e288f8547897c32bb0d565d96c801403ff09b286796858e62ca09318ff92` |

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
