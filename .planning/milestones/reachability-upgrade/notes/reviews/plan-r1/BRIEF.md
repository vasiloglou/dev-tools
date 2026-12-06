# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the proposed upgrade plan and first-phase spec for implementability against released 0.1.46. Prioritize demonstrable false-ready, missed normal update, wrong snapshot, incompatible root or destructive repair cases. Identify owner decisions separately.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. An unchanged legacy Git adopter can discover incomplete wiring, select supported roots and perform an honest first-enablement trial without changing unrelated work. Each phase has a falsifiable acceptance gate.

## The change under review

The files below, as they stand at `ad0331a6b325`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-upgrade/notes/reviews/plan-r1-inputs/reachability-upgrade-plan.md` | `3bafab8483ce2d15ca4769e75931ea379c9f424d270235229406644f109fea55` |
| `.planning/milestones/reachability-upgrade/notes/reviews/plan-r1-inputs/phase-1-spec.md` | `625b29d926fe579b22644907cd869a44384c5c0dac4827843274f5dbef2d63c2` |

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
