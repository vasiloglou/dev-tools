# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can each phase be implemented and tested as written against issue #233 (https://github.com/vasiloglou/dev-tools/issues/233) and the existing prompt hook at the plan's base commit, and does each verdict the report gives rest on something a hook can actually observe in Claude Code and Codex?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Every sentence of #233 is assigned to an obligation with a check that can fail.
- C2. The journal stores no prompt text.
- C3. No verdict can be reached from the assistant's declaration alone.
- C4. Routing grants no approval and changes no owner gate.

## The change under review

The files below, as they stand at `90c9e9bad5d9`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prompt-skill-routing/notes/prompt-skill-routing-plan.md` | `f1822f30df3b2ee5af2fca09f5b49f63c46651fc43241409fc1eb59475e978fc` |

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
