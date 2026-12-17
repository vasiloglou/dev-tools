# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the amended plan for issue #176 as an independent reviewer. Check the six repaired areas: bounded Git history, relevant activity, sweep and correction rules, native versus legacy parity, observable callback expectations and reviewer/release authority. Report only concrete remaining defects with plan lines and a counterexample. Mandatory format: Start every finding on its own line with a literal F-prefixed ID followed by a colon, like F1: summary, then F2: summary, F3: summary and so on. Use each ID exactly once. No numbered lists or Markdown headings for findings. If none, write No findings. End with exactly one line VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED. Keep the review concise.

## The change under review

The files below, as they stand at `ff588b526970`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md` | `1139f59d166537d764076a3e2f9b704910ebb37e8ccc8d3c50f0976fefc9416c` |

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
