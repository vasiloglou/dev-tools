# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the owner approve this amended milestone plan? Verify the second-round rulings, the proposed GND inference, independent certificate replay and diagnostic boundary against the pinned implementation. Identify any remaining issues that change gate outcomes; distinguish plan blockers from phase-spec issues, and give an owner recommendation.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Behavioral fallback, root migration and per-root unproved outcomes implement the three owner rulings; dead-code findings remain advisory.
- C2. GND handles program inference, proof replay and declarative evidence satisfaction while Python gathers trusted observations.

## The change under review

The files below, as they stand at `c4776d762c34`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-evidence/notes/reachability-evidence-plan.md` | `c2eec392d97031c06c0974a6593bc591ebaa1be17e2ff59a60b5c40b7269b248` |
| `.planning/milestones/reachability-evidence/notes/phase-1-spec.md` | `17f886c3e2fb833938e02f943bed1f283384764774e6791e591241ae955ff31b` |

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
