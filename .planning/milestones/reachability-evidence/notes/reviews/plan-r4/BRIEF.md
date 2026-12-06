# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the owner approve these drafts at the milestone plan gate? Test both round-three amendments, phase boundaries and GND evidence semantics. Separate plan blockers from phase-spec details.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Per-root controlled observations, changed growth behavior and base/head deletion replays have concrete acceptance criteria.
- C2. Known subject and snapshot limitations have a scoped route while unknown and infrastructure failures refuse.

## The change under review

The files below, as they stand at `c4776d762c34`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-evidence/notes/reachability-evidence-plan.md` | `2b8052a948b342d5fc36556bcd0bee00a6b2595192563324e06a76b5ff7bcccb` |
| `.planning/milestones/reachability-evidence/notes/phase-1-spec.md` | `9ad633fb8c9c4b9d9f903e936866db137919ff27c1cfb134f30531090a8e5144` |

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
