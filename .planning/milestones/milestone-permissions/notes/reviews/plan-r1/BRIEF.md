# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Which issue 144 acceptance cases, authority boundaries, dependencies or verification gates, if any, cannot be implemented and demonstrated as written? Judge the milestone plan only. The phase spec is a separate draft outside this review. Use local repository evidence only. Do not change project files, run acceptance lanes, call external services or launch other reviewers.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A second delegated milestone in an enrolled worktree can reuse exactly the approved actions without transferring any owner ruling.
- C2. The proposed trust, revocation, limit and dispatch checks have feasible fail-closed tests and prevent a checkout from authorizing itself.
- C3. Upgrade recovery can preserve valid scope, require changed trust and still prove a single measured producer.
- C4. All four acceptance cases have an owner, prerequisites and an observable result in both plugins and clients.

## The change under review

The files below, as they stand at `f1b498de7c8d`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/milestone-permissions/notes/milestone-permissions-plan.md` | `d2350ce85bb4f5337afe60f06dadcdadd42be35690bcbcd37184391fdcbb3a26` |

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
