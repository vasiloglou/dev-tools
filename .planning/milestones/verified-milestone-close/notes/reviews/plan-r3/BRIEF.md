# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Final independent agy review for #176, round 3 of 3. Evaluate the proposed plan only. In particular retest the close commit allowlist and native evidence detection against same-commit edits, deletions, uncited additions and missing native close artifacts. Check interactions with positive fixtures. Report concrete remaining defects with line references and a falsifiable example. Use literal F-prefixed IDs. Begin each finding at column one on a new line with F1: then F2: etc. No numbered headings, duplicate IDs or nested lists. If no findings write No findings. Finish with exactly one terminal line VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED. Keep the answer concise.

## The change under review

The files below, as they stand at `d94f8c9b31cd`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md` | `6cc118902d975ffb80ec8a36450382b5c8f47266ff7597c7b0a63fb01816413f` |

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
