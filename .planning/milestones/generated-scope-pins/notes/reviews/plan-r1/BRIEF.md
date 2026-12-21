# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Is this plan implementable and testable as written, and does it stop every skill-script edit and version bump from needing a new scope approval without weakening ruling D3 or any refusal the scope check makes today? What is missing, wrong or unsafe?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A row and ruling carrying "pin": "paths", with inventory_sha256 over sorted member paths only, keeps an exclusion valid across member byte changes, refuses additions, removals and renames, and leaves the digest of every existing five-key row unchanged.
- C2. No command the milestone adds can approve a scope, and the reader runs no repository program to vouch for an exclusion.
- C3. Phase 2's scope-refresh keeps owner-authored fields, writes all files or none, and refuses every row the reader would refuse.
- C4. The pull request that introduces six-key rows either passes the manual commits job or is covered by the fallback in section 6.
- C5. The phases, obligations, dvt-mvp and dvt-close lines are consistent: every obligation has a producer and consumer, and each command can judge its stated expected result.

## The change under review

The files below, as they stand at `13144224e3e6`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/generated-scope-pins/notes/generated-scope-pins-plan.md` | `14d92bbc9efd8c754a100ee39151aaac4d6c7b1e87e3bfe02c03502349cc0d22` |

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
